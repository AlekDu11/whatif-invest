"""Real record highs for stocks / ETFs / metals / commodities from DAILY Yahoo highs (split-aware) -> data/stock_ath.json.

Owner 2026-11-29: «the record must be the real maximum, and it must understand splits». Yahoo's daily High with
auto_adjust=False is already adjusted for splits (not for dividends), so the highest daily High over the whole history
is the record people see on Yahoo / Google. The monthly-close record in build.py was only a fallback.

data/stock_ath.json: {asset id: [record high (local currency), "YYYY-MM-DD", last close (local currency), "YYYY-MM-DD asof"]}
build.py converts to USD with today's price: record_usd = price_usd_now * high / last_close (same currency units, so
pence/agorot/cents cancel out).
Each run: every known entry gets the last ~10 trading days (cheap, batched) so new records and the last close stay
fresh; up to NEW_MAX assets without an entry get their full daily history. Run by .github/workflows/stock-ath.yml.
"""
import json, os, sys, time
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data/stock_ath.json')
MARKET = os.path.join(ROOT, 'data/market.json')
NEW_MAX = int(os.environ.get('ATH_NEW_MAX', 800))
BUDGET = int(os.environ.get('ATH_BUDGET', 40 * 60))
T0 = time.time()
CATS = ('stock', 'etf', 'metal', 'cmd')


def frame(df, t, many):
    try:
        f = df[t] if many else df
        return f[['High', 'Close']].dropna()
    except Exception:
        return None


def fetch(tickers, period):
    import yfinance as yf
    out = {}
    step = 50 if period == 'max' else 200
    for k in range(0, len(tickers), step):
        if time.time() - T0 > BUDGET:
            print('time budget reached'); break
        chunk = tickers[k:k + step]
        try:
            df = yf.download(chunk, period=period, interval='1d', auto_adjust=False, actions=False,
                             group_by='ticker', threads=True, progress=False)
        except Exception as e:
            print('batch failed', e); continue
        for t in chunk:
            f = frame(df, t, len(chunk) > 1)
            if f is None or f.empty:
                continue
            hi = f['High']
            i = hi.idxmax()
            out[t] = (float(hi.max()), i.strftime('%Y-%m-%d'), float(f['Close'].iloc[-1]), f.index[-1].strftime('%Y-%m-%d'))
    return out


def main():
    A = json.load(open(MARKET, encoding='utf-8'))['assets']
    ys = {aid: a['yahoo'] for aid, a in A.items() if a.get('cat') in CATS and a.get('yahoo') and not str(a['yahoo']).startswith('MOEX:')}
    db = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {}
    db = {k: v for k, v in db.items() if k in ys}
    known = [a for a in ys if a in db]
    new = [a for a in ys if a not in db][:NEW_MAX]
    # 1) full history for assets we have never measured
    if new:
        r = fetch([ys[a] for a in new], 'max')
        for a in new:
            v = r.get(ys[a])
            if v and v[0] > 0 and v[2] > 0:
                db[a] = [float(f'{v[0]:.6g}'), v[1], float(f'{v[2]:.6g}'), v[3]]
        print(f'new: {sum(1 for a in new if a in db)}/{len(new)}')
    # 2) recent days for the rest: new record? fresh last close
    if known:
        r = fetch([ys[a] for a in known], '1mo')
        up = rec = 0
        for a in known:
            v = r.get(ys[a])
            if not v or v[2] <= 0:
                continue
            e = db[a]
            if v[0] > e[0]:
                e[0], e[1] = float(f'{v[0]:.6g}'), v[1]; rec += 1
            e[2], e[3] = float(f'{v[2]:.6g}'), v[3]; up += 1
        print(f'refreshed: {up}/{len(known)}, new records: {rec}')
    json.dump(dict(sorted(db.items())), open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('total', len(db), 'of', len(ys))


if __name__ == '__main__':
    main()
