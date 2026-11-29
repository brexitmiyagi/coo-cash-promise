# coo-cash-promise

This is the data and code behind my Seeking Alpha piece on CooperCompanies (COO), written before the fiscal Q4 2026 print on 3 December 2026. Cooper promised more than $2.2 billion of free cash flow over FY2026 to FY2028. I built FY2027 capex up from Cooper's own history, projected the depreciation still coming from construction in progress, rebuilt production from the filings, checked FY2020 as the last time the plants ran below plan, backtested my cash bridge, wrote down my own FY2027 numbers and valued it on a method I fixed before running it.

## How to run

Python 3, standard library only. From anywhere:

    python3 scripts/capex_and_depreciation.py
    python3 scripts/addback_cash.py
    python3 scripts/cvi_categories.py
    python3 scripts/dcf.py
    python3 scripts/capacity.py
    python3 scripts/addback_ledger.py
    python3 scripts/taxes.py
    python3 scripts/customs_units.py
    python3 scripts/production_series.py
    python3 scripts/covid_2020.py
    python3 scripts/fcf_backtest.py
    python3 scripts/inventory_checks.py
    python3 scripts/fcf_target_test.py
    python3 scripts/cvi_vs_alcon.py
    python3 scripts/fy2027_model.py
    python3 scripts/valuation.py
    python3 scripts/allowance_and_geography.py
    python3 scripts/tieout.py

Three scripts need an input: q4_addbacks_lines.py and tenk_checks.py take a saved filing as their argument, and score_print.py reads data/q4_fy2026_actuals.csv once it's filled in.

My own run is saved in results/.

## What each script backs

- capex_and_depreciation.py: capex and depreciation as a share of revenue since FY2014, capex above depreciation in quiet years, Cooper's 5% plan in dollars, my built-up FY2027 capex, depreciation growth by quarter and what construction in progress adds.
- addback_cash.py: the cash share of add-backs and FY2027 free cash flow with add-backs at this year's pace, halfway back, and at the 11-year average.
- cvi_categories.py: CooperVision organic growth in toric and multifocal against sphere and other, by quarter.
- dcf.py: the cost of equity from CAPM, three explicit years of free cash flow plus a terminal value, the value grid by operating case and add-back case, and the free cash flow levels where the rating changes. This is the valuation in the post; valuation.py keeps the sale scenarios and leverage.
- capacity.py: CooperVision sales, capex and depreciation since FY2020, and gross plant per dollar of company revenue since FY2019.
- addback_ledger.py: every non-GAAP add-back outside amortization since FY2015 against non-GAAP operating income, the category detail since FY2023, and what the average does to FY2026 EPS.
- taxes.py: cash taxes paid, current and deferred tax since FY2019, and FY2025 cash taxes against non-GAAP pre-tax income.
- customs_units.py: US contact lens imports by value and units from Cooper's plant countries against everyone else. This thread went nowhere and the post says so.
- covid_2020.py: production, inventory and the cost-of-sales items taken out of non-GAAP in FY2020, against a year earlier.
- fcf_backtest.py: the free cash flow bridge from non-GAAP net income for FY2023 to FY2026, the "everything else" line, and the bridge run on FY2026.
- production_series.py: production (cost of sales plus the change in inventory) every quarter since FY2022, its growth against sales growth, non-GAAP gross margin, and the check of whether production swings have moved gross margin in the past.
- inventory_checks.py: cash flow statement against balance sheet inventory changes, how much tariffs and depreciation raise cost per lens, days of inventory on non-GAAP cost of sales for Cooper, Alcon and Bausch + Lomb, the cash an unwind releases, its gross margin cost at a 16.4% to 35% fixed share of cost, the most currency could explain of the Q3 build, and the most tariff cost that could sit in inventory.
- fcf_target_test.py: free cash flow by year since FY2016, the FY2026 range after the August settlement, the $831m to $893m a year that FY2027 and FY2028 need, and the margin that takes.
- cvi_vs_alcon.py: CooperVision organic growth next to Alcon contact lens growth in constant currency.
- fy2027_model.py: my Q4 FY2026 and FY2027 numbers (low, base, high) next to Seeking Alpha consensus, and the FY2026 to FY2028 total on my base case.
- valuation.py: stand-alone value and the rating, the free cash flow levels where the rating changes, the cost of equity and growth grid, a strategic buyer at peers' five-year average multiples, a private equity buyer at Hologic's forward multiple, and leverage against the covenant.
- q4_addbacks_lines.py: reads the operating income reconciliation in any Cooper earnings release line by line, quarter and year, and flags inventory write-offs in the footnotes. On the FY2025 Q4 release it gives the $97.8m quarter.
- tenk_checks.py: pulls the allowance, PP&E and construction in progress, inventory, segment and geography tables and any credit-loss wording out of a Cooper 10-K.
- allowance_and_geography.py: the credit-loss allowance against gross receivables since 2021, and US against Europe operating income and plant since FY2021.
- score_print.py: scores Thursday's print against the pre-written test once data/q4_fy2026_actuals.csv is filled in.
- tieout.py: checks the quarterly numbers against the 10-Qs and the releases.

## Sources

- Cooper XBRL company facts: https://data.sec.gov/api/xbrl/companyfacts/CIK0000711404.json
- Cooper earnings releases (8-K item 2.02, FY2022 to FY2026), for non-GAAP cost of sales and gross profit: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000711404&type=8-K
- Q3 FY2026 10-Q: https://www.sec.gov/Archives/edgar/data/711404/000162828026061160/coo-20260731.htm
- Q3 FY2026 release: https://www.sec.gov/Archives/edgar/data/711404/000162828026061155/cooperq32026pressrelease.htm
- FY2025 10-K (segment depreciation and cost of sales, obsolescence note): https://www.sec.gov/Archives/edgar/data/711404/000162828025055615/coo-20251031.htm
- Q2 FY2026 call transcript (tariffs, production): https://seekingalpha.com/article/4912167-the-cooper-companies-inc-coo-q2-2026-earnings-call-transcript
- Q1 FY2026 call transcript (capex, tariffs): https://seekingalpha.com/article/4879286-the-cooper-companies-inc-coo-q1-2026-earnings-call-transcript
- Alcon H1 2026 6-K (inventory): https://www.sec.gov/Archives/edgar/data/1167379/000116737926000030/alc-20260630_d2.htm
- Alcon Q3 2026 release (core cost of sales): https://www.sec.gov/Archives/edgar/data/1167379/000116737926000033/q32026pressrelease.htm
- Bausch + Lomb Q3 2026 10-Q: https://www.sec.gov/Archives/edgar/data/1860742/000186074226000111/blco-20260930.htm
- Bausch + Lomb Q3 2026 release: https://www.sec.gov/Archives/edgar/data/1860742/000186074226000108/ex991q3-2026.htm
- FRED: https://fred.stlouisfed.org/series/DEXUSUK and https://fred.stlouisfed.org/series/DEXUSEU
- ECB reference rates (forint): https://data.ecb.europa.eu/data/datasets/EXR
- Seeking Alpha consensus and valuation pages, 30 November 2026: https://seekingalpha.com/symbol/COO/earnings/estimates
- Q4 FY2025 call transcript (5% capex plan): https://seekingalpha.com/article/4850520-the-cooper-companies-inc-coo-q4-2025-earnings-call-transcript
- FY2022 10-K (PP&E): https://www.sec.gov/Archives/edgar/data/711404/000071140422000053/coo-20221031.htm
- FY2020 10-Qs and releases: Cooper's EDGAR filings index, 8-K item 2.02, March to December 2020 and March 2021
- 2024 Credit Agreement (3.75x leverage covenant): https://www.sec.gov/Archives/edgar/data/711404/000071140424000024/a2024creditagreement.htm
- 2026 proxy (pay metrics): https://www.sec.gov/Archives/edgar/data/711404/000162828026011110/coo-20260224.htm
- Hologic DEFM14A (June 2025 forecast): https://www.sec.gov/Archives/edgar/data/859737/000114036125046571/ny20058411x2_defm14a.htm
- Hologic deal release: https://www.hologic.com/about/press-release/hologic-be-acquired-blackstone-and-tpg-79-share

## Things to be careful with

- dcf.py uses a beta of one. Cooper's 24-month beta on Seeking Alpha is 0.55, which would give a lower cost of equity and a higher value. The base FY2028 and FY2029 growth (5% and 4%) are my assumptions.
- The cash share of add-backs (about two thirds) comes from FY2025's named non-cash write-offs only.

- The add-back ledger uses the full-year columns of each Q4 release. FY2015 and FY2016 were reported in thousands. Non-GAAP operating income for FY2015 to FY2022 is my calculation from the reconciliation (sales less non-GAAP cost of sales and operating expense).
- The 18.4% tax rate on add-backs is FY2025's tax effects over the items they relate to, roughly.
- Deferred tax expense isn't all the UK asset. I say "most of".
- Lens prices are one retailer's list prices on one day (data/lens_prices_1800contacts.csv), not Cooper's selling prices.
- Customs units: the drop is market-wide, which may be a reporting effect. I don't rely on it.

- Production is company-wide. Cooper doesn't split inventory by segment, so CooperSurgical is in here.
- GAAP cost of sales includes charges in some quarters (FY2025 Q4 most of all). Inventory write-offs cancel out of production, other charges don't.
- Inventory changes include currency translation. I can only bound it, because Cooper doesn't say which currencies its stock sits in.
- The 35% ceiling on fixed cost is my assumption. The 16.4% floor is CooperVision depreciation over its cost of sales and assumes all of that depreciation sits in cost of sales.
- Alcon and Bausch + Lomb sell more than lenses, so the days-of-inventory comparison is rough. Alcon's figure pairs a June balance with first-half core cost.
- 9M FY2026 interest is three times the Q2/Q3 average, because I don't have Q1's.
- The quiet-year capex range (FY2016-18, FY2021-22) is my choice of years. The 12-year life for construction in progress is my midpoint; Cooper says 3 to 15 years for equipment and 30 to 40 for buildings.
- FY2026 share-based pay is three quarters of FY2025, because the 10-Q doesn't split it out.
- The FY2020 cost items include COVID costs unrelated to production.
- The 8.6% cost of equity in dcf.py (valuation.py keeps the older 8.5% for the sale scenarios), 2.5% terminal growth, 10x for CooperSurgical and corporate cost, and every FY2027 assumption in fy2027_model.py are my judgments.

## Corrections

None so far.
