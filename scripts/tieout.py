# Checks that the numbers in the post tie back to the filings. Fails loudly if anything drifts.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
def rows(n):
    with open(os.path.join(D, n)) as f: return list(csv.DictReader(f))
inp = {r['item']: float(r['value']) for r in rows('coo_inputs.csv')}
q = {r['quarter']: float(r['free_cash_flow_usd_m']) for r in rows('coo_quarterly_fcf_releases.csv')}
nm = {r['period']: r for r in rows('coo_cashflow_nine_months.csv')}
fy = {r['fiscal_year_end'][:4]: r for r in rows('coo_cashflow_fiscal_years.csv')}
nine_q = q['FY2026 Q1'] + q['FY2026 Q2'] + q['FY2026 Q3']
nine_cf = float(nm['9M FY2026']['operating_cash_flow_usd_m']) - float(nm['9M FY2026']['capex_usd_m'])
assert abs(nine_q - nine_cf) < 0.15, (nine_q, nine_cf)
fy25 = float(fy['2025']['operating_cash_flow_usd_m']) - float(fy['2025']['capex_usd_m'])
assert abs(fy25 - 433.7) < 0.05, fy25            # FY2025 release: free cash flow of $433.7 million
nine25 = float(nm['9M FY2025']['operating_cash_flow_usd_m']) - float(nm['9M FY2025']['capex_usd_m'])
assert abs((fy25 - nine25) - q['FY2025 Q4']) < 0.15   # Q4 FY2025 release: $149.8 million
assert abs(inp['ivf_settlement_paid_aug2026_usd_m'] - inp['ivf_settlement_paid_by_insurance_usd_m'] - 263.0) < 0.05
assert abs(inp['short_term_debt_usd_m_31jul2026'] + inp['long_term_debt_usd_m_31jul2026'] - inp['cash_usd_m_31jul2026'] - 2387.9) < 0.05
print('all tie')

# Production series inputs tie to the balance sheets used in the post
import csv as _csv
_q = {r['period_end']: r for r in _csv.DictReader(open(os.path.join(HERE, '..', 'data', 'quarterly_filings.csv')))}
assert abs(float(_q['2026-07-31']['inventory_end']) - 911.5) < 0.05
assert abs(float(_q['2026-04-30']['inventory_end']) - 896.4) < 0.05
assert abs(float(_q['2026-01-31']['inventory_end']) - 876.4) < 0.05
assert abs(float(_q['2025-10-31']['inventory_end']) - 846.0) < 0.05
_c9 = sum(float(_q[d]['cost_of_sales_gaap']) for d in ['2026-01-31', '2026-04-30', '2026-07-31'])
assert abs(_c9 - 1029.3) < 0.2, _c9
_s9 = sum(float(_q[d]['net_sales']) for d in ['2026-01-31', '2026-04-30', '2026-07-31'])
assert abs(_s9 - 3171.8) < 0.2, _s9
print('production series inputs tie')
