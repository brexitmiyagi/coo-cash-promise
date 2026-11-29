# Cooper's production, quarter by quarter, built from the filings.
# Production ~ cost of sales + change in inventory. Cooper doesn't publish it,
# but every input is in the 10-Qs and 10-Ks. Inventory write-offs go through
# GAAP cost of sales and out of inventory at the same time, so they cancel here,
# which is why I use GAAP cost of sales for production and non-GAAP for margins.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'quarterly_filings.csv'))))

q = []
prev_inv = float(rows[0]['inventory_end'])
for r in rows[1:]:
    sales = float(r['net_sales'])
    cogs = float(r['cost_of_sales_gaap'])
    ngc = float(r['cost_of_sales_non_gaap'])
    inv = float(r['inventory_end'])
    d_inv = inv - prev_inv
    prev_inv = inv
    q.append(dict(quarter=r['quarter'], sales=sales, cogs=cogs, ngc=ngc, inv=inv,
                  d_inv=d_inv, prod=cogs + d_inv, gm=(sales - ngc) / sales * 100))

print('quarter   sales  cost   inv chg  production  prod/cost  non-GAAP GM  sales y/y  prod y/y')
for i, x in enumerate(q):
    sy = py = ''
    if i >= 4:
        sy = '%6.1f%%' % ((x['sales'] / q[i-4]['sales'] - 1) * 100)
        py = '%6.1f%%' % ((x['prod'] / q[i-4]['prod'] - 1) * 100)
    print('%-9s %6.1f %6.1f %7.1f %10.1f %9.3f %10.2f%% %9s %9s' % (
        x['quarter'], x['sales'], x['cogs'], x['d_inv'], x['prod'], x['prod'] / x['cogs'], x['gm'], sy, py))

fy26 = q[-3:]
print()
print('FY2026 so far: production growth y/y by quarter %s' % ', '.join(
    '%.1f%%' % ((x['prod'] / q[q.index(x) - 4]['prod'] - 1) * 100) for x in fy26))
print('FY2026 so far: production minus cost of sales by quarter %s' % ', '.join('%.1f' % x['d_inv'] for x in fy26))
print('FY2026 nine months: production %.1f, cost of sales %.1f, gap %.1f' % (
    sum(x['prod'] for x in fy26), sum(x['cogs'] for x in fy26), sum(x['d_inv'] for x in fy26)))

# Does history show production swings moving gross margin? Year-on-year change in
# non-GAAP gross margin against year-on-year production growth, at lags of 0 to 3 quarters.
def corr(a, b):
    n = len(a); ma = sum(a) / n; mb = sum(b) / n
    cov = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    va = sum((x - ma) ** 2 for x in a); vb = sum((y - mb) ** 2 for y in b)
    return cov / (va * vb) ** 0.5

pg = [(q[i]['prod'] / q[i-4]['prod'] - 1) * 100 for i in range(4, len(q))]
dg = [q[i]['gm'] - q[i-4]['gm'] for i in range(4, len(q))]
print()
for lag in range(4):
    a = pg[:len(pg) - lag]; b = dg[lag:]
    print('lag %d quarters: n=%d, correlation of production growth with gross margin change %.2f' % (lag, len(a), corr(a, b)))
