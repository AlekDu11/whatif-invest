// Accounts: sign in by e-mail link or Telegram, then sync the visitor's portfolios/watchlists/bonds between devices.
// Called through /api/forms?k=login|verify|tg|me|data|logout (one function: Hobby allows 12).
// Storage: Upstash Redis (same env as the forms). No passwords are stored anywhere.
//   (2026-12-23) sessions + e-mail links are HMAC-signed tokens (no database); au:tok/au:ses only for old links/sessions
//   au:ses:<sid>    → uid, 180 days (session; the browser keeps sid in localStorage wi_sid)
//   au:user:<uid>   → {name, em|tg, at}
//   au:data:<uid>   → {v: timestamp, d: {wi_pfs, wi_wls, wi_bonds, wi_pfccy}} (max 300 KB)
// Env: KV_REST_API_URL/TOKEN (Upstash), BREVO_KEY + AUTH_FROM (e-mail links), TG_BOT_TOKEN (Telegram login check), GOOGLE_CLIENT_ID (Google sign-in).
const crypto = require('crypto');
const SES_TTL = 180 * 86400;
const LANGS = new Set('uk en ru es pt de fr it pl tr nl id vi th hi ja ko zh ar fil'.split(' '));
const MAIL = {
  // [subject, text, button, ignore line, preheader, hint title, hint text, footer]
  uk: ['Вхід на WhatIfStack', 'Натисни кнопку, щоб увійти у свій кабінет. Посилання діє 20 хвилин і спрацює один раз.', 'Увійти на WhatIfStack', 'Якщо ти не просив вхід, просто проігноруй цей лист. Без кнопки ніхто не зможе увійти.', 'Твоє посилання для входу, діє 20 хвилин', 'Що буде після входу', 'Портфелі, списки стеження, ОВДП і депозити збережуться й будуть однакові на телефоні та комп\'ютері.', 'Ринки простою мовою: крипта, акції, золото, ОВДП'],
  ru: ['Вход на WhatIfStack', 'Нажми кнопку, чтобы войти в свой кабинет. Ссылка действует 20 минут и сработает один раз.', 'Войти на WhatIfStack', 'Если ты не запрашивал вход, просто проигнорируй это письмо. Без кнопки никто не сможет войти.', 'Твоя ссылка для входа, действует 20 минут', 'Что будет после входа', 'Портфели, списки наблюдения, ОВГЗ и депозиты сохранятся и будут одинаковыми на телефоне и компьютере.', 'Рынки простым языком: крипта, акции, золото'],
  en: ['Sign in to WhatIfStack', 'Tap the button to open your dashboard. The link works once and expires in 20 minutes.', 'Sign in to WhatIfStack', 'If you did not ask to sign in, just ignore this e-mail. Nobody can sign in without the button.', 'Your sign-in link, valid for 20 minutes', 'After you sign in', 'Your portfolios and watchlists are saved and stay the same on your phone and computer.', 'Markets in plain language: crypto, stocks, gold'],
};

// Branded sign-in e-mail: table layout + inline styles (works in Gmail, Outlook, Apple Mail), PNG logo, light card on a soft background.
function mailHtml(m, link) {
  const F = "font-family:-apple-system,'Segoe UI',Roboto,Arial,sans-serif";
  return `<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><title>${m[0]}</title></head>`
  + `<body style="margin:0;padding:0;background:#eef3f1">`
  + `<div style="display:none;max-height:0;overflow:hidden;opacity:0">${m[4]}</div>`
  + `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#eef3f1"><tr><td align="center" style="padding:32px 14px">`
  + `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:480px;background:#ffffff;border-radius:18px;overflow:hidden;box-shadow:0 6px 24px rgba(16,40,32,.08)">`
  // header
  + `<tr><td style="background:#0d1714;padding:22px 28px"><table role="presentation" cellpadding="0" cellspacing="0"><tr>`
  + `<td style="vertical-align:middle"><img src="https://whatifstack.com/assets/icon-192.png" width="40" height="40" alt="WhatIfStack" style="display:block;border:0;border-radius:10px"></td>`
  + `<td style="vertical-align:middle;padding-left:12px;${F};font-size:19px;font-weight:800;color:#ffffff">WhatIfStack</td></tr></table></td></tr>`
  // body
  + `<tr><td style="padding:30px 28px 8px;${F}">`
  + `<div style="font-size:24px;line-height:1.25;font-weight:800;color:#0d1714;margin:0 0 12px">${m[0]}</div>`
  + `<div style="font-size:16px;line-height:1.55;color:#3b4a45;margin:0 0 24px">${m[1]}</div>`
  + `<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="border-radius:12px;background:#10b981">`
  + `<a href="${link}" style="display:block;padding:16px 22px;${F};font-size:17px;font-weight:800;color:#ffffff;text-decoration:none;border-radius:12px">${m[2]} →</a></td></tr></table>`
  + `<div style="font-size:13px;line-height:1.5;color:#7a8884;margin:18px 0 0">${m[3]}</div>`
  + `</td></tr>`
  // hint
  + `<tr><td style="padding:20px 28px 28px;${F}"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f2f8f5;border-radius:12px"><tr><td style="padding:16px 18px">`
  + `<div style="font-size:14px;font-weight:800;color:#0d1714;margin:0 0 4px">💼 ${m[5]}</div>`
  + `<div style="font-size:14px;line-height:1.5;color:#3b4a45">${m[6]}</div></td></tr></table></td></tr>`
  + `</table>`
  // footer
  + `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:480px"><tr><td align="center" style="padding:18px 10px;${F};font-size:12px;line-height:1.6;color:#8a9893">`
  + `${m[7]}<br><a href="https://whatifstack.com/" style="color:#10b981;text-decoration:none;font-weight:700">whatifstack.com</a> · <a href="https://t.me/WhatIfStack" style="color:#10b981;text-decoration:none;font-weight:700">Telegram</a> · support@whatifstack.com`
  + `</td></tr></table></td></tr></table></body></html>`;
}

async function redis(cmds) {
  const u = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL, k = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
  if (!u || !k) throw new Error('no-db');
  const r = await fetch(u.replace(/\/$/, '') + '/pipeline', { method: 'POST', headers: { Authorization: 'Bearer ' + k, 'Content-Type': 'application/json' }, body: JSON.stringify(cmds) });
  const j = await r.json();
  if (!Array.isArray(j)) { console.error('upstash', r.status, JSON.stringify(j).slice(0, 200)); throw new Error('no-db'); }
  j.forEach(x => { if (x && x.error) console.error('upstash cmd error', x.error); });
  return j.map(x => x.result);
}
const rnd = n => crypto.randomBytes(n).toString('base64url');
const sha = s => crypto.createHash('sha256').update(s).digest('hex').slice(0, 32);

// 2026-12-23 (owner: «вхід без бази»): sessions and e-mail links are SIGNED TOKENS, checked with HMAC, no database read or write.
// Sign-in keeps working when the Upstash free limit is reached; the database is only needed for syncing portfolios (k=data).
const SECRET = process.env.AUTH_SECRET || process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN || process.env.BREVO_KEY || '';
const b64 = o => Buffer.from(JSON.stringify(o)).toString('base64url');
const mac = s => crypto.createHmac('sha256', SECRET).update(s).digest('base64url').slice(0, 32);
const signTok = o => { const p = b64(o); return p + '.' + mac(p); };
function readTok(t, kind) {
  t = String(t || ''); if (!SECRET || t.length > 600 || !/^[A-Za-z0-9_-]+\.[A-Za-z0-9_-]{32}$/.test(t)) return null;
  const [p, m] = t.split('.'); const want = mac(p);
  if (m.length !== want.length || !crypto.timingSafeEqual(Buffer.from(m), Buffer.from(want))) return null;
  let o = null; try { o = JSON.parse(Buffer.from(p, 'base64url').toString()) } catch (e) { return null }
  return o && o.k === kind && o.x > Date.now() / 1000 ? o : null;
}
async function session(uid, prof) {
  if (!SECRET) throw new Error('no-db');
  const sid = signTok({ k: 's', u: uid, n: String(prof.name || '').slice(0, 40), x: Math.floor(Date.now() / 1000) + SES_TTL, r: rnd(6) });
  redis([['HSETNX', 'au:users', uid, JSON.stringify({ ...prof, at: new Date().toISOString() })], ['INCR', 'au:logins']]).catch(() => {});   // stats only, best effort
  return { sid, uid, name: prof.name || '' };
}
async function whoami(req) {
  const sid = String((req.headers || {})['x-sid'] || '');
  const o = readTok(sid, 's'); if (o) return { sid, uid: o.u, name: o.n };
  if (!/^[A-Za-z0-9_-]{30,60}$/.test(sid)) return null;   // sessions made before 2026-12-23 still live in the database
  try { const [uid] = await redis([['GET', 'au:ses:' + sid]]); return uid ? { sid, uid } : null } catch (e) { return null }
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  const send = (code, obj) => { res.statusCode = code; res.setHeader('Content-Type', 'application/json; charset=utf-8'); res.end(JSON.stringify(obj || {})); };
  const q = req.query || {}, k = q.k, h = req.headers || {};
  let b = req.body || {};
  if (typeof b === 'string') { try { b = JSON.parse(b); } catch (e) { b = {}; } }
  const ip = String(h['x-forwarded-for'] || '').split(',')[0].trim() || '?', hour = new Date().toISOString().slice(0, 13);
  try {
    if (k === 'login') {                       // 1. e-mail → one-time link
      const em = String(b.em || '').trim().toLowerCase().slice(0, 120), l = LANGS.has(b.l) ? b.l : 'en';
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em) || b.hp) return send(400, { e: 'email' });
      if (!process.env.BREVO_KEY) return send(503, { e: 'mail-off' });
      try { const [ni, ne] = await redis([['INCR', `au:rl:${hour}:${ip}`], ['INCR', `au:rl:${hour}:${sha(em)}`], ['EXPIRE', `au:rl:${hour}:${ip}`, 3700], ['EXPIRE', `au:rl:${hour}:${sha(em)}`, 3700]]);
        if (ni > 8 || ne > 3) return send(429, { e: 'limit' }) } catch (e) {}   // rate limit is best effort (Brevo itself caps 300 e-mails/day)
      if (!SECRET) return send(503, { e: 'server' });
      const tok = signTok({ k: 'm', e: em, x: Math.floor(Date.now() / 1000) + 1200 });
      const pre = l === 'uk' ? '' : '/' + l;
      const link = `https://whatifstack.com${pre}/me/?login=${tok}`;
      const m = MAIL[l] || MAIL.en;
      const html = mailHtml(m, link);
      const r = await fetch('https://api.brevo.com/v3/smtp/email', { method: 'POST', headers: { 'api-key': process.env.BREVO_KEY, 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ sender: { email: process.env.AUTH_FROM || 'login@whatifstack.com', name: 'WhatIfStack' }, to: [{ email: em }], subject: m[0], htmlContent: html }) });
      return r.ok ? send(200, { ok: 1 }) : send(502, { e: 'mail' });
    }
    if (k === 'verify') {                      // 2. link opened → session
      const tok = String(b.t || ''), o = readTok(tok, 'm');
      let em = o && o.e;
      if (!em && /^[A-Za-z0-9_-]{20,40}$/.test(tok)) { try { [em] = await redis([['GETDEL', 'au:tok:' + tok]]) } catch (e) {} }   // links sent before 2026-12-23
      if (!em) return send(410, { e: 'expired' });
      return send(200, await session('e:' + sha(em), { em, name: em.split('@')[0] }));
    }
    if (k === 'tg') {                          // Telegram Login Widget data, checked with the bot token
      const bot = process.env.TG_BOT_TOKEN;
      if (!bot) return send(503, { e: 'tg-off' });
      const d = {}; ['id', 'first_name', 'last_name', 'username', 'photo_url', 'auth_date'].forEach(x => { if (b[x] != null && b[x] !== '') d[x] = String(b[x]); });
      const check = Object.keys(d).sort().map(x => `${x}=${d[x]}`).join('\n');
      const hash = crypto.createHmac('sha256', crypto.createHash('sha256').update(bot).digest()).update(check).digest('hex');
      if (hash !== String(b.hash || '') || Date.now() / 1000 - +d.auth_date > 86400) return send(401, { e: 'tg' });
      return send(200, await session('t:' + d.id, { tg: d.username || d.id, name: d.first_name || d.username || 'Telegram' }));
    }
    if (k === 'tgapp') {                       // inside the Telegram Mini App (bot menu «Portfolio»): signed initData → session, no button needed
      const bot = process.env.TG_BOT_TOKEN;
      if (!bot) return send(503, { e: 'tg-off' });
      const p = new URLSearchParams(String(b.d || '')), hash = p.get('hash') || '';
      p.delete('hash');
      const check = [...p.entries()].map(([x, v]) => `${x}=${v}`).sort().join('\n');
      const secret = crypto.createHmac('sha256', 'WebAppData').update(bot).digest();
      const calc = crypto.createHmac('sha256', secret).update(check).digest('hex');
      if (calc !== hash || Date.now() / 1000 - +(p.get('auth_date') || 0) > 86400) return send(401, { e: 'tg' });
      let usr = {}; try { usr = JSON.parse(p.get('user') || '{}'); } catch (e) {}
      if (!usr.id) return send(400, { e: 'user' });
      return send(200, await session('t:' + usr.id, { tg: usr.username || String(usr.id), name: usr.first_name || usr.username || 'Telegram' }));
    }
    if (k === 'google') {                      // «Sign in with Google» (Google Identity Services): ID token checked by Google, same account as the e-mail link
      const cid = process.env.GOOGLE_CLIENT_ID || '930815987991-42dlv5pn1onokham9bcq0dqbo4pstpc3.apps.googleusercontent.com';   // public OAuth client id (project whatifstack)
      if (!cid) return send(503, { e: 'google-off' });
      const r = await fetch('https://oauth2.googleapis.com/tokeninfo?id_token=' + encodeURIComponent(String(b.c || '')));
      const g = r.ok ? await r.json() : {};
      if (g.aud !== cid || !['accounts.google.com', 'https://accounts.google.com'].includes(g.iss) || String(g.email_verified) !== 'true' || !g.email) return send(401, { e: 'google' });
      const em = String(g.email).toLowerCase();
      return send(200, await session('e:' + sha(em), { em, name: g.given_name || g.name || em.split('@')[0] }));
    }
    const me = await whoami(req);
    if (!me) return send(401, { e: 'session' });
    if (k === 'me') { let u = null; try { [u] = await redis([['HGET', 'au:users', me.uid]]) } catch (e) {} return send(200, { uid: me.uid, name: me.name, ...(u ? JSON.parse(u) : {}) }); }
    if (k === 'logout') { if (!me.sid.includes('.')) await redis([['DEL', 'au:ses:' + me.sid]]).catch(() => {}); return send(200, { ok: 1 }); }   // signed sessions end in the browser
    if (k === 'data') {
      if (req.method === 'POST') {
        const body = JSON.stringify({ v: Date.now(), d: b.d || {} });
        if (body.length > 300000) return send(413, { e: 'size' });
        const [ok] = await redis([['SET', 'au:data:' + me.uid, body]]); if (ok !== 'OK') return send(503, { e: 'server' });
        return send(200, { v: JSON.parse(body).v });
      }
      const [raw] = await redis([['GET', 'au:data:' + me.uid]]);
      return send(200, raw ? JSON.parse(raw) : { v: 0, d: null });
    }
    return send(400, { e: 'k' });
  } catch (e) {
    return send(e.message === 'no-db' ? 503 : 502, { e: 'server' });
  }
};
