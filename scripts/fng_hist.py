"""Full Crypto Fear & Greed history (alternative.me, since 2018-02-01) + Bitcoin daily closes (Binance public data)
→ data/fng.json for the /fear-and-greed/ page (owner 2026-12-04).

Format: {"start": "YYYY-MM-DD", "v": [index per day, null if missing], "btc": [BTC close per day, null if missing], "updated": "..."}
"""
import json
import os
import time
import urllib.request
from datetime import date, datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'fng.json')
UA = {'User-Agent': 'Mozilla/5.0 (WhatIfStack data bot; +https://whatifstack.com)'}


def get(url, tries=3):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                return json.load(r)
        except Exception as e:
            print('GET failed', url[:80], e)
            time.sleep(3 * (k + 1))
    return None


def main():
    f = get('https://api.alternative.me/fng/?limit=0&format=json')
    if not f or not f.get('data'):
        raise SystemExit('no Fear & Greed data')
    fng = {}
    for x in f['data']:
        d = datetime.fromtimestamp(int(x['timestamp']), timezone.utc).date()
        fng[d] = int(x['value'])
    start, end = min(fng), max(fng)
    btc = {}
    t = int(datetime(start.year, start.month, start.day, tzinfo=timezone.utc).timestamp() * 1000)
    while True:
        k = get(f'https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1d&startTime={t}&limit=1000')
        if not k:
            break
        for row in k:
            btc[datetime.fromtimestamp(row[0] / 1000, timezone.utc).date()] = round(float(row[4]), 2)
        if len(k) < 1000:
            break
        t = k[-1][0] + 86400000
    n = (end - start).days + 1
    days = [start + timedelta(i) for i in range(n)]
    out = {'start': start.isoformat(), 'v': [fng.get(d) for d in days], 'btc': [btc.get(d) for d in days],
           'updated': datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M')}
    with open(OUT, 'w') as fh:
        json.dump(out, fh, separators=(',', ':'))
    print(f'{n} days {start}…{end}, fng {len(fng)}, btc {len(btc)}')


if __name__ == '__main__':
    main()
