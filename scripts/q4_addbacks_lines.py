# Line-by-line read of a Cooper earnings release's operating income reconciliation.
# Usage: python3 q4_addbacks_lines.py <path to the release saved as text or html>
# Run on the FY2025 Q4 release it reproduces the $97.8m quarter used in the post.
import re, sys, html

if len(sys.argv) < 2:
    sys.exit('Give it a file: python3 %s <saved filing>' % sys.argv[0].split('/')[-1])

raw = open(sys.argv[1], encoding='utf8', errors='ignore').read()
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', raw)))
i = t.find('GAAP Operating Income')
seg = t[i:t.find('Non-GAAP Operating Income', i) + 120]
rows = re.findall(r'([A-Z][A-Za-z ,\-&]+?)(?: \(\d\))? \$? ?(\(?[\d,.]+\)?|—) [\d—]+ ?%? \$? ?(\(?[\d,.]+\)?|—) [\d—]+ ?%? \$? ?(\(?[\d,.]+\)?|—) [\d—(),]+ ?%? \$? ?(\(?[\d,.]+\)?|—)', seg)
def n(x):
    if x == '—': return 0.0
    neg = x.startswith('(')
    v = float(x.strip('()').replace(',', ''))
    return -v if neg else v
q_total = 0.0
print('line                                          this quarter   year-ago quarter   year   prior year')
for name, a, b, c, d in rows:
    name = name.strip()
    print('%-44s %10.1f %14.1f %10.1f %10.1f' % (name, n(a), n(b), n(c), n(d)))
    if name not in ('GAAP Operating Income', 'Total', 'Non-GAAP Operating Income') and not name.startswith('Amortization'):
        q_total += n(a)
print()
print('Quarter add-backs outside amortization: %.1f (Thursday line: above 50 means the one-offs are back)' % q_total)
foot = re.findall(r'(\$ ?[\d.]+ million (?:write-off of inventory|of inventory write-offs|inventory write-offs)[^.]*)', t)
for f in foot[:6]:
    print('  inventory write-off mention:', f[:160])
