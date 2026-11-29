# Three explicit years of free cash flow to equity, a terminal value, and a cost of equity built from CAPM.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
ce = {r['item']: float(r['value']) for r in csv.DictReader(open(os.path.join(D, 'cost_of_equity.csv')))}
rf, erp, beta = ce['us_10y_treasury_25nov2026'], ce['implied_erp_1nov2026'], ce['coo_24m_beta']
adj_beta = 0.67 * beta + 0.33
print('Cost of equity: risk-free %.2f%% + beta x ERP %.2f%%' % (rf * 100, erp * 100))
for name, b in [('raw 24-month beta %.2f' % beta, beta), ('adjusted beta %.2f' % adj_beta, adj_beta), ('market beta 1.00', 1.0)]:
    print('  %-24s -> %.2f%%' % (name, (rf + b * erp) * 100))
KE = round(rf + erp, 3)   # base: market beta, because a 24-month beta through company-specific news is a weak signal
print('Base cost of equity %.1f%% (range 7.5%% to 9.5%%)' % (KE * 100))

px, sh = 62.28, 190.2
q4_net = (149.8 + 273.0) / 2 - 263.0   # Q4 FY2026 FCF before the settlement (midpoint of the range in fcf_target_test.py), less the settlement
g = 0.025
# FY2027 FCF without the inventory release at the FY2026 add-back pace (fy2027_model.py), release, FY2028 and FY2029 growth
cases = {'low': (736, 0, 0.02, 0.02), 'base': (801, 29, 0.05, 0.04), 'high': (882, 60, 0.07, 0.05)}
addback = {'FY2026 pace': 0.0, 'halfway': 17.3, '11-year average': 34.6}   # addback_cash.py

def value(f27, rel, g28, g29, ke, hit=0.0):
    f27 -= hit
    f28 = f27 * (1 + g28); f29 = f28 * (1 + g29)
    pv = (f27 + rel) / (1 + ke) + f28 / (1 + ke) ** 2 + f29 / (1 + ke) ** 3 + f29 * (1 + g) / (ke - g) / (1 + ke) ** 3
    return (pv + q4_net) / sh

print()
print('$ a share at %.1f%%:' % (KE * 100))
print('            ' + ''.join('%18s' % a for a in addback))
for k, c in cases.items():
    print('%-10s' % k + ''.join('%18.2f' % value(*c, KE, hit) for hit in addback.values()))
base = value(*cases['base'], KE, addback['halfway'])
ret = base / px - 1
sell, buy = KE - 0.05, KE + 0.05
rating = 'Sell' if ret < sell else ('Buy' if ret > buy else 'Hold')
print('Base (halfway add-backs) $%.2f, %+.1f%% against Sell %.1f%% / Buy %.1f%%: %s' % (base, ret * 100, sell * 100, buy * 100, rating))
print()
print('Base case across the cost of equity:')
for ke in [0.075, 0.08, KE, 0.09, 0.095]:
    print('  %.1f%%: ' % (ke * 100) + '  '.join('%s $%.2f' % (a, value(*cases['base'], ke, h)) for a, h in addback.items()))

# FY2027 FCF (without the release, FY2026 add-back pace basis) where the rating changes at base growth
def solve(target):
    lo, hi = 400.0, 1200.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if value(mid, 29, 0.05, 0.04, KE) < target: lo = mid
        else: hi = mid
    return mid
print()
print('FY2027 FCF without the release where it turns Sell: %.0f, Buy: %.0f' % (solve(px * (1 + sell)), solve(px * (1 + buy))))
print('FY2027 FCF without the release that today\'s price implies at base growth: %.0f' % solve(px))
