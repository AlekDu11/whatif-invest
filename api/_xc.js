// Live exchange data straight from each exchange's public API (owner 2026-12-22: «апі бірж — щоб працювало як годинник»).
// /api/quote?xc=<coingecko exchange id> → { x, t, vol, n, top:[[base,quote,price,chg,usd]…], up:[…], dn:[…] }
// One CDN-cached answer per exchange (60 s) for everyone; the exchange page refreshes it every 60 s.
// CoinGecko stays for the cross-exchange ranking, trust score and facts (daily); this is the «now» layer.

const STABLE = new Set(['USDT', 'USDC', 'USD', 'FDUSD', 'TUSD', 'DAI', 'USD1', 'USDE', 'PYUSD', 'USDP', 'BUSD', 'RLUSD', 'USDG']);
const QUOTES = ['FDUSD', 'USDT', 'USDC', 'TUSD', 'BUSD', 'USD1', 'USDE', 'BTC', 'ETH', 'BNB', 'EUR', 'TRY', 'BRL', 'JPY', 'GBP', 'AUD', 'USD', 'DAI', 'SOL', 'XRP', 'DOGE', 'TRX', 'PLN', 'UAH', 'ARS', 'MXN', 'ZAR', 'IDR', 'KRW'];

const splitSym = s => { for (const q of QUOTES) if (s.length > q.length && s.endsWith(q)) return [s.slice(0, -q.length), q]; return null };
const n = x => { const v = +x; return isFinite(v) ? v : 0 };

// each parser → rows [base, quote, last, change (fraction), quote-volume (in quote currency)]
const P = {
  binance: { u: ['https://data-api.binance.vision/api/v3/ticker/24hr'],
    p: ([d]) => (Array.isArray(d) ? d : []).map(t => { const s = splitSym(t.symbol); return s && +t.count > 0 ? [s[0], s[1], n(t.lastPrice), n(t.priceChangePercent) / 100, n(t.quoteVolume), n(t.highPrice), n(t.lowPrice), n(t.bidPrice), n(t.askPrice), n(t.volume)] : null }) },
  okex: { u: ['https://www.okx.com/api/v5/market/tickers?instType=SPOT'],
    p: ([d]) => ((d || {}).data || []).map(t => { const [b, q] = String(t.instId).split('-'); const o = n(t.open24h); return [b, q, n(t.last), o ? n(t.last) / o - 1 : 0, n(t.volCcy24h), n(t.high24h), n(t.low24h), n(t.bidPx), n(t.askPx), n(t.vol24h)] }) },
  gate: { u: ['https://api.gateio.ws/api/v4/spot/tickers'],
    p: ([d]) => (Array.isArray(d) ? d : []).map(t => { const [b, q] = String(t.currency_pair).split('_'); return [b, q, n(t.last), n(t.change_percentage) / 100, n(t.quote_volume), n(t.high_24h), n(t.low_24h), n(t.highest_bid), n(t.lowest_ask), n(t.base_volume)] }) },
  kucoin: { u: ['https://api.kucoin.com/api/v1/market/allTickers'],
    p: ([d]) => (((d || {}).data || {}).ticker || []).map(t => { const [b, q] = String(t.symbol).split('-'); return [b, q, n(t.last), n(t.changeRate), n(t.volValue), n(t.high), n(t.low), n(t.buy), n(t.sell), n(t.vol)] }) },
  mxc: { u: ['https://api.mexc.com/api/v3/ticker/24hr'],
    p: ([d]) => (Array.isArray(d) ? d : []).map(t => { const s = splitSym(t.symbol); return s ? [s[0], s[1], n(t.lastPrice), n(t.priceChangePercent), n(t.quoteVolume), n(t.highPrice), n(t.lowPrice), n(t.bidPrice), n(t.askPrice), n(t.volume)] : null }) },
  bitget: { u: ['https://api.bitget.com/api/v2/spot/market/tickers', 'https://api.bitget.com/api/v2/spot/public/symbols'],
    // «area» symbols (rSPY, rNVDA… tokenized stocks) report inflated volume → left out; base/quote from the symbols list
    p: ([d, sy]) => { const m = {}; ((sy || {}).data || []).forEach(x => m[x.symbol] = x);
      return ((d || {}).data || []).map(t => { const i = m[t.symbol]; if (i && (i.areaSymbol === 'yes' || i.status !== 'online')) return null;
        const s = i ? [String(i.baseCoin).toUpperCase(), String(i.quoteCoin).toUpperCase()] : splitSym(t.symbol); return s ? [s[0], s[1], n(t.lastPr), n(t.change24h), n(t.quoteVolume), n(t.high24h), n(t.low24h), n(t.bidPr), n(t.askPr), n(t.baseVolume)] : null }) } },
  huobi: { u: ['https://api.huobi.pro/market/tickers'],
    p: ([d]) => ((d || {}).data || []).map(t => { const s = splitSym(String(t.symbol).toUpperCase()); return s && t.open ? [s[0], s[1], n(t.close), n(t.close) / n(t.open) - 1, n(t.vol), n(t.high), n(t.low), n(t.bid), n(t.ask), n(t.amount)] : null }) },
  kraken: { u: ['https://api.kraken.com/0/public/Ticker', 'https://api.kraken.com/0/public/AssetPairs'],
    p: ([d, ap]) => { const r = (d || {}).result || {}, a = (ap || {}).result || {};
      return Object.keys(r).map(k => { const w = (a[k] || {}).wsname; if (!w) return null; let [b, q] = w.split('/'); if (b === 'XBT') b = 'BTC'; if (b === 'XDG') b = 'DOGE';
        const t = r[k], last = n((t.c || [])[0]), o = n(t.o); return [b, q, last, o ? last / o - 1 : 0, n((t.v || [])[1]) * n((t.p || [])[1]), n((t.h || [])[1]), n((t.l || [])[1]), n((t.b || [])[0]), n((t.a || [])[0]), n((t.v || [])[1])] }) } },
  gdax: { u: ['https://api.coinbase.com/api/v3/brokerage/market/products?product_type=SPOT'],
    p: ([d]) => ((d || {}).products || []).filter(t => t.status === 'online' && !t.trading_disabled).map(t => [t.base_currency_id, t.quote_currency_id, n(t.price), n(t.price_percentage_change_24h) / 100, n(t.approximate_quote_24h_volume), 0, 0, 0, 0, n(t.volume_24h)]) },
};
P.htx = P.huobi; P.mexc = P.mxc; P.okx = P.okex; P.coinbase = P.gdax;

async function J(url, ms = 9000) {
  const c = new AbortController(); const t = setTimeout(() => c.abort(), ms);
  try { const r = await fetch(url, { signal: c.signal, headers: { 'user-agent': 'Mozilla/5.0 (WhatIfStack exchange monitor)', accept: 'application/json' } }); return r.ok ? await r.json() : null }
  catch (e) { return null } finally { clearTimeout(t) }
}

function summarise(x, rows) {
  rows = rows.filter(r => r && r[0] && r[1] && r[2] > 0 && isFinite(r[4]));
  // quote → USD rate: stablecoins = 1, others from this exchange's own <quote>-USDT/USD/USDC pair
  const rate = {}; STABLE.forEach(s => rate[s] = 1);
  for (const r of rows) if (STABLE.has(r[1]) && !STABLE.has(r[0]) && (!rate[r[0]] || r[1] === 'USDT')) rate[r[0]] = r[2];
  if (!rate.EUR) rate.EUR = 1.08; if (!rate.GBP) rate.GBP = 1.27;
  const out = []; let vol = 0;
  for (const r of rows) { const k = rate[r[1]]; if (!k) continue; const usd = r[4] * k; if (!(usd > 0)) continue; vol += usd; out.push([r[0], r[1], r[2], r[3], usd, r[5] || 0, r[6] || 0, r[7] && r[8] && r[8] > r[7] ? (r[8] - r[7]) / r[8] : null, r[9] || 0, k]) }
  // sanity: a pair that claims more volume than 2× the exchange's biggest BTC pair is a broken/self-reported token (Bitget R-stocks) — drop it
  const btcV = Math.max(0, ...out.filter(r => r[0] === 'BTC').map(r => r[4]));
  const okv = r => !btcV || r[4] <= 2 * btcV || ['BTC', 'ETH'].includes(r[0]) || STABLE.has(r[0]);
  const all = out.filter(okv); vol = all.reduce((a, r) => a + r[4], 0); out.length = 0; out.push(...all);
  out.sort((a, b) => b[4] - a[4]);
  const LEV = /(\d[LS]|UP|DOWN|BULL|BEAR)$|^(SOXL|SOXS|XSOX)/;   // leveraged tokens are not «coins that moved»
  const peg = r => STABLE.has(r[1]) && Math.abs(r[2] - 1) < 0.006 && Math.abs(r[3]) < 0.004;   // unknown stablecoins (U, USD1…) look like this
  const liq = out.filter(r => r[4] >= 250000 && !STABLE.has(r[0]) && !LEV.test(r[0]) && !peg(r) && r[3] > -0.9 && r[3] < 3);   // movers: liquid, real coins, no delist/broken pairs
  const show = out.filter(r => !LEV.test(r[0]) && !peg(r) && !(STABLE.has(r[0]) && (STABLE.has(r[1]) || ['EUR', 'GBP', 'TRY', 'BRL', 'JPY'].includes(r[1]))));   // top list: no stable/stable or stable/fiat pairs
  const seen = new Set(), uniq = liq.filter(r => (seen.has(r[0]) ? false : (seen.add(r[0]), true)));
  const up = uniq.slice().sort((a, b) => b[3] - a[3]).slice(0, 6), dn = uniq.slice().sort((a, b) => a[3] - b[3]).slice(0, 6);
  const rnd = r => [r[0], r[1], +r[2].toPrecision(6), +r[3].toFixed(4), Math.round(r[4])];
  // markets table (owner 2026-12-22, CryptoRank-style): biggest 300 pairs — [base, quote, last, chg, usdVol, high, low, spread, baseVol, quoteUsd]
  const p6 = v => v ? +(+v).toPrecision(6) : 0;
  const mk = show.slice(0, 300).map(r => [r[0], r[1], p6(r[2]), +r[3].toFixed(4), Math.round(r[4]), p6(r[5]), p6(r[6]), r[7] == null ? null : +r[7].toFixed(5), Math.round(r[8]), p6(r[9])]);
  return { x, t: Date.now(), vol: Math.round(vol), n: out.length, c: new Set(out.map(r => r[0])).size, top: show.slice(0, 20).map(rnd), up: up.map(rnd), dn: dn.map(rnd), mk };
}

module.exports = async function XC(req, send) {
  const x = String((req.query || {}).xc || '').toLowerCase();
  const p = P[x];
  if (!p) return send(400, { e: 'exchange', ok: Object.keys(P) }, 'public, s-maxage=3600');
  const raw = await Promise.all(p.u.map(u => J(u)));
  if (!raw[0]) return send(502, { e: 'upstream', x }, 'public, s-maxage=20');
  let rows = []; try { rows = p.p(raw) } catch (e) { return send(502, { e: 'parse', x }, 'public, s-maxage=20') }
  return send(200, summarise(x, rows), 'public, s-maxage=60, stale-while-revalidate=120');
};
module.exports.P = P; module.exports.summarise = summarise;
