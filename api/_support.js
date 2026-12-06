// Support form (owner 2026-12-06): «write to a manager» from the support chat → POST /api/forms?k=sup {em, t, l, p, w, h}
// 1) kept in Upstash list sup:v1 (newest first), 2) e-mailed to support@whatifstack.com via Brevo (env BREVO_KEY; reply-to = visitor),
// 3) pinged to the owner's Telegram (env TG_BOT_TOKEN + TG_ADMIN_CHAT) if set. 5 messages a day per IP.
module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  const send = (c, o) => { res.statusCode = c; res.setHeader('Content-Type', 'application/json'); res.end(JSON.stringify(o)) };
  if (req.method !== 'POST') return send(405, {});
  let b = req.body || {};
  if (typeof b === 'string') { try { b = JSON.parse(b) } catch (e) { b = {} } }
  const t = String(b.t || '').trim().slice(0, 3000), em = String(b.em || '').trim().slice(0, 120);
  const h = req.headers || {}, ua = String(h['user-agent'] || '');
  if (t.length < 5 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em) || /bot|crawl|spider|headless/i.test(ua)) return send(400, { e: 'bad' });
  if (b.w !== undefined && +b.w < 3000) return send(200, { ok: 1 });   // filled in < 3 s → a bot; pretend success
  const l = String(b.l || '').slice(0, 5), p = String(b.p || '').slice(0, 200), c = String(h['x-vercel-ip-country'] || '??');
  const hist = String(b.h || '').slice(0, 2500);   // last lines of the support chat, so the manager sees what the AI already said
  const ip = String(h['x-forwarded-for'] || '').split(',')[0].trim() || '?', day = new Date().toISOString().slice(0, 10);
  const u = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL, k = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
  const kv = cmds => (u && k) ? fetch(u.replace(/\/$/, '') + '/pipeline', { method: 'POST', headers: { Authorization: 'Bearer ' + k, 'Content-Type': 'application/json' }, body: JSON.stringify(cmds) }).then(r => r.json()).catch(() => null) : Promise.resolve(null);
  const lim = await kv([['INCR', `sup:rl:${day}:${ip}`], ['EXPIRE', `sup:rl:${day}:${ip}`, 90000]]);
  if (lim && lim[0] && lim[0].result > 5) return send(429, { e: 'limit' });
  const row = { at: new Date().toISOString(), em, t, l, p, c };
  const saved = await kv([['LPUSH', 'sup:v1', JSON.stringify(row)], ['LTRIM', 'sup:v1', 0, 4999], ['INCR', 'sup:count']]);
  let mailed = false;
  if (process.env.BREVO_KEY) {
    const body = `${t}\n\n— ${em} · ${l} · ${c} · https://whatifstack.com${p}` + (hist ? `\n\nSupport chat before:\n${hist}` : '');
    try {
      const r = await fetch('https://api.brevo.com/v3/smtp/email', { method: 'POST', headers: { 'api-key': process.env.BREVO_KEY, 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ sender: { name: 'WhatIfStack support form', email: process.env.AUTH_FROM || 'login@whatifstack.com' }, to: [{ email: process.env.SUPPORT_TO || 'support@whatifstack.com' }],
          replyTo: { email: em }, subject: `[Support ${l}] ${t.replace(/\s+/g, ' ').slice(0, 70)}`, textContent: body }) });
      mailed = r.ok;
    } catch (e) { }
  }
  const tok = process.env.TG_BOT_TOKEN, admin = process.env.TG_ADMIN_CHAT;
  if (tok && admin) {
    try { await fetch(`https://api.telegram.org/bot${tok}/sendMessage`, { method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ chat_id: admin, text: `📩 Support (${l}, ${c})\n${em}\n${p}\n\n${t.slice(0, 3000)}`, disable_web_page_preview: true }) }) } catch (e) { }
  }
  if (!saved && !mailed) return send(503, { e: 'off' });
  return send(200, { ok: 1 });
};
