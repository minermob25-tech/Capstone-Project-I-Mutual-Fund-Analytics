# Day 1 Data Quality Summary

## Dataset inventory
- CSV files received: **10** (expected 10)
- Total rows across source files: **87,533**
- Source files are preserved in `data/raw/`.

| Dataset | Rows | Columns | Missing cells | Duplicate rows |
|---|---:|---:|---:|---:|
| `03_aum_by_fund_house.csv` | 90 | 5 | 0 | 0 |
| `07_scheme_performance.csv` | 40 | 19 | 0 | 0 |
| `06_industry_folio_count.csv` | 21 | 6 | 0 | 0 |
| `05_category_inflows.csv` | 144 | 3 | 0 | 0 |
| `04_monthly_sip_inflows.csv` | 48 | 6 | 12 | 0 |
| `02_nav_history.csv` | 46,000 | 3 | 0 | 0 |
| `01_fund_master.csv` | 40 | 15 | 0 | 0 |
| `10_benchmark_indices.csv` | 8,050 | 3 | 0 | 0 |
| `09_portfolio_holdings.csv` | 322 | 8 | 0 | 0 |
| `08_investor_transactions.csv` | 32,778 | 13 | 0 | 0 |

Missing-cell counts are row-level totals across all columns; missing values may be expected for some fields (for example, early SIP growth observations) and should be interpreted in context.

## Fund master exploration
- Unique fund houses (10): Aditya Birla Sun Life MF, Axis Mutual Fund, DSP Mutual Fund, HDFC Mutual Fund, ICICI Prudential MF, Kotak Mahindra MF, Mirae Asset MF, Nippon India MF, SBI Mutual Fund, UTI Mutual Fund
- Categories (2): Debt, Equity
- Sub-categories (12): ELSS, Flexi Cap, Gilt, Index, Index/ETF, Large & Mid Cap, Large Cap, Liquid, Mid Cap, Short Duration, Small Cap, Value
- Risk grades (5): High, Low, Moderate, Moderately High, Very High

## AMFI code validation
- Unique codes in fund master: **40**
- Unique codes in supplied NAV history: **40**
- Fund-master codes absent from NAV history: **0**
- Missing codes: None
- Requested live-fetch codes found in supplied NAV history: {125497: True, 119551: True, 120503: True, 118632: True, 119092: True, 120841: True}

AMFI scheme codes are numeric identifiers assigned to schemes. Treat them as identifiers, not as encoded fields that reveal category, fund house, or risk. Different plans/options can have different scheme codes.

## Initial observations / checks
- `04_monthly_sip_inflows.csv` contains missing values in `yoy_growth_pct` in the early records; verify whether these are unavailable baseline periods rather than errors.
- Date fields are imported as strings by default in CSV ingestion. Convert them to datetime explicitly before time-series analysis.
- Check NAV values for non-numeric, zero, or negative values and check duplicate `(amfi_code, date)` pairs before analysis.
- The requested scheme-code validation above compares fund master against the supplied NAV history; live API files are generated separately by `scripts/live_nav_fetch.py`.

## Overall status
**Initial structural inspection completed.** This is not a blanket certification of data correctness. Resolve or document missing values, duplicate keys, invalid dates/NAV values, and any scheme-code gaps before downstream analysis.
