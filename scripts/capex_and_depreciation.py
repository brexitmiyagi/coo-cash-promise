# Capex against depreciation since FY2014, what Cooper's "roughly 5% of revenues"
# for FY2027 would mean, a built-up capex number, and the depreciation still to come
# from construction in progress.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
hist = list(csv.DictReader(open(os.path.join(D, 'capex_depreciation_history.csv'))))
q = list(csv.DictReader(open(os.path.join(D, 'depreciation_quarterly.csv'))))
ppe = {r['date']: r for r in csv.DictReader(open(os.path.join(D, 'ppe.csv')))}

print('year  revenue  capex  depreciation  capex %rev  capex minus depreciation')
for r in hist:
    rev, cap, dep = float(r['revenue']), float(r['capex']), float(r['depreciation'])
    print('%s %8.1f %6.1f %10.1f %9.1f%% %12.1f' % (r['fiscal_year'], rev, cap, dep, cap / rev * 100, cap - dep))
low = min(hist, key=lambda r: float(r['capex']) / float(r['revenue']))
print('Lowest capex share of revenue FY2014-FY2025: FY%s at %.1f%%' % (low['fiscal_year'], float(low['capex']) / float(low['revenue']) * 100))
quiet = [r for r in hist if r['fiscal_year'] in ('2016', '2017', '2018', '2021', '2022')]
gaps = [float(r['capex']) - float(r['depreciation']) for r in quiet]
print('Capex above depreciation in the quiet years FY2016-18 and FY2021-22: %.1f to %.1f, average %.1f' % (min(gaps), max(gaps), sum(gaps) / len(gaps)))

dq = {r['quarter']: float(r['depreciation']) for r in q}
for a, b in [('FY2026Q1', 'FY2025Q1'), ('FY2026Q2', 'FY2025Q2'), ('FY2026Q3', 'FY2025Q3')]:
    print('%s depreciation %.1f vs %.1f, %+.1f%%' % (a, dq[a], dq[b], (dq[a] / dq[b] - 1) * 100))
dep9 = dq['FY2026Q1'] + dq['FY2026Q2'] + dq['FY2026Q3']
dep26 = dep9 + dq['FY2026Q3']   # Q4 at Q3's run rate
print('FY2026 depreciation estimate %.1f (9M %.1f plus Q4 at the Q3 rate), vs FY2025 %.1f' % (dep26, dep9, float(hist[-1]['depreciation'])))
cap9 = sum(float(r['capex']) for r in q if r['quarter'].startswith('FY2026'))
print('FY2026 capex 9M %.1f, Q3 %.1f' % (cap9, [float(r['capex']) for r in q if r['quarter'] == 'FY2026Q3'][0]))

cip = float(ppe['2025-10-31']['construction_in_progress'])
print('Construction in progress: %s at Oct 2021, %s at Oct 2022, %s at Oct 2024, %.1f at Oct 2025' % (
    ppe['2021-10-31']['construction_in_progress'], ppe['2022-10-31']['construction_in_progress'], ppe['2024-10-31']['construction_in_progress'], cip))
for life in (10, 12, 15):
    print('  if it all goes into service over a %d-year life: +%.1f a year of depreciation at full run rate' % (life, cip / life))
cases = {'low dep': dep26 + 5, 'base dep': dep26 * 1.08, 'high dep': dep26 + 40}
for k, v in cases.items():
    print('FY2027 %s %.0f (%+.0f vs FY2026)' % (k, v, v - dep26))

rev27 = 4381.5   # my base FY2027 revenue (fy2027_model.py)
print('Cooper target, capex at roughly 5%% of revenue: %.0f on my revenue, %.0f on the Street\'s $4.41bn' % (0.05 * rev27, 0.05 * 4410))
base_dep = dep26 * 1.08
print('Built-up FY2027 capex: depreciation %.0f plus %.0f to %.0f of growth capex = %.0f to %.0f (%.1f%% to %.1f%% of revenue), midpoint %.0f' % (
    base_dep, min(gaps), max(gaps), base_dep + min(gaps), base_dep + max(gaps),
    (base_dep + min(gaps)) / rev27 * 100, (base_dep + max(gaps)) / rev27 * 100, base_dep + sum(gaps) / len(gaps)))
