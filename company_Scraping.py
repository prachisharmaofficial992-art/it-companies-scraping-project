import sys
from datetime import datetime
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "https://companiesmarketcap.com/tech/largest-tech-companies-by-market-cap/"
RAW_OUTPUT_FILE = Path("data/top_100_tech_companies_raw.csv")
CLEAN_OUTPUT_FILE = Path("data/top_100_tech_companies_clean.csv")


def scrape_top_companies():
    session = requests.Session()
    session.trust_env = False  # Ignore broken HTTP(S)_PROXY environment variables

    response = session.get(URL, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    rows = soup.select("table tbody tr")

    companies = []
    for row in rows:
        rank_tag = row.select_one("td.rank-td")
        name_tag = row.select_one("div.company-name")
        code_tag = row.select_one("div.company-code")
        market_cap_tag = row.select_one("td:nth-of-type(4)")
        price_tag = row.select_one("td:nth-of-type(5)")
        country_tag = row.select_one("td:last-child")

        if not rank_tag or not name_tag:
            continue

        companies.append(
            {
                "rank": rank_tag.get("data-sort", "").strip(),
                "company_name": name_tag.get_text(" ", strip=True),
                "ticker": code_tag.get_text(" ", strip=True) if code_tag else "",
                "market_cap": market_cap_tag.get_text(" ", strip=True) if market_cap_tag else "",
                "stock_price": price_tag.get_text(" ", strip=True) if price_tag else "",
                "country": country_tag.get_text(" ", strip=True) if country_tag else "",
            }
        )

    return companies


def parse_money_to_billions(value):
    cleaned = value.replace("$", "").replace(",", "").strip()
    parts = cleaned.split()
    if len(parts) != 2:
        return None

    try:
        number = float(parts[0])
    except ValueError:
        return None

    unit = parts[1].upper()
    if unit == "T":
        return number * 1000
    if unit == "B":
        return number
    if unit == "M":
        return number / 1000
    return None


def clean_dataframe(df):
    result = df.copy()
    result["rank"] = pd.to_numeric(result["rank"], errors="coerce")
    result["market_cap_billion_usd"] = result["market_cap"].apply(parse_money_to_billions)
    result["stock_price_usd"] = pd.to_numeric(
        result["stock_price"].str.replace("$", "", regex=False).str.replace(",", "", regex=False),
        errors="coerce",
    )
    result["country"] = result["country"].str.replace(r"^[^\w]+", "", regex=True).str.strip()
    result["scraped_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return result


def main():
    sys.stdout.reconfigure(encoding="utf-8")

    try:
        companies = scrape_top_companies()
        if not companies:
            print("No company data found on page.")
            return

        RAW_OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
        raw_df = pd.DataFrame(companies).head(100)
        clean_df = clean_dataframe(raw_df)

        raw_df.to_csv(RAW_OUTPUT_FILE, index=False, encoding="utf-8")
        clean_df.to_csv(CLEAN_OUTPUT_FILE, index=False, encoding="utf-8")

        print(f"Saved {len(clean_df)} companies to:")
        print(f"1) {RAW_OUTPUT_FILE}")
        print(f"2) {CLEAN_OUTPUT_FILE}")
        print(clean_df.head(10).to_string(index=False))
    except requests.RequestException as e:
        print(f"Request failed: {e}")


if __name__ == "__main__":
    main()
