# Days of inventory on a clean cost basis for Cooper and two peers, how much
# currency and tariffs could explain, and what an unwind costs in gross margin.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
rows = list(csv.DictReader(open(os.path.join(D, 'quarterly_filings.csv'))))[1:]
m = {r['item']: float(r['value']) for r in csv.DictReader(open(os.path.join(D, 'model_inputs.csv')))}

def ngc(quarters):
    return sum(float(r['cost_of_sales_non_gaap']) for r in rows if r['quarter'] in quarters)

inv = {r['period_end']: float(r['inventory_end']) for r in rows}
c22 = ngc(['FY2022Q1', 'FY2022Q2', 'FY2022Q3', 'FY2022Q4'])
c25 = ngc(['FY2025Q1', 'FY2025Q2', 'FY2025Q3', 'FY2025Q4'])
cttm = ngc(['FY2025Q4', 'FY2026Q1', 'FY2026Q2', 'FY2026Q3'])
d22 = inv['2022-10-31'] / c22 * 365
d25 = inv['2025-10-31'] / c25 * 365
dnow = inv['2026-07-31'] / cttm * 365
print('Cooper days of inventory on trailing non-GAAP cost of sales:')
print('  Oct 2022 %.0f, Oct 2025 %.0f, Jul 2026 %.0f' % (d22, d25, dnow))

for p in csv.DictReader(open(os.path.join(D, 'peer_inventory.csv'))):
    days = float(p['inventory_usd_m']) / (float(p['cost_usd_m']) / float(p['cost_days']))
    print('  %s %s: %.0f days' % (p['company'], p['inventory_date'], days))

rel25 = (dnow - d25) / 365 * cttm
rel22 = (dnow - d22) / 365 * cttm
print()
print('Cash released going back to Oct 2025 days: %.1f, to Oct 2022 days: %.1f' % (rel25, rel22))

# Fixed cost share of standard cost. Floor: CooperVision depreciation over its cost
# of sales (assumes all of it sits in cost of sales). Ceiling: my assumption that
# other fixed plant costs (salaried labour, utilities, rent) roughly match depreciation.
floor = m['cvi_depreciation_fy25'] / m['cvi_cost_of_sales_fy25']
ceiling = 0.35
rev27 = 4410.0  # Street FY2027 revenue, for the margin-point conversion
print('Fixed share of cost: floor %.1f%% (CVI depreciation / CVI cost of sales), ceiling %.0f%% (assumption)' % (floor * 100, ceiling * 100))
for label, amt in [('per $100m released', 100.0), ('back to Oct 2025 days', rel25), ('back to Oct 2022 days', rel22)]:
    lo, hi = floor * amt, ceiling * amt
    print('  %-24s margin cost $%.1fm to $%.1fm, %.2f to %.2f points of FY2027 revenue' % (
        label, lo, hi, lo / rev27 * 100, hi / rev27 * 100))

# Currency. Every non-dollar currency Cooper makes lenses in fell against the dollar in Q3.
fx = {r['currency']: (float(r['usd_value_30apr2026']), float(r['usd_value_31jul2026'])) for r in csv.DictReader(open(os.path.join(D, 'fx_q3_fy2026.csv')))}
moves = {}
for c, (a, b) in fx.items():
    moves[c] = (a / b - 1) if c == 'HUF' else (b / a - 1)
print()
print('Q3 currency moves against the dollar: ' + ', '.join('%s %.1f%%' % (c, v * 100) for c, v in moves.items()))
worst = min(moves.values())
start_inv = inv['2026-04-30']
reported = inv['2026-07-31'] - start_inv
print('Q3 reported inventory change %.1f. FX drag at most %.1f (all stock in the weakest of these), so ex-FX build %.1f to %.1f' % (
    reported, worst * start_inv, reported, reported - worst * start_inv))

# Tariffs. Capitalised tariffs sit in inventory until the lens is sold.
tar = m['tariffs_fy26_guide_june']
print()
print('Tariffs: guide %.0f (March) to %.0f (June). At %.0f days, at most %.1f of tariff cost sits in inventory as a level' % (
    m['tariffs_fy26_guide_march'], tar, dnow, tar * dnow / 365))

# Cross-check: the cash flow statement's inventory line leaves out currency translation,
# so comparing it with the balance-sheet change shows how much translation moves the series.
print()
for r in csv.DictReader(open(os.path.join(D, 'inventory_cf_vs_bs.csv'))):
    cf, bs = float(r['cash_flow_inventory_increase']), float(r['balance_sheet_inventory_change'])
    print('%s cash flow statement %.1f, balance sheet %.1f, difference %+.1f' % (r['fiscal_year'], cf, bs, bs - cf))

# Dollars against lenses. Cost per lens rises with tariffs and with new depreciation,
# so flat production in dollars means fewer lenses.
cost26 = cttm
tariff_share = tar / cost26
dep_share = (190.6 - 178.2) / cost26   # FY2026 depreciation growth, capex_and_depreciation.py
print('Tariffs are %.1f%% of trailing non-GAAP cost of sales and FY2026 depreciation growth another %.1f%%, so cost per lens is rising something like %.1f%% to %.1f%% a year from these two alone' % (
    tariff_share * 100, dep_share * 100, dep_share * 100, (tariff_share + dep_share) * 100))
