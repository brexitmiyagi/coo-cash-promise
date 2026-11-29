# CooperVision organic growth by the two categories Cooper reports.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'cvi_categories.csv'))))
print('quarter   toric & multifocal   sphere & other')
for r in rows:
    print('%s  %+5s%% ($%sm)   %+5s%% ($%sm)' % (r['quarter'], r['toric_multifocal_organic'], r['toric_multifocal_sales'], r['sphere_other_organic'], r['sphere_other_sales']))
tm = [int(r['toric_multifocal_organic']) for r in rows if r['quarter'] in ('FY2026Q1', 'FY2026Q2')]
so = [int(r['sphere_other_organic']) for r in rows if r['quarter'] in ('FY2026Q1', 'FY2026Q2')]
print('Q1-Q2 FY2026 average: toric & multifocal %.1f%%, sphere & other %.1f%%. Q3: 2%% and -1%%' % (sum(tm) / 2, sum(so) / 2))
