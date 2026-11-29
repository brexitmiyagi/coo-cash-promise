# Plant added against sales added at CooperVision, and gross plant per dollar of sales.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'cvi_capacity.csv'))))
print('year  CVI sales  CVI capex  CVI depreciation  capex %% CVI sales  gross plant / company revenue')
cum = 0
for r in rows:
    ratio = float(r['company_gross_ppe']) / float(r['company_revenue'])
    if r['cvi_sales']:
        s, c, d = float(r['cvi_sales']), float(r['cvi_capex']), float(r['cvi_depreciation'])
        cum += c - d if r['fiscal_year'] >= '2023' else 0
        print('%s %9.1f %9.1f %9.1f %12.1f%% %16.3f' % (r['fiscal_year'], s, c, d, c / s * 100, ratio))
    else:
        print('%s %55.3f' % (r['fiscal_year'], ratio))
print('CVI capex above depreciation FY2023-25: %.1f' % cum)
s22 = [float(r['cvi_sales']) for r in rows if r['fiscal_year'] == '2022'][0]
s25 = [float(r['cvi_sales']) for r in rows if r['fiscal_year'] == '2025'][0]
print('CVI sales FY2022 to FY2025: +%.1f (%.1f%%)' % (s25 - s22, (s25 / s22 - 1) * 100))
