# Every non-GAAP add-back Cooper has taken outside amortization since FY2015, from the
# Q4 releases, against non-GAAP operating income. The question is simple: are the
# "one-off" charges actually one-off.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
rows = list(csv.DictReader(open(os.path.join(D, 'addbacks_annual.csv'))))
tot = []
print('year  cost of sales  opex  impairment  total  %% of non-GAAP operating income')
for r in rows:
    a, b, c = float(r['cost_of_sales_addback']), float(r['opex_addback']), float(r['impairment_addback'])
    t = a + b + c
    tot.append((r['fiscal_year'], t, float(r['non_gaap_operating_income'])))
    print('%s %10.1f %8.1f %8.1f %8.1f %8.1f%%' % (r['fiscal_year'], a, b, c, t, t / float(r['non_gaap_operating_income']) * 100))
vals = [t for _, t, _ in tot]
print('FY2015-FY2025: total %.1f, average %.1f a year, lowest %.1f, highest %.1f, years with none: %d' % (
    sum(vals), sum(vals) / len(vals), min(vals), max(vals), sum(1 for v in vals if v == 0)))
avg_share = sum(t / n for _, t, n in tot) / len(tot)
print('Average share of non-GAAP operating income: %.1f%%' % (avg_share * 100))

# What the average would take off FY2026 non-GAAP EPS if it were treated as an ordinary cost
avg = sum(vals) / len(vals)
tax = 0.184      # FY2025 tax effects (72.8) over the items they relate to, roughly
shares = 193.4   # Q3 FY2026 diluted
eps_hit = avg * (1 - tax) / shares
print('Average add-back after tax per share on today\'s count: $%.2f. FY2026 guide midpoint $4.53 becomes $%.2f, P/E at $62.28 %.1fx instead of %.1fx' % (
    eps_hit, 4.53 - eps_hit, 62.28 / (4.53 - eps_hit), 62.28 / 4.53))

print()
cats = list(csv.DictReader(open(os.path.join(D, 'addbacks_by_category.csv'))))
for r in cats:
    vals = {k: float(v) for k, v in r.items() if k not in ('period', 'source')}
    print('%-10s %s, total %.1f' % (r['period'], ', '.join('%s %.1f' % (k, v) for k, v in vals.items()), sum(vals.values())))
nine = [r for r in cats if r['period'] == '9M FY2026'][0]
ex_lit = sum(float(v) for k, v in nine.items() if k not in ('period', 'source', 'litigation_and_legal')) + 14.1
print('9M FY2026 without the $274.4m litigation charge: %.1f' % ex_lit)
q4 = [r for r in cats if r['period'] == 'Q4 FY2025'][0]
print('Q4 FY2025 alone: %.1f' % sum(float(v) for k, v in q4.items() if k not in ('period', 'source')))
