# Two things the 10-K will update the day after the print: the credit-loss allowance
# and where Cooper's profit and plant sit by geography.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
print('Allowance for credit losses against gross receivables')
for r in csv.DictReader(open(os.path.join(D, 'allowance_history.csv'))):
    a, n = float(r['allowance']), float(r['receivables_net'])
    print('  %s  %5.1f  %4.1f%%' % (r['date'], a, a / (a + n) * 100))
print()
print('year  US external sales  US op income  US plant  Europe op income  Europe plant  US share of US+Europe plant')
for r in csv.DictReader(open(os.path.join(D, 'geography.csv'))):
    f = {k: float(v) for k, v in r.items() if k not in ('fiscal_year', 'source')}
    tot_ll = f['us_long_lived'] + f['europe_long_lived']
    print('%s %12.1f %13.1f %9.1f %14.1f %12.1f %12.0f%%' % (r['fiscal_year'], f['us_sales_external'], f['us_operating_income'], f['us_long_lived'],
          f['europe_operating_income'], f['europe_long_lived'], f['us_long_lived'] / tot_ll * 100))

# The table above divides by US plus Europe only. Against the whole company's long-lived
# assets in the FY2025 10-K geographic note ($2,082.0m, rest of world included) the US is:
total_ll_fy2025 = 2082.0
print('FY2025 US share of all long-lived assets: %.1f%% (%.1f of %.1f), about two thirds' % (1389.4 / total_ll_fy2025 * 100, 1389.4, total_ll_fy2025))
