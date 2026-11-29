# How well a simple bridge from non-GAAP net income explains Cooper's reported free
# cash flow, and what "everything else" has been. This is the line fy2027_model.py
# has to assume.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'fcf_bridge_history.csv'))))
for r in rows:
    f = {k: float(v) for k, v in r.items() if k not in ('period', 'source')}
    explained = f['non_gaap_net_income'] + f['depreciation'] + f['share_based_comp'] - f['capex'] + f['inventory_change_cf'] + f['receivables_change_cf']
    other = f['free_cash_flow'] - explained
    yearly = other / 0.75 if r['period'].startswith('9M') else other
    print('%-9s reported FCF %.1f, explained %.1f, everything else %.1f (yearly rate %.1f)' % (r['period'], f['free_cash_flow'], explained, other, yearly))

# The same bridge run on FY2026 with Q4 at the guide: what my FY2027 method gives for this year
ni26 = 675.9 + 1.07 * 193.4          # 9M non-GAAP NI plus Q4 EPS guide midpoint on Q3 diluted shares
fcf26_model = ni26 + 190.6 + 70.5 - 345.0 - 81.0 - 65.5 + 40.1
print('FY2026 by my bridge (capex 345, other -81, 9M working capital): %.0f, against %.0f to %.0f before the settlement' % (fcf26_model, 677.9, 801.1))
