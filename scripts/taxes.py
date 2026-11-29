# Cash taxes against the tax line in the income statement, and the UK transfer behind the gap.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'taxes_annual.csv'))))
print('year  cash taxes paid  current tax  deferred tax')
for r in rows:
    print('%s %12.1f %12.1f %12.1f' % (r['fiscal_year'], float(r['cash_taxes_paid']), float(r['current_tax_expense']), float(r['deferred_tax_expense'])))
d = [float(r['deferred_tax_expense']) for r in rows if r['fiscal_year'] in ('2022', '2023', '2024', '2025')]
print('Deferred tax expense FY2022-25, the UK asset being used: %.1f a year on average' % (sum(d) / len(d)))
# Non-GAAP pre-tax income FY2025 = non-GAAP operating income less non-GAAP interest (four quarters from releases)
pre = 1055.8 - (25.3 + 23.5 + 24.7 + 23.7)   # Q1-Q4 FY2025 releases
print('FY2025 cash taxes as a share of non-GAAP pre-tax income (about %.0f): %.1f%%' % (pre, 100.0 / pre * 100))
