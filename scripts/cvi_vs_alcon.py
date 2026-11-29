# CooperVision organic growth against Alcon's contact lenses (constant currency), nearest quarters.
# Cooper's fiscal quarters end a month after Alcon's calendar quarters, so these pairs overlap by two months.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, '..', 'data', 'cvi_organic_vs_alcon_contact_lenses.csv')) as f:
    r = list(csv.DictReader(f))
for x in r:
    gap = float(x['cvi_organic_growth_pct']) - float(x['alcon_contact_lens_cc_growth_pct'])
    print(f"{x['cooper_fiscal_quarter']}  CVI {x['cvi_organic_growth_pct']:>3}%  Alcon {x['alcon_quarter_nearest']} {x['alcon_contact_lens_cc_growth_pct']:>3}%  gap {gap:+.0f} pts")
def avg(rows, k): return sum(float(x[k]) for x in rows) / len(rows)
for name, sl in [('FY2024 (four quarters)', r[1:5]), ('FY2025 (four quarters)', r[5:9]), ('FY2026 first nine months', r[9:12])]:
    c, a = avg(sl, 'cvi_organic_growth_pct'), avg(sl, 'alcon_contact_lens_cc_growth_pct')
    print(f"{name}: CVI {c:.1f}% vs Alcon {a:.1f}%, gap {c-a:+.1f} pts")
print("Q4 FY2026 CVI guide: -2% to 0% organic; Alcon Q3 2026 contact lenses +5% constant currency (6-K 10 Nov 2026)")
