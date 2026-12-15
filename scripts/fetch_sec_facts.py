#!/usr/bin/env python3
"""Official reported numbers of US companies from SEC XBRL «company facts» (owner 2026-12-16: «trader-skill — офіційні цифри з SEC»).

Uses the quarter builder from trader-skill (scripts/vendor/trader_facts.py, MIT): restatements win,
Q4 = full year minus three quarters (marked derived). Keeps per stock the last 8 quarters, the last
5 fiscal years and trailing-12-month totals in data/secfacts.json. Rotates: the stalest PER_RUN
stocks each run (SEC asks for ≤ 10 requests/s and a User-Agent with a contact e-mail).

    python3 scripts/fetch_sec_facts.py [N]
"""
import datetime as dt
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'vendor'))
import trader_facts as F  # noqa: E402

OUT = os.path.join(ROOT, 'data', 'secfacts.json')
UA = os.environ.get('SEC_USER_AGENT') or 'WhatIfStack support@whatifstack.com'
PER_RUN = int(sys.argv[1]) if len(sys.argv) > 1 else 150


def annual(cf, key):
    """{fiscal-year end: value} from 10-K/20-F full-year periods (350–380 days)."""
    unit = 'USD/shares' if key == 'eps_diluted' else 'USD'
    out = {}
    for concept in F.CONCEPTS[key]:
        for (start, end), f in F.periods(F.facts_for(cf, concept, unit)).items():
            if 350 <= (F._date(end) - F._date(start)).days <= 380 and end not in out and f.get('form', '').split('/')[0] in ('10-K', '20-F', '40-F'):
                out[end] = f['val']
    return out


def compact(cf):
    r = F.analyse(cf, quarters=8)
    q = [{'e': x['end'], 'fq': x['fiscal'].strip(), 'rev': x['revenue'], 'ni': x['net_income'], 'eps': x['eps_diluted'],
          'gm': x['gross_margin'], 'om': x['operating_margin'], 'nm': x['net_margin'], 'ry': x['revenue_yoy'],
          'ey': x['eps_yoy'], 'dv': 1 if x['derived'] else 0, 'fm': x['form'], 'fd': x['filed']} for x in r['rows']]
    ys = {k: annual(cf, k) for k in ('revenue', 'net_income', 'eps_diluted')}
    ends = sorted(set(ys['revenue']) | set(ys['net_income']), reverse=True)[:5]
    y = [{'e': e, 'rev': ys['revenue'].get(e), 'ni': ys['net_income'].get(e),
          'eps': round(ys['eps_diluted'][e], 2) if e in ys['eps_diluted'] else None} for e in ends]
    return {'cik': r['cik'], 'name': r['entity'], 'q': q, 'y': y, 'ttm': r['ttm']}


def main():
    m = json.load(open(os.path.join(ROOT, 'data', 'market.json'), encoding='utf-8'))['assets']
    us = {a: v for a, v in m.items() if v.get('cat') == 'stock' and not v.get('mkt') and v.get('yahoo') and '.' not in v['yahoo']}
    old = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {}
    data = old.get('s') or {}
    fe = F.Fetcher(ua=UA, pause=0.12)
    tick = {str(v['ticker']).upper(): str(v['cik_str']).zfill(10) for v in fe.json(F.TICKERS_URL, 'company_tickers.json').values()}
    # stalest first; never-fetched before everything; skip ids SEC has no XBRL for (retry after 30 days)
    today = dt.date.today().isoformat()
    ss = json.load(open(os.path.join(ROOT, 'data', 'stockstats.json'), encoding='utf-8'))
    mc = lambda a: (ss.get(us[a]['yahoo']) or {}).get('mcap') or 0
    order = sorted(us, key=lambda a: ((data.get(a) or {}).get('at') or '', -mc(a)))   # biggest companies first
    n = ok = 0
    for aid in order:
        if n >= PER_RUN:
            break
        t = us[aid]['yahoo'].upper().replace('-', '.')
        cik = tick.get(t) or tick.get(t.replace('.', '-'))
        prev = data.get(aid) or {}
        if prev.get('none') and prev.get('at', '') > (dt.date.today() - dt.timedelta(days=30)).isoformat():
            continue
        if not cik:
            data[aid] = {'none': 1, 'at': today}
            continue
        n += 1
        try:
            cf = fe.json(F.FACTS_URL % cik, 'x')
            c = compact(cf)
            c['at'] = today
            data[aid] = c
            ok += 1
        except (F.FactsError, KeyError, ValueError, TypeError) as e:
            data[aid] = {'none': 1, 'at': today, 'err': str(e)[:120]}
    out = {'updated': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M'),
           'src': 'https://www.sec.gov/edgar/sec-api-documentation', 's': dict(sorted(data.items()))}
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    have = sum(1 for v in data.values() if v.get('q'))
    print(f'US stocks {len(us)}; fetched {n}, ok {ok}; with SEC numbers {have}')


if __name__ == '__main__':
    main()
