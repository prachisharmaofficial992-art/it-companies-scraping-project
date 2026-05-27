from pathlib import Path

import pandas as pd

INPUT_FILE = Path("data/top_100_tech_companies_clean.csv")
TOP10_FILE = Path("data/top_10_by_market_cap.csv")
COUNTRY_FILE = Path("data/country_distribution.csv")
SUMMARY_FILE = Path("data/project_summary.txt")


def main():
    if not INPUT_FILE.exists():
        print(f"Input file not found: {INPUT_FILE}")
        print("Run: py company_Scraping.py")
        return

    df = pd.read_csv(INPUT_FILE)

    top10 = df.sort_values("market_cap_billion_usd", ascending=False).head(10)
    country_dist = df["country"].value_counts().reset_index()
    country_dist.columns = ["country", "company_count"]

    TOP10_FILE.parent.mkdir(parents=True, exist_ok=True)
    top10.to_csv(TOP10_FILE, index=False, encoding="utf-8")
    country_dist.to_csv(COUNTRY_FILE, index=False, encoding="utf-8")

    total_mcap = df["market_cap_billion_usd"].sum()
    avg_mcap = df["market_cap_billion_usd"].mean()
    max_row = df.loc[df["market_cap_billion_usd"].idxmax()]

    summary_lines = [
        "IT Companies Project Summary",
        "-" * 30,
        f"Total companies: {len(df)}",
        f"Total market cap (Billion USD): {total_mcap:.2f}",
        f"Average market cap (Billion USD): {avg_mcap:.2f}",
        f"Largest company: {max_row['company_name']} ({max_row['market_cap_billion_usd']:.2f} B USD)",
        "",
        "Top 5 countries by company count:",
    ]

    for _, row in country_dist.head(5).iterrows():
        summary_lines.append(f"- {row['country']}: {row['company_count']}")

    SUMMARY_FILE.write_text("\n".join(summary_lines), encoding="utf-8")

    print(f"Saved: {TOP10_FILE}")
    print(f"Saved: {COUNTRY_FILE}")
    print(f"Saved: {SUMMARY_FILE}")
    print("\n".join(summary_lines))


if __name__ == "__main__":
    main()
