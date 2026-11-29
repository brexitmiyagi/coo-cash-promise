# My FY2026 and FY2027 numbers next to the Street and next to Cooper's own cash plan.
# Filing inputs are in data/model_inputs.csv. The assumptions are in the cases below,
# and each one points to the script or filing it comes from.
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
m = {r['item']: float(r['value']) for r in csv.DictReader(open(os.path.join(D, 'model_inputs.csv')))}
st = {r['item']: float(r['value']) for r in csv.DictReader(open(os.path.join(D, 'street_consensus_sa.csv')))}

# FY2026: nine months reported plus Q4 at the guide midpoints.
q4_rev = (m['total_q4_guide_low'] + m['total_q4_guide_high']) / 2
q4_cvi = (m['cvi_q4_guide_low'] + m['cvi_q4_guide_high']) / 2
q4_eps = (m['q4_eps_guide_low'] + m['q4_eps_guide_high']) / 2
rev26 = m['net_sales_9m_fy26'] + q4_rev
cvi26 = m['cvi_9m_fy26_sales'] + q4_cvi
csi26 = rev26 - cvi26
eps26 = m['nongaap_eps_9m_fy26'] + q4_eps
# Q1 interest isn't in my inputs, so 9M interest is taken as three times the Q2/Q3 average
leak = 1 - m['nongaap_net_income_9m_fy26'] / (m['nongaap_operating_income_9m_fy26'] - 3 * (m['q2_nongaap_interest'] + m['q3_nongaap_interest']) / 2)
dep26 = 190.6   # capex_and_depreciation.py
print('FY2026E: revenue %.0f (CVI %.0f, CSI %.0f), non-GAAP EPS %.2f. Street %.0f / %.2f' % (rev26, cvi26, csi26, eps26, st['fy2026_revenue_usd_m'], st['fy2026_eps']))
print('Q4 FY2026E at guide midpoints: revenue %.1f, EPS %.2f. Street %.0f / %.2f' % (q4_rev, q4_eps, st['fq4_2026_revenue_usd_m'], st['fq4_2026_eps']))
print('Tax and other below operating income, 9M FY2026: %.1f%%' % (leak * 100))

GM_RUN = 0.667   # Q3 FY2026 non-GAAP gross margin
cases = {
    # dep: FY2027 depreciation (capex_and_depreciation.py). release: inventory released.
    # fixed: fixed share of cost (inventory_checks.py). capex: built-up range, Cooper's 5% in the high case.
    # other: the FCF bridge items fcf_backtest.py measures (FY2023-25 average, FY2026 run rate, half the one-offs rolling off).
    'low':  dict(cvi=0.015, csi=0.03, dep=231, release=0,  fixed=0.25,  opex=0.408, capex=280, other=-105),
    'base': dict(cvi=0.030, csi=0.04, dep=206, release=29, fixed=0.25,  opex=0.406, capex=249, other=-81),
    'high': dict(cvi=0.050, csi=0.05, dep=196, release=60, fixed=0.164, opex=0.404, capex=219, other=-50),
}
interest, shares, sbc, ar = 95.0, 189.0, 72.0, -25.0
out = {}
for k, c in cases.items():
    rev = cvi26 * (1 + c['cvi']) + csi26 * (1 + c['csi'])
    dep_hit = (c['dep'] - dep26) / rev           # extra depreciation, almost all of it in cost of sales
    rel_hit = c['release'] * c['fixed'] / rev    # overhead no longer spread over lenses
    gm = GM_RUN - dep_hit - rel_hit
    op = rev * (gm - c['opex'])
    ni = (op - interest) * (1 - leak)
    eps = ni / shares
    fcf = ni + c['dep'] + sbc - c['capex'] + c['other'] + ar + c['release']
    out[k] = dict(rev=rev, gm=gm, eps=eps, fcf=fcf, fcf_norm=fcf - c['release'])
    print('FY2027E %-4s revenue %.0f (%+.1f%%), GM %.2f%% (depreciation -%.2f, release -%.2f), EPS %.2f, capex %d, FCF %.0f (%.0f without the release)' % (
        k, rev, (rev / rev26 - 1) * 100, gm * 100, dep_hit * 100, rel_hit * 100, eps, c['capex'], fcf, fcf - c['release']))
print('Street FY2027: revenue %.0f (%+.1f%%), EPS %.2f' % (st['fy2027_revenue_usd_m'], (st['fy2027_revenue_usd_m'] / rev26 - 1) * 100, st['fy2027_eps']))

b = out['base']
cooper_capex = 0.05 * b['rev']
print('Cooper\'s plan on my base case (capex at 5%% of revenue, %.0f): FCF %.0f' % (cooper_capex, b['fcf'] + cases['base']['capex'] - cooper_capex))
fy26_lo, fy26_hi = 414.9, 538.1
fy28 = b['fcf_norm'] * 1.05 + cases['base']['release']
print('FY2026-28 on my base case: %.0f to %.0f against more than $2,200m (FY2028 %.0f)' % (fy26_lo + b['fcf'] + fy28, fy26_hi + b['fcf'] + fy28, fy28))
print('Needed in each of FY2027 and FY2028: 831 to 893')
