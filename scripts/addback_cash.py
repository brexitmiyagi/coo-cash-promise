# How much of the add-backs is cash, and what free cash flow looks like if they run
# at this year's pace, halfway back to the 11-year average, or at the average.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
m = {r['item']: float(r['value']) for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'addback_cash_share.csv')))}
noncash = m['fy2025_noncash_long_lived_writeoffs_exit'] + m['fy2025_noncash_inventory_writeoffs_exit'] + m['q4_fy2025_noncash_inventory_writeoff_optimization']
cash_share = 1 - noncash / m['fy2025_addbacks_ex_amortization']
pace = m['nine_month_fy2026_addbacks_ex_litigation'] / 0.75
avg = m['eleven_year_average_addbacks']
tax = 0.184
print('FY2025 add-backs %.1f, of which named non-cash write-offs %.1f, so cash share about %.0f%%' % (m['fy2025_addbacks_ex_amortization'], noncash, cash_share * 100))
print('FY2026 pace %.1f a year, 11-year average %.1f' % (pace, avg))
base_fcf = 801.0   # fy2027_model.py, FCF without the inventory release, add-backs at the FY2026 pace
for name, level in [('FY2026 pace', pace), ('halfway', (pace + avg) / 2), ('11-year average', avg)]:
    hit = (level - pace) * cash_share * (1 - tax)
    print('%-16s add-backs %.0f -> extra after-tax cash %.1f -> FY2027 FCF without release %.0f' % (name, level, hit, base_fcf - hit))
