# US imports of contact lenses (HS 900130) by value and by units, in Cooper's fiscal quarters,
# from the countries where CooperVision has plants outside US customs territory against all others.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'us_imports_hs900130_monthly.csv'))))
def fq(p):
    y, m = int(p[:4]), int(p[4:])
    return 'FY%dQ%d' % (y + 1 if m >= 11 else y, {11: 1, 12: 1, 1: 1, 2: 2, 3: 2, 4: 2, 5: 3, 6: 3, 7: 3, 8: 4, 9: 4, 10: 4}[m])
agg = {}
for r in rows:
    grp = 'world' if r['partner_code'] == '0' else 'cooper countries'
    v = agg.setdefault((fq(r['period']), grp), [0.0, 0.0])
    v[0] += float(r['value_usd']); v[1] += float(r['qty_units'] or 0)
def total(qs, g):
    return [sum(agg[(q, g)][i] for q in qs) for i in (0, 1)]
a, b = total(['FY2026Q1', 'FY2026Q2', 'FY2026Q3'], 'cooper countries'), total(['FY2025Q1', 'FY2025Q2', 'FY2025Q3'], 'cooper countries')
aw, bw = total(['FY2026Q1', 'FY2026Q2', 'FY2026Q3'], 'world'), total(['FY2025Q1', 'FY2025Q2', 'FY2025Q3'], 'world')
print('9M FY2026 vs 9M FY2025')
print('  Costa Rica, UK, Hungary, Belgium: value %+.1f%%, units %+.1f%%' % ((a[0] / b[0] - 1) * 100, (a[1] / b[1] - 1) * 100))
print('  everyone else: value %+.1f%%, units %+.1f%%' % (((aw[0] - a[0]) / (bw[0] - b[0]) - 1) * 100, ((aw[1] - a[1]) / (bw[1] - b[1]) - 1) * 100))
print('  Cooper countries share of units: %.1f%% vs %.1f%%' % (a[1] / aw[1] * 100, b[1] / bw[1] * 100))
