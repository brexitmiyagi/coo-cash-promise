# The last time Cooper's plants ran well below plan: FY2020. Production built the
# same way as production_series.py, plus the cost-of-sales items Cooper took out
# of non-GAAP gross margin, against the same quarter a year earlier.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'covid_2020.csv'))))
prev = float(rows[0]['inventory_end'])
q = {}
for r in rows[1:]:
    inv = float(r['inventory_end'])
    cogs = float(r['cost_of_sales_gaap'])
    q[r['quarter']] = dict(sales=float(r['net_sales']), cogs=cogs, d=inv - prev, prod=cogs + inv - prev,
                           adj=float(r['non_gaap_cost_adjustment'] or 0), adj_py=float(r['prior_year_cost_adjustment'] or 0))
    prev = inv
print('quarter    sales y/y  production y/y  inventory change  cost items taken out of non-GAAP (prior year)')
for a, b in [('FY2020Q1', 'FY2019Q1'), ('FY2020Q2', 'FY2019Q2'), ('FY2020Q3', 'FY2019Q3'), ('FY2020Q4', 'FY2019Q4')]:
    x, y = q[a], q[b]
    print('%s %8.1f%% %12.1f%% %14.1f %18.1f (%s)' % (a, (x['sales'] / y['sales'] - 1) * 100, (x['prod'] / y['prod'] - 1) * 100,
          x['d'], x['adj'], ('%.1f' % x['adj_py']) if x['adj_py'] else 'n/a'))
x, y = q['FY2021Q1'], q['FY2020Q1']
print('FY2021Q1 %8.1f%% %12.1f%% %14.1f %18.1f (%.1f)' % ((x['sales'] / y['sales'] - 1) * 100, (x['prod'] / y['prod'] - 1) * 100, x['d'], x['adj'], x['adj_py']))
extra = sum(q[k]['adj'] - q[k]['adj_py'] for k in ('FY2020Q2', 'FY2020Q3', 'FY2020Q4'))
print('Cost-of-sales items above the prior-year run rate, Q2-Q4 FY2020: %.1f' % extra)
