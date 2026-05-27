# IT Companies Scraping Project

This beginner-friendly project scrapes top 100 tech companies data and creates a small analysis report.

## What this project does
- Scrapes top 100 tech companies from CompaniesMarketCap (tech category)
- Saves raw and cleaned data in CSV files
- Generates:
  - top 10 companies by market cap
  - country-wise company count
  - short text summary

## Files
- `company_Scraping.py` -> scraping + data cleaning
- `it_companies_analysis.py` -> analysis and summary generation
- `data/top_100_tech_companies_raw.csv` -> raw scraped data
- `data/top_100_tech_companies_clean.csv` -> cleaned data
- `data/top_10_by_market_cap.csv` -> top 10 output
- `data/country_distribution.csv` -> country distribution
- `data/project_summary.txt` -> final summary text

## Requirements
Install packages:

```powershell
py -m pip install requests beautifulsoup4 pandas
```

## Run steps
1. Scrape data:

```powershell
py company_Scraping.py
```

2. Run analysis:

```powershell
py it_companies_analysis.py
```

## Project flow
1. Website request
2. HTML parsing with BeautifulSoup
3. Table row extraction
4. Data cleaning (rank, market cap, price, country)
5. CSV export
6. Basic analysis report

## Notes
- The website content can change anytime, so CSS selectors may need updates later.
- Use this project for learning and educational purposes.
