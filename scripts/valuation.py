# Stand-alone value and rating, a sensitivity grid, and the two kinds of buyer kept separate.
# Method, fixed before I looked at the result:
#  1. The rating and target come from Cooper on its own. A takeover is a scenario,
#     not a probability baked into the target.
#  2. Stand-alone value = FY2027 free cash flow after interest, without the one-off
#     inventory release, capitalised at an 8.5% cost of equity and 2.5% growth,
#     less the $263.0m settlement paid after the July balance sheet.
#  3. Two sale scenarios. A strategic buyer at the midpoint of Bausch + Lomb's and
#     Alcon's five-year average trailing EV/EBITDA, for CooperVision alone. A private
#     equity buyer at the forward multiple Blackstone and TPG agreed for Hologic,
#     for the whole company.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
inp = {r['item']: float(r['value']) for r in csv.DictReader(open(os.path.join(D, 'coo_inputs.csv')))}
peers = {r['ticker']: r for r in csv.DictReader(open(os.path.join(D, 'peer_multiples_sa.csv')))}
deals = {r['deal']: r for r in csv.DictReader(open(os.path.join(D, 'deal_precedents.csv')))}

px = inp['price_usd_27nov2026']
sh = inp['shares_outstanding_m_3sep2026']
settle = inp['ivf_settlement_paid_aug2026_usd_m'] - inp['ivf_settlement_paid_by_insurance_usd_m']
ke, g = 0.085, 0.025
sell_line, buy_line = ke - 0.05, ke + 0.05

def value(f, k=ke, gr=g):
    return (f / (k - gr) - settle) / sh

# FY2027 FCF without the inventory release, from fy2027_model.py
fcf = {'low': 736.0, 'base': 801.0, 'high': 882.0}
print('Stand-alone value:')
for k, f in fcf.items():
    print('  %-4s FCF %.0f -> $%.2f (%+.1f%%)' % (k, f, value(f), (value(f) / px - 1) * 100))
ret = value(fcf['base']) / px - 1
rating = 'Sell' if ret < sell_line else ('Buy' if ret > buy_line else 'Hold')
print('Base expected return %+.1f%%, Sell below %.1f%%, Buy above %.1f%%: %s' % (ret * 100, sell_line * 100, buy_line * 100, rating))
print('FCF the price implies: %.0f' % ((px * sh + settle) * (ke - g)))
for name, line in [('Sell below', sell_line), ('Buy above', buy_line)]:
    print('%s: FY2027 FCF without the release of %.0f' % (name, (px * (1 + line) * sh + settle) * (ke - g)))

print()
print('Sensitivity, $ a share at base FCF %.0f (rows cost of equity, columns growth):' % fcf['base'])
gs = [0.015, 0.02, 0.025, 0.03, 0.035]
print('        ' + ''.join('%8.1f%%' % (x * 100) for x in gs))
for k in [0.075, 0.08, 0.085, 0.09, 0.095]:
    print('%6.1f%% ' % (k * 100) + ''.join('%9.2f' % value(fcf['base'], k, x) for x in gs))
print('Sensitivity, $ a share at 8.5%/2.5% (FCF without release):')
for f in [700, 750, 800, 850, 900]:
    print('  %d -> $%.2f (%+.1f%%)' % (f, value(f), (value(f) / px - 1) * 100))

# Sale scenarios
cvi_ebitda, csi_ebitda, corp = 971.6, 318.5, -90.4
nd = 2650.9
a5, b5 = float(peers['ALC']['ev_ebitda_ttm_5y_avg']), float(peers['BLCO']['ev_ebitda_ttm_5y_avg'])
mid5 = (a5 + b5) / 2
strat = (mid5 * cvi_ebitda + 10 * (csi_ebitda + corp) - nd) / sh
h = deals['Hologic by Blackstone and TPG']
holx = float(h['ev_usd_bn']) * 1000 / float(h['forward_ebitda_usd_m'])
fwd = cvi_ebitda * 1.03 + csi_ebitda * 1.04 + corp   # FY2027-ish EBITDA on my base growth
pe = (holx * fwd - nd) / sh
print()
print('Strategic buyer, CooperVision at peers\' five-year average %.1fx: $%.2f' % (mid5, strat))
print('Private equity, whole company at Hologic\'s %.1fx forward: forward EBITDA %.0f -> $%.2f' % (holx, fwd, pe))
print('Each 1x on CooperSurgical\'s multiple: $%.2f a share' % (csi_ebitda / sh))
print('Multiple today\'s price puts on CooperVision: %.1fx' % ((px * sh + nd - 10 * (csi_ebitda + corp)) / cvi_ebitda))
print('Net debt after settlement / trailing segment EBITDA: %.1fx (covenant maximum 3.75x)' % (nd / (cvi_ebitda + csi_ebitda + corp)))
