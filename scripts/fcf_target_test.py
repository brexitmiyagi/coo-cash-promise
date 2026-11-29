# How hard is the "more than $2.2 billion" of free cash flow for FY2026-FY2028?
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')

def rows(name):
    with open(os.path.join(D, name)) as f:
        return list(csv.DictReader(f))

inp = {r['item']: float(r['value']) for r in rows('coo_inputs.csv')}
fy = rows('coo_cashflow_fiscal_years.csv')
q = {r['quarter']: float(r['free_cash_flow_usd_m']) for r in rows('coo_quarterly_fcf_releases.csv')}

print('Free cash flow by fiscal year (operating cash flow less capex), $m')
best = (None, -1)
for r in fy:
    fcf = float(r['operating_cash_flow_usd_m']) - float(r['capex_usd_m'])
    margin = fcf / float(r['revenue_usd_m']) * 100
    print(f"  {r['fiscal_year_end'][:4]}  {fcf:7.1f}  margin {margin:4.1f}%")
    if fcf > best[1]:
        best = (r['fiscal_year_end'][:4], fcf)
print(f"Best year before FY2026: FY{best[0]} at ${best[1]:.1f}m")

nine = q['FY2026 Q1'] + q['FY2026 Q2'] + q['FY2026 Q3']
settle = inp['ivf_settlement_paid_aug2026_usd_m'] - inp['ivf_settlement_paid_by_insurance_usd_m']
print(f"9M FY2026 free cash flow: ${nine:.1f}m")
print(f"IVF settlement cash paid by Cooper in August (Q4): ${settle:.1f}m")

q4_low, q4_high = q['FY2025 Q4'], q['FY2026 Q3']   # last year's Q4, this year's Q3
fy26_low = nine + q4_low - settle
fy26_high = nine + q4_high - settle
print(f"FY2026 free cash flow if Q4 runs at ${q4_low}m to ${q4_high}m before the settlement: ${fy26_low:.1f}m to ${fy26_high:.1f}m")
print(f"FY2026 before the settlement: ${nine+q4_low:.1f}m to ${nine+q4_high:.1f}m")

target = inp['fcf_objective_fy26_28_usd_m']
need_hi = (target - fy26_low) / 2
need_lo = (target - fy26_high) / 2
print(f"Needed in each of FY2027 and FY2028: ${need_lo:.1f}m to ${need_hi:.1f}m")
print(f"  vs best year FY{best[0]}: +{(need_lo/best[1]-1)*100:.1f}% to +{(need_hi/best[1]-1)*100:.1f}%")
print(f"  vs FY2026 before the settlement: {(need_lo/(nine+q4_high)-1)*100:+.1f}% to {(need_hi/(nine+q4_low)-1)*100:+.1f}%")

# cash conversion: free cash flow over non-GAAP net income
print('Free cash flow as a share of non-GAAP net income')
fcf_by = {r['fiscal_year_end'][:4]: float(r['operating_cash_flow_usd_m']) - float(r['capex_usd_m']) for r in fy}
for r in rows('coo_non_gaap_eps.csv'):
    ni = float(r['non_gaap_diluted_eps']) * float(r['diluted_shares_m'])
    print(f"  FY{r['fiscal_year']}: non-GAAP net income ${ni:.1f}m, FCF ${fcf_by[r['fiscal_year']]:.1f}m, conversion {fcf_by[r['fiscal_year']]/ni*100:.1f}%")
ni26 = (inp['fy26_eps_guide_low'] + inp['fy26_eps_guide_high']) / 2 * inp['fy26_9m_diluted_shares_m']
print(f"  FY2026 guide midpoint non-GAAP net income ~${ni26:.1f}m")
print(f"  FY2027-28 need {need_lo/ni26*100:.0f}% to {need_hi/ni26*100:.0f}% of that, every year")

# The same test on margins, since the company is twice the size it was in FY2016.
rev26 = (4229 + 4252) / 2                      # FY2026 revenue guide midpoint, Q3 release
g = 0.025
r27, r28 = rev26 * (1 + g), rev26 * (1 + g) ** 2
print(f"FY2026 revenue guide midpoint ${rev26:.1f}m; at {g:.1%} growth FY2027 ${r27:.1f}m, FY2028 ${r28:.1f}m")
print(f"Needed free cash flow margin: {need_lo/r27*100:.1f}% to {need_hi/r28*100:.1f}%")
print(f"FY2026 before the settlement: {(nine+q4_low)/rev26*100:.1f}% to {(nine+q4_high)/rev26*100:.1f}% margin")
