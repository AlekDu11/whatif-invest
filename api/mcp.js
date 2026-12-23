// WhatIfStack MCP connector (owner 2026-12-18: «бути всередині ШІ — Claude і ChatGPT»): a remote MCP server (Streamable HTTP,
// stateless, JSON responses) at https://whatifstack.com/mcp. Read-only market data from our own site: live prices, «what if»
// calculator on our monthly history, comparisons, our written analyses, market mood and Ukrainian OVDP / deposits / taxes.
// Every answer links back to whatifstack.com and says it is not investment advice. No sign-in, no user data stored.
const G = require('./_guard');

const SITE = 'https://whatifstack.com';
const RAW = 'https://raw.githubusercontent.com/AlekDu11/whatif-invest/main';
const VERSION = '1.1.0';
const PROTOCOLS = ['2025-11-25', '2025-06-18', '2025-03-26', '2024-11-05'];
const LANGS = ['uk', 'en', 'ru', 'es', 'zh', 'de', 'pl', 'pt', 'tr', 'ja', 'fr', 'it', 'nl', 'ko', 'hi', 'id', 'vi', 'th', 'ar', 'fil'];
const NOTE = 'Data: WhatIfStack (whatifstack.com). Past results do not guarantee future results. Not investment advice.';
const UA = { 'User-Agent': 'Mozilla/5.0 (WhatIfStack MCP)', Accept: 'application/json' };  // all fetches go to whatifstack.com or our own GitHub repo

// ---------- data (cached in the function instance) ----------
const C = new Map();
async function cached(key, ms, fn) {
  const h = C.get(key);
  if (h && Date.now() - h.t < ms) return h.v;
  try { const v = await fn(); if (v != null) C.set(key, { t: Date.now(), v }); return v; } catch (e) { return h ? h.v : null; }
}
async function getJson(u) { const r = await fetch(u, { headers: UA }); if (!r.ok) throw new Error(u + ' ' + r.status); return r.json(); }
async function getText(u) { const r = await fetch(u, { headers: UA }); if (!r.ok) return null; return r.text(); }

const index = () => cached('index', 30 * 60e3, async () => {
  const s = await getText(SITE + '/assets/index.js');
  const j = JSON.parse(s.slice(s.indexOf('{'), s.lastIndexOf('}') + 1));
  const by = {};
  for (const a of j.a) by[a.i] = a;
  return { list: j.a, by, fx: j.fx || {} };
});
const mkt = () => cached('mkt', 30 * 60e3, async () => (await getJson(SITE + '/assets/mkt.json')).a || {});
const hist = id => cached('p:' + id, 6 * 3600e3, () => getJson(`${SITE}/assets/p/${encodeURIComponent(id)}.json`));

const norm = s => String(s || '').toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/[^\p{L}\p{N}&]+/gu, ' ').trim();
function nameOf(a) { return a.ne || a.n || a.t || a.i; }
function score(a, q) {
  const id = a.i, t = norm(a.t), n = norm(a.n), ne = norm(a.ne), al = norm(a.al);
  if (q === id || q === t) return 100 - Math.min(a.o || 0, 99) / 100;
  if (q === n || q === ne) return 90;
  if (al && (' ' + al + ' ').includes(' ' + q + ' ')) return 80;
  if (n.startsWith(q) || ne.startsWith(q) || t.startsWith(q)) return 60 - Math.min(a.o || 0, 5000) / 1e4;
  if (n.includes(q) || ne.includes(q) || al.includes(q)) return 40 - Math.min(a.o || 0, 5000) / 1e4;
  return 0;
}
async function find(q, n = 5) {
  const ix = await index(); if (!ix) return [];
  const k = norm(q); if (!k) return [];
  if (ix.by[k]) return [ix.by[k]];
  return ix.list.map(a => [score(a, k), a]).filter(x => x[0] > 0).sort((x, y) => y[0] - x[0]).slice(0, n).map(x => x[1]);
}
async function resolve(q) { const r = await find(q, 1); return r[0] || null; }

// live price, first-party only (owner 2026-12-23, Claude directory rule «calls our own APIs»): the connector reads WhatIfStack's
// own endpoints, never an exchange or Yahoo directly. Stocks / ETFs / metals: /api/quote?s= (our quote API, CDN 30 s);
// coins: /api/quote?gl=1 (our top-1000 market table, CDN 5 min); fallback = the price of our last build (index.js).
async function quoteStock(sym) {
  const d = await getJson(`${SITE}/api/quote/?s=${encodeURIComponent(sym)}`);
  const q = d && d[sym];
  return q && q.p != null ? { p: q.p, ch: q.c, cur: 'USD', live: true } : null;
}
const coinTable = () => cached('gl', 5 * 60e3, async () => {
  const d = await getJson(`${SITE}/api/quote/?gl=1`);
  const by = {};
  for (const r of (d && d.c) || []) { const t = r[0]; if (!by[t] || (r[5] || 0) > (by[t][5] || 0)) by[t] = r; }
  return by;
});
async function quoteCoin(t) {
  const by = await coinTable(); const r = by && by[t];
  return r ? { p: r[2], ch: r[3], cur: 'USD', live: true } : null;
}
async function live(a) {
  return cached('px:' + a.i, 60e3, async () => {
    let q = null;
    try { if (a.c === 'crypto' && a.t) q = await quoteCoin(String(a.t).toUpperCase()); } catch (e) { /* fallback */ }
    try { if (!q && a.y) q = await quoteStock(a.y); } catch (e) { /* fallback */ }
    return q || { p: a.pr, ch: a.ch, cur: 'USD', live: false };
  });
}
// market mood: our own Fear & Greed history (data/fng.json, refreshed daily by fng.yml)
const FNG_L = v => v < 25 ? 'Extreme Fear' : v < 45 ? 'Fear' : v <= 55 ? 'Neutral' : v <= 75 ? 'Greed' : 'Extreme Greed';
const fngNow = () => cached('fng', 30 * 60e3, async () => {
  const d = await getJson(RAW + '/data/fng.json');
  const v = d && d.v && d.v[d.v.length - 1];
  return v == null ? null : { value: v, value_classification: FNG_L(v), updated: d.updated };
});

// ---------- helpers ----------
const link = (lang, path) => `${SITE}${lang === 'uk' ? '' : '/' + lang}/${path ? path + '/' : ''}`;
const pickLang = l => (LANGS.includes(String(l || '').toLowerCase()) ? String(l).toLowerCase() : 'en');
const money = v => v == null || !isFinite(v) ? '—' : (Math.abs(v) >= 1000 || Number.isInteger(v) ? Math.round(v).toLocaleString('en-US') : Math.abs(v) >= 1 ? v.toFixed(2) : v.toPrecision(4));
const rate = r => r == null ? '—' : +(r < 1 ? r * 100 : r).toFixed(2);
const pct = v => v == null || !isFinite(v) ? '—' : (v >= 0 ? '+' : '') + (v * 100).toFixed(1) + '%';
const big = v => !v ? '—' : v >= 1e12 ? (v / 1e12).toFixed(2) + ' T' : v >= 1e9 ? (v / 1e9).toFixed(2) + ' B' : v >= 1e6 ? (v / 1e6).toFixed(1) + ' M' : money(v);
function monthIndex(h, ym) {
  const [y0, m0] = h.start.split('-').map(Number), [y, m] = String(ym).split('-').map(Number);
  return (y - y0) * 12 + ((m || 1) - m0);
}
function ymAdd(start, k) { const [y, m] = start.split('-').map(Number); const t = y * 12 + (m - 1) + k; return `${Math.floor(t / 12)}-${String(t % 12 + 1).padStart(2, '0')}`; }
function maxDD(arr) { let peak = -Infinity, dd = 0; for (const v of arr) { if (v > peak) peak = v; if (peak > 0) dd = Math.min(dd, v / peak - 1); } return dd; }
function err(text) { return { content: [{ type: 'text', text }], isError: true }; }
function ok(text, data) { return { content: [{ type: 'text', text: text + '\n\n' + NOTE }], structuredContent: data }; }
const notFound = q => err(`No asset found for "${q}" on WhatIfStack. Try a ticker (BTC, NVDA, SPY) or use the find_asset tool.`);

// ---------- tools ----------
const TOOLS = [
  {
    name: 'find_asset',
    title: 'Find an asset',
    description: 'Search the WhatIfStack catalogue (≈1,000 cryptocurrencies, ≈2,400 stocks from 49 markets, ETFs, gold, silver, commodities) by name or ticker. Returns matching assets with their WhatIfStack id, type, history start and page link.',
    inputSchema: { type: 'object', properties: { query: { type: 'string', description: 'Name or ticker, e.g. "bitcoin", "NVDA", "gold", "Сбербанк"' }, limit: { type: 'integer', minimum: 1, maximum: 10, default: 5 } }, required: ['query'] },
    async run({ query, limit }) {
      const r = await find(query, Math.min(+limit || 5, 10));
      if (!r.length) return notFound(query);
      const rows = r.map(a => ({ id: a.i, name: nameOf(a), ticker: a.t, type: a.c, history_since: a.s, url: link('en', a.i) }));
      return ok(rows.map(x => `• ${x.name} (${x.ticker}): id ${x.id}, ${x.type}, monthly history since ${x.history_since}, ${x.url}`).join('\n'), { results: rows });
    },
  },
  {
    name: 'get_price',
    title: 'Price and key numbers',
    description: 'Current price of a cryptocurrency, stock, ETF or metal with the 24-hour change, market cap, rank, record high and distance from it, plus 1-year change, and a link to the full live chart on WhatIfStack.',
    inputSchema: { type: 'object', properties: { asset: { type: 'string', description: 'Asset id, name or ticker' }, lang: { type: 'string', description: 'Language of the page link (uk, en, ru, es, zh, de, pl, pt, tr, ja…). Default en.' } }, required: ['asset'] },
    async run({ asset, lang }) {
      const a = await resolve(asset); if (!a) return notFound(asset);
      const L = pickLang(lang), q = await live(a), m = ((await mkt()) || {})[a.i] || [];
      const mcap = m[0], rank = m[4], ath = m[9];
      let y1 = null; try { const h = await hist(a.i); if (h && h.p.length > 12) y1 = q.p / h.p[h.p.length - 13] - 1; } catch (e) { /* no history */ }
      const data = { id: a.i, name: nameOf(a), ticker: a.t, type: a.c, price_usd: q.p, change_24h: q.ch, live: q.live, market_cap_usd: mcap || null, rank: rank || null, record_high_usd: ath || null, from_record: ath ? q.p / ath - 1 : null, change_1y: y1, url: link(L, a.i) };
      const t = [`${data.name} (${a.t}): $${money(q.p)} (${pct(q.ch)} in 24 h${q.live ? '' : ', last close'})`,
        mcap ? `Market cap: $${big(mcap)}${rank ? ` (#${rank})` : ''}` : null,
        ath ? `Record high: $${money(ath)}, now ${pct(q.p / ath - 1)} from it` : null,
        y1 != null ? `1-year change: ${pct(y1)}` : null,
        `Live chart, calculator and analysis: ${data.url}`].filter(Boolean).join('\n');
      return ok(t, data);
    },
  },
  {
    name: 'what_if',
    title: '«What if I had invested…» calculator',
    description: 'What an investment in an asset would be worth today: either a one-time amount at a start month, or the same amount every month (dollar-cost averaging) from the start month until now. Uses WhatIfStack monthly closing prices and today’s price. Amounts are in US dollars.',
    inputSchema: { type: 'object', properties: {
      asset: { type: 'string', description: 'Asset id, name or ticker' },
      amount_usd: { type: 'number', minimum: 1, description: 'Amount in USD (one-time, or per month when monthly=true)' },
      start: { type: 'string', description: 'Start month YYYY-MM, e.g. 2020-01' },
      monthly: { type: 'boolean', default: false, description: 'true = invest amount_usd every month; false = one-time' },
      lang: { type: 'string', description: 'Language of the page link. Default en.' } }, required: ['asset', 'amount_usd', 'start'] },
    async run({ asset, amount_usd, start, monthly, lang }) {
      const a = await resolve(asset); if (!a) return notFound(asset);
      const h = await hist(a.i); if (!h || !h.p || !h.p.length) return err(`No price history for ${nameOf(a)}.`);
      if (!/^\d{4}-\d{1,2}$/.test(String(start))) return err('start must be YYYY-MM');
      let i = monthIndex(h, start), note = '';
      if (i < 0) { i = 0; note = ` (history starts ${h.start}, so the calculation starts there)`; }
      if (i >= h.p.length) return err(`Start month ${start} is after our last monthly close (${h.end}).`);
      const q = await live(a), now = q.p, amt = +amount_usd;
      const path = h.p.slice(i);
      let units = 0, invested = 0, n = 0;
      if (monthly) { for (const px of path) if (px > 0) { units += amt / px; invested += amt; n++; } }
      else { units = amt / path[0]; invested = amt; n = 1; }
      const value = units * now;
      const data = { id: a.i, name: nameOf(a), start: ymAdd(h.start, i), monthly: !!monthly, months: n, invested_usd: invested, value_usd: value, gain_usd: value - invested, return: value / invested - 1, max_drawdown_on_the_way: maxDD(path.concat([now])), price_then: path[0], price_now: now, url: link(pickLang(lang), a.i) + '#calc' };
      const t = `${monthly ? `$${money(amt)} every month` : `$${money(amt)} once`} in ${data.name} from ${data.start}${note}:\n` +
        `Invested $${money(invested)}${monthly ? ` over ${n} months` : ''} → worth $${money(value)} today (${pct(data.return)}).\n` +
        `Price then $${money(path[0])}, now $${money(now)}. Deepest fall on the way: ${pct(data.max_drawdown_on_the_way)}.\n` +
        `Try other amounts and dates: ${data.url}`;
      return ok(t, data);
    },
  },
  {
    name: 'compare_assets',
    title: 'Compare two assets',
    description: 'Compare how two assets performed over the same number of years (total change, yearly average, deepest fall) using WhatIfStack monthly closes and today’s prices.',
    inputSchema: { type: 'object', properties: { a: { type: 'string' }, b: { type: 'string' }, years: { type: 'integer', minimum: 1, maximum: 25, default: 5 }, lang: { type: 'string' } }, required: ['a', 'b'] },
    async run({ a, b, years, lang }) {
      const Y = Math.min(Math.max(+years || 5, 1), 25), rows = [];
      for (const q of [a, b]) {
        const x = await resolve(q); if (!x) return notFound(q);
        const h = await hist(x.i); if (!h || !h.p || h.p.length < 13) return err(`Not enough history for ${nameOf(x)}.`);
        const k = Math.max(0, h.p.length - 1 - Y * 12), path = h.p.slice(k), now = (await live(x)).p, yrs = (h.p.length - 1 - k) / 12;
        const tot = now / path[0] - 1;
        rows.push({ id: x.i, name: nameOf(x), from: ymAdd(h.start, k), years: +yrs.toFixed(1), total: tot, per_year: Math.pow(1 + tot, 1 / Math.max(yrs, 0.1)) - 1, max_drawdown: maxDD(path.concat([now])) });
      }
      const L = pickLang(lang);
      const t = rows.map(r => `${r.name}: ${pct(r.total)} since ${r.from} (${r.years} y), ≈${pct(r.per_year)} a year, deepest fall ${pct(r.max_drawdown)}`).join('\n') +
        `\nSide by side with live charts: ${link(L, rows[0].id)} and ${link(L, rows[1].id)}`;
      return ok(t, { years: Y, assets: rows });
    },
  },
  {
    name: 'get_analysis',
    title: 'WhatIfStack analysis of an asset',
    description: 'Our written plain-language analysis of a stock or cryptocurrency (how it works or makes money, key numbers, history, risks, what it means if you buy regularly). Available for the biggest ≈650 assets.',
    inputSchema: { type: 'object', properties: { asset: { type: 'string' }, lang: { type: 'string', description: 'uk, en, ru, es, zh and 15 more; falls back to English, then Ukrainian' } }, required: ['asset'] },
    async run({ asset, lang }) {
      const a = await resolve(asset); if (!a) return notFound(asset);
      const L = pickLang(lang);
      for (const l of [...new Set([L, 'en', 'uk'])]) {
        const md = await cached(`an:${l}:${a.i}`, 6 * 3600e3, () => getText(`${RAW}/content/profiles/${l}/${a.i}.md`));
        if (!md || !/^kind:\s*analysis/m.test(md)) continue;
        const fm = md.match(/^---\n([\s\S]*?)\n---\n?/);
        const title = fm && (fm[1].match(/^title:\s*"?(.+?)"?\s*$/m) || [])[1];
        let body = (fm ? md.slice(fm[0].length) : md).replace(/\{\{[^}]*\}\}/g, '…').replace(/!\[[^\]]*\]\([^)]*\)/g, '');
        body = body.split(/\n##\s+(Джерела|Sources|Источники|Fuentes|来源|资料来源)/)[0].trim();
        if (body.length > 6000) body = body.slice(0, 6000).replace(/\s+\S*$/, '') + ' …';
        const url = link(l, a.i);
        return ok(`${title || nameOf(a)}: WhatIfStack analysis (${l})\n\n${body}\n\nFull analysis with live numbers: ${url}`, { id: a.i, lang: l, title: title || null, url });
      }
      return err(`We have no written analysis for ${nameOf(a)} yet. Price and chart: ${link(L, a.i)}`);
    },
  },
  {
    name: 'market_overview',
    title: 'What the market is doing',
    description: 'A quick look at the market now: crypto Fear & Greed index, Bitcoin, Ethereum, the S&P 500 and Nasdaq-100 ETFs and gold with their 24-hour change.',
    inputSchema: { type: 'object', properties: { lang: { type: 'string' } } },
    async run({ lang }) {
      const L = pickLang(lang);
      const fng = await fngNow();
      const ix = await index(), rows = [];
      for (const id of ['btc', 'eth', 'spy', 'qqq', 'gold']) {
        const a = ix && ix.by[id]; if (!a) continue;
        const q = await live(a); rows.push({ id, name: nameOf(a), price_usd: q.p, change_24h: q.ch });
      }
      const t = (fng ? `Crypto Fear & Greed: ${fng.value}/100 (${fng.value_classification})\n` : '') +
        rows.map(r => `${r.name}: $${money(r.price_usd)} (${pct(r.change_24h)})`).join('\n') +
        `\nMore: ${link(L, 'fear-and-greed')} · ${link(L, 'crypto')} · ${link(L, 'stocks')}`;
      return ok(t, { fear_greed: fng ? { value: +fng.value, label: fng.value_classification } : null, assets: rows });
    },
  },
  {
    name: 'ukraine_savings',
    title: 'Ukraine: OVDP, deposits and investment taxes',
    description: 'For people in Ukraine: current yields of hryvnia and dollar government bonds (OVDP), the best bank deposit rates, the NBU rate and inflation, and how crypto and stock profits are taxed, from WhatIfStack Ukrainian pages.',
    inputSchema: { type: 'object', properties: { topic: { type: 'string', enum: ['overview', 'deposits', 'ovdp', 'taxes'], default: 'overview' }, lang: { type: 'string', description: 'uk (default), ru or en' } } },
    async run({ topic, lang }) {
      const L = ['uk', 'ru', 'en'].includes(lang) ? lang : 'uk', T = topic || 'overview';
      const d = await cached('dep', 3600e3, () => getJson(`${RAW}/data/deposits/ua.json`));
      const tx = T === 'taxes' || T === 'overview' ? await cached('tax', 3600e3, () => getJson(`${RAW}/data/taxes.json`)) : null;
      const out = [], data = {};
      if (d && T !== 'taxes') {
        data.asof = d.asof; data.nbu_rate = d.nbu; data.inflation = d.infl; data.uird12 = d.uird12; data.ovdp = d.ovdp; data.deposit_tax = d.tax;
        out.push(`As of ${d.asof}: NBU rate ${d.nbu}%, inflation ${d.infl}%, 12-month deposit index (UIRD) ${d.uird12}%.`);
        if (d.ovdp) out.push(`OVDP yields: UAH ≈${d.ovdp.uah}%, USD ≈${d.ovdp.usd}% a year; OVDP income of individuals is not taxed.`);
        if (T !== 'ovdp' && Array.isArray(d.banks)) {
          const best = d.banks.filter(b => !b.cond && b.uah && b.uah[2] != null).sort((x, y) => y.uah[2] - x.uah[2]).slice(0, 5);
          data.best_deposits_12m_uah = best.map(b => ({ bank: b.n, rate: b.uah[2] }));
          if (best.length) out.push('Best 12-month UAH deposits (no special conditions): ' + best.map(b => `${b.n} ${b.uah[2]}%`).join(', ') + `. Deposit interest is taxed ${d.tax}%.`);
        }
        out.push(`Details: ${link(L, 'deposits-ukraine')} · ${link(L, 'ovdp/brokers')}`);
      }
      const ua = tx && tx.countries && tx.countries.ua;
      if (ua) {
        const pick = o => o && (o[L] || o.en || o.uk);
        data.taxes = { crypto_rate_pct: ua.crypto ? rate(ua.crypto.rate) : null, stock_rate_pct: ua.stock ? rate(ua.stock.rate) : null, status: pick(ua.status) || null };
        out.push(`Taxes: crypto ${ua.crypto ? rate(ua.crypto.rate) : '—'}%, stocks ${ua.stock ? rate(ua.stock.rate) : '—'}% of profit.` + (pick(ua.status) ? ' ' + pick(ua.status) : ''));
        const pts = pick(ua.crypto && ua.crypto.points); if (Array.isArray(pts)) out.push(pts.map(p => '• ' + p).join('\n'));
        out.push(`Tax calculator: ${link(L, 'taxes/ua')}`);
      }
      if (!out.length) return err('Ukrainian data is temporarily unavailable.');
      return ok(out.join('\n'), data);
    },
  },
];
const BY = Object.fromEntries(TOOLS.map(t => [t.name, t]));
const listed = () => TOOLS.map(({ name, title, description, inputSchema }) => ({ name, title, description, inputSchema, annotations: { title, readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false } }));

const INSTRUCTIONS = 'WhatIfStack explains markets in plain language with real numbers: crypto, stocks, ETFs and gold. Use find_asset when unsure of an id, get_price for the price now, what_if for «what would my money be worth», compare_assets for A vs B, get_analysis for our written analysis, market_overview for the market mood, ukraine_savings for OVDP, deposits and taxes in Ukraine. Always show the WhatIfStack link from the result and say that it is not investment advice.';

async function handle(msg) {
  const { id, method, params } = msg || {};
  const isNote = id === undefined || id === null;
  const reply = result => ({ jsonrpc: '2.0', id, result });
  const fail = (code, message) => ({ jsonrpc: '2.0', id: isNote ? null : id, error: { code, message } });
  if (!msg || msg.jsonrpc !== '2.0' || typeof method !== 'string') return fail(-32600, 'Invalid Request');
  if (isNote) return null;   // notifications/initialized etc.
  switch (method) {
    case 'initialize': {
      const want = params && params.protocolVersion;
      return reply({ protocolVersion: PROTOCOLS.includes(want) ? want : PROTOCOLS[0], capabilities: { tools: { listChanged: false } },
        serverInfo: { name: 'whatifstack', title: 'WhatIfStack', version: VERSION, websiteUrl: SITE }, instructions: INSTRUCTIONS });
    }
    case 'ping': return reply({});
    case 'tools/list': return reply({ tools: listed() });
    case 'tools/call': {
      const t = BY[params && params.name];
      if (!t) return fail(-32602, 'Unknown tool: ' + (params && params.name));
      try { return reply(await t.run(params.arguments || {})); } catch (e) { return reply(err('WhatIfStack could not answer right now: ' + (e && e.message || e))); }
    }
    case 'resources/list': return reply({ resources: [] });
    case 'prompts/list': return reply({ prompts: [] });
    default: return fail(-32601, 'Method not found: ' + method);
  }
}

module.exports = async (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'POST, GET, OPTIONS, DELETE');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type, Accept, Authorization, Mcp-Session-Id, Mcp-Protocol-Version, Last-Event-ID');
  res.setHeader('Access-Control-Expose-Headers', 'Mcp-Session-Id, Mcp-Protocol-Version');
  res.setHeader('Cache-Control', 'no-store');
  if (req.method === 'OPTIONS') { res.statusCode = 204; return res.end(); }
  if (req.method === 'GET') {   // no server-initiated stream; a browser visit gets a short human page
    const accept = String(req.headers.accept || '');
    if (accept.includes('text/event-stream')) { res.statusCode = 405; res.setHeader('Allow', 'POST'); return res.end(); }
    res.setHeader('Content-Type', 'text/html; charset=utf-8');
    return res.end(`<!doctype html><meta charset="utf-8"><title>WhatIfStack MCP</title><body style="font:16px system-ui;max-width:640px;margin:40px auto;padding:0 16px">
<h1>WhatIfStack connector</h1><p>This is the WhatIfStack MCP server for AI assistants (Claude, ChatGPT and others). Add <code>${SITE}/mcp/</code> as a custom connector.</p>
<p>Tools: ${TOOLS.map(t => t.title).join(' · ')}.</p><p><a href="${SITE}/ai/connect/">How to connect</a> · <a href="${SITE}/privacy/">Privacy</a></p></body>`);
  }
  if (req.method === 'DELETE') { res.statusCode = 204; return res.end(); }
  if (req.method !== 'POST') { res.statusCode = 405; return res.end(); }
  if (G.over(req, 1200, 'mcp')) { res.statusCode = 429; return res.end(); }
  let body = req.body;
  if (typeof body === 'string') { try { body = JSON.parse(body); } catch (e) { body = null; } }
  if (body == null || (typeof body !== 'object')) {
    res.statusCode = 400; res.setHeader('Content-Type', 'application/json');
    return res.end(JSON.stringify({ jsonrpc: '2.0', id: null, error: { code: -32700, message: 'Parse error' } }));
  }
  const batch = Array.isArray(body), msgs = batch ? body : [body];
  const out = (await Promise.all(msgs.map(handle))).filter(Boolean);
  if (!out.length) { res.statusCode = 202; return res.end(); }
  const ver = (msgs.find(m => m && m.method === 'initialize') || {}).params;
  res.setHeader('Content-Type', 'application/json');
  if (ver && ver.protocolVersion) res.setHeader('Mcp-Protocol-Version', PROTOCOLS.includes(ver.protocolVersion) ? ver.protocolVersion : PROTOCOLS[0]);
  res.statusCode = 200;
  return res.end(JSON.stringify(batch ? out : out[0]));
};
module.exports.TOOLS = TOOLS;
module.exports.handle = handle;
