# Data

The data is not stored in this repository. Price data from EODHD is licensed and cannot be republished.

| Source | Series | Period | Link |
|---|---|---|---|
| EODHD | Daily prices and dividends: 160 listed securities in 18 groups (UK, US and European REITs, listed property and infrastructure funds, gilt funds) | 1993–2026 | https://eodhd.com |
| Global property research sample (REMB22, 16 Dec 2026) | Monthly GBP returns for 491 listed property securities in 38 markets, 47 listed property funds, 423 US CMBS positions | 2010–2026 | Private research extract |
| Bank of England | Nominal, real and implied-inflation zero-coupon gilt yields (5, 10, 20 years); Bank Rate; SONIA | 1990–2026 | https://www.bankofengland.co.uk/statistics/yield-curves |
| ONS | CPI annual rate (D7G7), unemployment (MGSX), GDP growth (IHYQ) | 1971–2026 | https://www.ons.gov.uk |
| HM Land Registry | UK House Price Index, full file | 1968–2026 | https://www.gov.uk/government/statistical-data-sets/uk-house-price-index-data-downloads |
| EODHD (to add) | 10-year government bond yields: US, DE, FR, IT, ES, NL, JP, AU, CA, CH, SE | 1995–2026 | src/pull_global_bonds.py |

The build scripts in src/ rebuild every module data set from the raw files.
