# Score Thursday's print against the table written before it.
# Fill in data/q4_fy2026_actuals.csv after the release, then run this.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, '..', 'data', 'q4_fy2026_actuals.csv')
a = {r['item']: r['value'].strip() for r in csv.DictReader(open(path))}
def num(k):
    return float(a[k]) if a.get(k) not in (None, '') else None

my = {'q4_revenue': 1068.5, 'q4_eps': 1.07, 'fy27_revenue': 4381.5, 'fy27_eps': 4.65, 'fy27_fcf': 813.0, 'fy27_capex': 249.0, 'cvi_fy27_organic': 3.0}
street = {'q4_revenue': 1070.0, 'q4_eps': 1.07, 'fy27_revenue': 4410.0, 'fy27_eps': 4.69}
print('line                 actual/guide    mine     Street')
for k in my:
    v = num(k)
    print('%-20s %10s %9s %9s' % (k, '-' if v is None else v, my[k], street.get(k, '-')))

fcf, addq4, capex_pct, inv, cvi = num('fy27_fcf'), num('q4_addbacks_ex_amortization'), num('fy27_capex_pct_revenue'), num('fy26_year_end_inventory'), num('cvi_fy27_organic')
print()
if fcf is not None:
    print('Rating on the FCF guide:', 'Buy' if fcf > 820 and (addq4 is None or addq4 < 50) else ('Sell' if fcf < 750 else 'Hold'))
if addq4 is not None:
    print('Q4 add-backs %.1f: %s' % (addq4, 'one-offs back, move toward the 11-year-average column' if addq4 > 50 else 'still low, supports this-year-pace column'))
if capex_pct is not None:
    print('Capex guide %.1f%% of revenue: %s' % (capex_pct, 'Cooper plan holds' if capex_pct <= 5.2 else 'above Cooper\'s 5%%, closer to my 5.7%%'))
if inv is not None:
    print('Year-end inventory %.1f: %s' % (inv, 'build has not turned' if inv > 900 else 'build turning'))
if cvi is not None:
    print('CooperVision FY2027 organic %.1f%%: %s' % (cvi, 'destock was most of it' if cvi >= 4 else 'consistent with my 3%'))
