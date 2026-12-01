# S&P 500 sell-offs since 1955: what Treasuries, cash and gold did in each

Every fall of US stocks of 15% or more since 1955 (12 of them), with the month of the high, the low and the next new high, and the total return of 10-year Treasuries, T-bills and gold over the same months. Monthly data and a short Python script that rebuilds the table and the chart.

![What held up in the 12 big S&P 500 sell-offs since 1955](charts/selloffs_since_1955.png)

The table is the one in InvestWealth White Paper No. 1, *When Bonds Stop Hedging* (v1.2, November 2026). What to do with it, step by step, is in the guide **[How to prepare for a stock market crash: what protected a portfolio in 12 crashes since 1955](https://www.investwealth.com/learn/guides/stock-market-crash-protection?utm_source=github&utm_campaign=gh_03)** on InvestWealth.

## The 12 sell-offs

Printed by `scripts/selloffs.py` from `data/us_monthly_returns_1955_2026.csv`:

| Sell-off | High | Low | New high | Months down | Months back | S&P 500 | 10-year Treasuries | T-bills | Gold |
|---|---|---|---|---|---|---|---|---|---|
| 1957 | Jul 1957 | Nov 1957 | Aug 1958 | 4 | 9 | −16% | +3% | – | – |
| 1961–62 | Dec 1961 | Jun 1962 | Apr 1963 | 6 | 10 | −21% | +2% | – | – |
| 1966 | Jan 1966 | Oct 1966 | Apr 1967 | 9 | 6 | −15% | +1% | – | – |
| 1968–70 | Dec 1968 | Jun 1970 | Mar 1971 | 18 | 9 | −28% | −1% | – | – |
| 1972–74 | Dec 1972 | Sep 1974 | Jun 1976 | 21 | 21 | −43% | +2% | +14% | +138% |
| 1980–82 | Nov 1980 | Jul 1982 | Oct 1982 | 20 | 3 | −17% | +19% | +25% | −46% |
| 1987 | Aug 1987 | Nov 1987 | May 1989 | 3 | 18 | −30% | +2% | +2% | +2% |
| 1998 | Jun 1998 | Aug 1998 | Nov 1998 | 2 | 3 | −15% | +4% | +1% | −3% |
| 2000–02 | Aug 2000 | Sep 2002 | Nov 2006 | 25 | 50 | −45% | +30% | +7% | +16% |
| 2007–09 | Oct 2007 | Feb 2009 | Mar 2012 | 16 | 37 | −51% | +17% | +2% | +18% |
| 2019–20 | Dec 2019 | Mar 2020 | Jul 2020 | 3 | 4 | −19% | +12% | 0% | +4% |
| 2021–22 | Dec 2021 | Sep 2022 | Dec 2023 | 9 | 15 | −24% | −17% | +1% | −10% |

In plain words:

- Stocks fell 15% or more 12 times in about 70 years, roughly once every six years. Three falls were deeper than 40%.
- 10-year Treasuries rose in 10 of the 12. The two exceptions (1968–70 and 2021–22) were sell-offs driven by rising inflation and interest rates.
- Gold rose in 5 of the 8 sell-offs this file covers for gold, and fell 46% in 1980–82.
- No single defence worked every time.

## How to read it

- **Month-end data.** A sell-off runs from the last month-end at a record high (dividends included) to the lowest month-end before the next record high. Daily or weekly data give deeper falls and catch short ones that month-end data miss: the falls of spring 2025 and of late 2018, for example, were deeper than 15% on daily closes but not from one month-end to another.
- **One sell-off ends only at a new record high.** A fall on the way back (2011, for example) belongs to the recovery of the earlier sell-off and is not counted again.
- **"Months back"** is the time from the low to the next record high, dividends included.
- **Before 1970** the stock series uses Shiller's monthly average prices, which smooths the falls of 1957, 1961–62, 1966 and the first part of 1968–70.
- **T-bills and gold start in January 1972 in this file.** White Paper No. 1 gives T-bill returns of +1%, +1%, +4% and +13% for the four earlier sell-offs; they come from a file that is not part of this repository. Until 1971 the gold price was fixed by governments, so no gold figure is given for them.
- The last month in the file is September 2026.

## Files

| File | What it is |
|---|---|
| `data/us_monthly_returns_1955_2026.csv` | monthly total returns, January 1955 – September 2026 (861 rows) |
| `data/sp500_selloffs_since_1955.csv` | the 12 sell-offs: months, lengths and returns (written by the script) |
| `scripts/selloffs.py` | finds the sell-offs, prints the table, writes the CSV, draws the chart |
| `charts/selloffs_since_1955.png` | the chart above (3200 × 1800 px) |

### Columns of the monthly file

| Column | Meaning |
|---|---|
| `month` | calendar month, `YYYY-MM` (returns are for the month ending at its last day) |
| `stock_tr` | US stocks (S&P 500 and its predecessors), monthly total return, decimal (0.01 = 1%) |
| `bond10_tr` | constant-maturity 10-year US Treasury bond, monthly total return, decimal |
| `tbill_tr` | 3-month US Treasury bill, monthly return, decimal (from January 1972) |
| `gold_tr` | gold in US dollars, monthly return, decimal (from January 1972) |
| `stock_source` | which stock series the month comes from |

Stocks and Treasuries are the same series as in [stock-bond-correlation-150y](https://github.com/investwealth-com/stock-bond-correlation-150y), where the method is described in full: Shiller's S&P Composite to 1969, S&P 500 month-end closes plus dividend yield to February 1993, the SPY fund (dividends included) after; bond returns from the 10-year Treasury yield (FRED). T-bills and gold are the monthly series of White Paper No. 1 (gold: the gold fund GLD at month-end from 2005).

## How to reproduce

```bash
python scripts/selloffs.py              # table, CSV and chart (the chart needs: pip install matplotlib)
python scripts/selloffs.py --min 10     # any other threshold in percent: prints the table only
```

The script uses only the Python standard library for the table. For the house fonts in the chart, put the DM Sans `.ttf` files in a `fonts/` folder or point `IW_FONTS` to them; otherwise matplotlib's default font is used.

## Sources

- Robert J. Shiller, *U.S. Stock Markets 1871–Present and CAPE Ratio*: https://shillerdata.com/ (CSV copy: https://datahub.io/core/s-and-p-500)
- Federal Reserve Bank of St. Louis, FRED: 10-Year Treasury Constant Maturity Rate (GS10, DGS10) https://fred.stlouisfed.org/series/DGS10 and 3-Month Treasury Bill (DTB3) https://fred.stlouisfed.org/series/DTB3
- Yahoo Finance: S&P 500 index (^GSPC), SPDR S&P 500 ETF (SPY), SPDR Gold Shares (GLD)
- InvestWealth, White Paper No. 1, *When Bonds Stop Hedging*, v1.2 (2026): https://www.investwealth.com/when-bonds-stop-hedging?utm_source=github&utm_campaign=gh_03

## Licence and citation

Data files and chart: CC BY 4.0. Code: MIT. See `LICENSE`. The underlying source data remain subject to their providers' terms.

Suggested citation: Hamann, H. (2026). *S&P 500 sell-offs since 1955: what Treasuries, cash and gold did in each*. InvestWealth. https://github.com/investwealth-com/sp500-drawdowns-since-1955

Past returns do not guarantee future results. Educational research, not investment advice.

More free data and tools: [how to prepare for a stock market crash](https://www.investwealth.com/learn/guides/stock-market-crash-protection?utm_source=github&utm_campaign=gh_03) · [stock–bond correlation, 150 years](https://github.com/investwealth-com/stock-bond-correlation-150y) · [every retirement since 1872](https://github.com/investwealth-com/investwealth-retirement-1872)

Topics: stock-market, drawdown, sp500, treasury-bonds, gold, market-history, asset-allocation, finance, python
