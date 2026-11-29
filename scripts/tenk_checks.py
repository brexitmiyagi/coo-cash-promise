# Pull the lines I care about out of a Cooper 10-K: allowance, PP&E and construction in
# progress, segment capex/depreciation/assets, geography, inventory, and any wording on
# credit losses or segment inventory. Usage: python3 tenk_checks.py <10-K html>
import re, sys, html

if len(sys.argv) < 2:
    sys.exit('Give it a file: python3 %s <saved filing>' % sys.argv[0].split('/')[-1])

t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', open(sys.argv[1], encoding='utf8', errors='ignore').read())))
def show(label, pat, width=500, n=1):
    ms = list(re.finditer(pat, t))
    print('## %s (%d found)' % (label, len(ms)))
    for m in ms[:n]:
        print('  ' + t[m.start():m.start() + width])
show('Allowance on the balance sheet', r'Trade accounts receivable, net of allowance', 220)
show('PP&E table with construction in progress', r'Land and improvements \$', 420)
show('Inventory note', r'Raw materials \$', 260)
show('Segment table', r'\d{4} Net sales \$ [\d,.]+ \$ [\d,.]+ \$ — ', 900)
show('Geography table', r'Information by geographical area', 700)
for kw in ['provision for credit losses', 'credit loss expense', 'write-offs of receivables', 'bad debt', 'Schedule II', 'Valuation and Qualifying', 'practical expedient']:
    show('Wording: ' + kw, re.escape(kw), 400, 2)
for kw in ['inventory by segment', 'CooperVision inventor', 'CooperSurgical inventor']:
    show('Wording: ' + kw, re.escape(kw), 300, 2)
