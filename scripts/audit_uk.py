"""Data audit of every Ukrainian asset page (owner 2026-12-17: «все чітко і ясно, дані якісні»).

python3 scripts/audit_uk.py  → reports/audit-uk.md (counts + lists of assets per problem).
Read-only: changes nothing, only reports.
"""
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as b  # noqa: E402

L = 'uk'
P = defaultdict(list)
n = defaultdict(int)


def tk(aid):
    return f"{b.A[aid].get('tk', aid)} ({aid})"


for aid, a in b.A.items():
    if not b.has_page(L, aid):
        continue
    cat = a.get('cat')
    n[cat] += 1
    p = a.get('price')
    if not p or p <= 0:
        P['Немає ціни'].append(tk(aid))
        continue
    hist = a.get('p') or []
    if len(hist) < (2 if cat == 'crypto' else 6):
        P['Коротка історія цін (< 2 міс. крипта / < 6 міс. інші)'].append(tk(aid))
    if a.get('end') and b.ym2i(a['end']) < b.END_I - 1:
        P['Застарілі ціни (останній місяць даних давно)'].append(f"{tk(aid)} — {a['end']}")
    ch = a.get('chg')
    if ch is not None and abs(ch) > 0.5:
        P['Підозріла зміна за 24 год (> 50 %)'].append(f'{tk(aid)} {ch:+.0%}')
    c7 = a.get('c7')
    if c7 is not None and abs(c7) > 1.5:
        P['Підозріла зміна за 7 днів (> 150 %)'].append(f'{tk(aid)} {c7:+.0%}')
    if not (b.DESC.get(L, {}).get(aid) or b.PROFILES.get(L, {}).get(aid)):
        P['Немає українського опису'].append(tk(aid))
    if not b.has_analysis(aid, L):
        n[cat + '_noan'] += 1
    if not b.page_ok(aid, L):
        n[cat + '_noindexready'] += 1
    if cat == 'stock':
        st = b.STOCKSTATS.get(a.get('yahoo') or '')
        if not st:
            P['Акція без ключових цифр (сектор, капіталізація…)'].append(tk(aid))
    if cat == 'crypto' and not a.get('mcap'):
        P['Крипта без капіталізації'].append(tk(aid))
    try:
        rh = (b.rec_high(aid) or (None,))[0]
    except Exception:
        rh = None
    if rh and p > rh * 1.02:
        P['Рекорд нижчий за поточну ціну'].append(f'{tk(aid)} рекорд {rh:.4g} < ціна {p:.4g}')
    if cat in ('stock', 'etf', 'crypto') and not a.get('logo') and aid not in (b.SPRITE.get('ids') or {}):
        P['Немає логотипа'].append(tk(aid))
    tvs = b.tv_symbol(a)
    if not tvs and len(hist) < 2:
        P['Немає графіка'].append(tk(aid))

os.makedirs(os.path.join(b.ROOT, 'reports'), exist_ok=True)
out = [f'# Аудит українських сторінок активів — {b.UPDATED}', '',
       f"Сторінок: крипта {n['crypto']}, акції {n['stock']}, ETF {n['etf']}, метали {n['metal']}, сировина {n['cmd']}.",
       f"Без українського аналізу: крипта {n['crypto_noan']}, акції {n['stock_noan']}, ETF {n['etf_noan']}.",
       f"Неповні (не проходять page_ok): крипта {n['crypto_noindexready']}, акції {n['stock_noindexready']}, ETF {n['etf_noindexready']}.", '',
       '| Проблема | Кількість |', '|---|---|']
out += [f'| {k} | {len(v)} |' for k, v in sorted(P.items(), key=lambda kv: -len(kv[1]))]
for k, v in sorted(P.items(), key=lambda kv: -len(kv[1])):
    out += ['', f'## {k} ({len(v)})', ''] + [f'- {x}' for x in v[:300]] + ([f'- … ще {len(v) - 300}'] if len(v) > 300 else [])
open(os.path.join(b.ROOT, 'reports', 'audit-uk.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out[:20]))
