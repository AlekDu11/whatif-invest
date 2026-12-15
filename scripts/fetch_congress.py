#!/usr/bin/env python3
"""US House members' stock trades (owner 2026-12-16: «trader-skill — угоди конгресменів»).

Reads the House Clerk's public disclosure index and the Periodic Transaction Reports (PTRs)
with the parser from trader-skill (scripts/vendor/trader_ptr.py, MIT) and keeps the last
365 days in data/congress.json. Each PTR is downloaded once (cached by DocID); at most
MAX_NEW new PDFs per run. Needs `pdftotext` (poppler-utils).

    python3 scripts/fetch_congress.py            # update data/congress.json
"""
import datetime as dt
import json
import os
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'vendor'))
import trader_ptr as P  # noqa: E402

OUT = os.path.join(ROOT, 'data', 'congress.json')
MAX_NEW = int(os.environ.get('CONGRESS_MAX_NEW', '80'))
KEEP_DAYS = 365
P.UA = 'WhatIfStack (+https://whatifstack.com; support@whatifstack.com)'


def main():
    today = dt.date.today()
    cut = (today - dt.timedelta(days=KEEP_DAYS)).isoformat()
    old = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {}
    docs = {k: v for k, v in (old.get('docs') or {}).items() if (v.get('f') or '') >= cut}
    bad = set(old.get('bad') or [])
    idx = []
    for y in sorted({today.year, (today - dt.timedelta(days=KEEP_DAYS)).year}):
        try:
            idx += P.select(P.load_index(y), kind='P', since=cut)
        except P.PtrError as e:
            print('index', y, e)
    todo = [r for r in idx if r['doc_id'] not in docs and r['doc_id'] not in bad]
    todo.sort(key=lambda r: r['filed'] or '', reverse=True)   # newest first
    print(f'index: {len(idx)} PTRs in {KEEP_DAYS} d, cached {len(docs)}, new {len(todo)} (this run ≤ {MAX_NEW})')
    n = 0
    for r in todo[:MAX_NEW]:
        try:
            pdf = P.download(r['url'])
        except P.PtrError as e:
            print('  skip', r['doc_id'], e)
            continue
        with tempfile.NamedTemporaryFile(suffix='.pdf') as fh:
            fh.write(pdf)
            fh.flush()
            text = P.pdf_to_text(fh.name)
        rows = P.parse_ptr_text(text, r['filed'])['rows'] if text else []
        if not rows:   # scanned (handwritten) PTRs have no text layer — remember, do not retry
            bad.add(r['doc_id'])
        out = []
        for x in rows:
            o = {'n': x['asset'][:120], 't': x.get('ticker'), 'k': x['type'], 'dt': x['date'], 'a': x['amount'],
                 'lo': x.get('amount_low'), 'hi': x.get('amount_high'), 'o': x['owner'], 'at': x.get('asset_type')}
            if x.get('option'):
                o['op'] = x['option']['kind']
            out.append(o)
        docs[r['doc_id']] = {'m': r['name'], 'last': r['last'], 'st': r['district'], 'f': r['filed'], 'url': r['url'], 'rows': out}
        n += 1
        time.sleep(0.4)
    data = {'updated': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M'),
            'src': 'https://disclosures-clerk.house.gov/FinancialDisclosure',
            'docs': dict(sorted(docs.items(), key=lambda kv: kv[1]['f'] or '', reverse=True)),
            'bad': sorted(bad)[-3000:]}
    json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    rows = sum(len(v['rows']) for v in docs.values())
    print(f'fetched {n} new PTRs; {len(docs)} PTRs with {rows} trades kept')


if __name__ == '__main__':
    main()
