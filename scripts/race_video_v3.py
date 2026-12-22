#!/usr/bin/env python3
"""Race video v3 (test, 2026-12-04): "$100 every month into A vs B" — hook intro, daily line, story banners, profit finale.

  python3 scripts/race_video_v3.py btc sol --since 2020-09 --daily data/daily.json --out x.mp4 [--fmt 9x16]

Compared with v2 (scripts/race_video.py, still the live template):
  * 2-second hook intro (also the thumbnail): big logos, "vs", "Who wins?"
  * daily closes when --daily is given ({id: {d0: 'YYYY-MM-DD', c: [close per day]}}), else monthly from data/market.json
  * area fill under each line, dashed "invested" line with a label, date pill
  * story banners while it plays: lead changes, first fall of 50 %+ from a peak, peak markers that stay on the chart
  * ~30 s total; a 5.5-second finale: profit in $, %, value now, bars, "A ended with N× B's balance"
Buys: $amt on the first day of each month (daily) or each month's close (monthly). Needs pillow + ffmpeg.
"""
import argparse, json, math, os, re, subprocess, sys, datetime as dt
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import race_video as rv  # logos, fonts, palette

ROOT = rv.ROOT
FPS = 30
BG, CARD, TEXT, MUTED, LINE, ACC, RED = (11, 20, 17), (21, 35, 29), (238, 245, 241), (142, 162, 153), (36, 54, 46), (63, 209, 155), (255, 112, 100)
PAL = [(255, 178, 36), (38, 232, 162), (92, 152, 255), (255, 96, 128)]   # owner 2026-12-22: brighter, like the site's compare chart
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
F = lambda w, z: ImageFont.truetype({'b': rv.F_BOLD, 's': rv.F_SEMI, 't': rv.F_TEXT}[w], z)


def money(v, sign=False):
    s = '-' if v < 0 else ('+' if sign else '')
    v = abs(v)
    if v >= 1e6:
        return f'{s}${v / 1e6:.2f}M'
    if v >= 1e5:
        return f'{s}${v / 1e3:.0f}K'
    return f'{s}${v:,.0f}'


def series(ids, A, since, daily, amt):
    """-> labels (date per step), values {id: [...]}, invested [...], buys"""
    if daily:
        D = {i: daily[i] for i in ids}
        d0 = max(dt.date.fromisoformat(D[i]['d0']) for i in ids)
        if since:
            d0 = max(d0, dt.date(int(since[:4]), int(since[5:7]), 1))
        d1 = min(dt.date.fromisoformat(D[i]['d0']) + dt.timedelta(len(D[i]['c']) - 1) for i in ids)
        days = [d0 + dt.timedelta(k) for k in range((d1 - d0).days + 1)]
        px = {i: [D[i]['c'][(d - dt.date.fromisoformat(D[i]['d0'])).days] for d in days] for i in ids}
        units = {i: 0.0 for i in ids}
        S = {i: [] for i in ids}
        inv, tot, last = [], 0.0, None
        for k, d in enumerate(days):
            if (d.year, d.month) != last:
                last = (d.year, d.month)
                tot += amt
                for i in ids:
                    units[i] += amt / px[i][k]
            inv.append(tot)
            for i in ids:
                S[i].append(units[i] * px[i][k])
        return days, S, inv
    ym = rv.ym
    start = max(ym(A[i]['start']) for i in ids)
    if since:
        start = max(start, ym(since))
    end = min(ym(A[i]['end']) for i in ids)
    months = list(range(start, end + 1))
    S, inv = {}, [amt * (k + 1) for k in range(len(months))]
    for i in ids:
        s0, p, u, v = ym(A[i]['start']), A[i]['p'], 0.0, []
        for m in months:
            u += amt / p[m - s0]
            v.append(u * p[m - s0])
        S[i] = v
    return [dt.date(m // 12, m % 12 + 1, 1) for m in months], S, inv


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ids', nargs='+')
    ap.add_argument('--amt', type=float, default=100)
    ap.add_argument('--since')
    ap.add_argument('--daily')
    ap.add_argument('--secs', type=float, default=23)
    ap.add_argument('--fmt', default='4x5', choices=('4x5', '9x16'))
    ap.add_argument('--out', required=True)
    ap.add_argument('--music', default='auto', help='auto = random track from social/music (scripts/bgmusic.py), none = silent, or a track name')
    a = ap.parse_args()
    W, H, OY, BOT = (1080, 1350, 0, 0) if a.fmt == '4x5' else (1080, 1920, 190, 320)
    A = json.load(open(os.path.join(ROOT, 'data', 'market.json')))
    A = A.get('assets', A)
    ids = [i for i in a.ids if i in A][:4]
    daily = json.load(open(a.daily)) if a.daily else None
    if daily and not all(i in daily for i in ids):
        daily = None
    days, S, inv = series(ids, A, a.since, daily, a.amt)
    n = len(days)
    name = lambda i: A[i].get('tk') if A[i].get('tk') and not str(A[i]['tk']).split('.')[0].isdigit() else (A[i].get('name') or {}).get('en', i.upper())
    def full(i):
        nm = (A[i].get('name') or {}).get('en', name(i))
        m_ = re.match(r'^(.+?) \((.+)\)$', nm)        # "Lilly (Eli)" -> "Eli Lilly"
        return f'{m_.group(2)} {m_.group(1)}' if m_ and len(m_.group(2).split()) == 1 else nm
    col = {i: PAL[k % len(PAL)] for k, i in enumerate(ids)}
    raw = {i: rv.logo(i, 200) or rv.badge(name(i), col[i], 200) for i in ids}
    LG = lambda i, z: rv.ringed(raw[i], col[i], z, ring=max(4, z // 14))
    lg_intro, lg_hdr, lg_head, lg_fin = ({i: LG(i, z) for i in ids} for z in (230, 74, 64, 92))
    fT, fH, fB, fM, fS, fX = F('b', 64), F('b', 46), F('b', 40), F('s', 30), F('s', 26), F('t', 22)
    f_huge, f_hook = F('b', 92), F('b', 58)
    d0, d1 = days[0], days[-1]
    since_txt = f'{MON[d0.month - 1]} {d0.year}'

    # ---- story events (lead changes, first -50 % fall from a peak, peaks) ----
    events = []                       # (step, text, colour)
    lead, lead_since = None, -999
    gap = max(1, n // 14)             # at most ~14 lead flips on screen
    run_pk = {i: 0 for i in ids}
    crashed = {i: False for i in ids}
    for k in range(n):
        if inv[k] < a.amt * 3:         # ignore the first 3 buys (noise)
            continue
        top = max(ids, key=lambda i: S[i][k])
        second = max((S[i][k] for i in ids if i != top), default=0)
        if top != lead and S[top][k] > second * 1.04:
            if lead is not None and k - lead_since >= gap:     # announce a real overtake, not every wiggle
                events.append((k, f'{name(top)} takes the lead', col[top]))
                lead_since = k
            lead = top
        for i in ids:
            run_pk[i] = max(run_pk[i], S[i][k])
            if not crashed[i] and S[i][k] < run_pk[i] * .5 and run_pk[i] > inv[k] * 1.3:
                crashed[i] = True
                events.append((k, f'{name(i)} -{(1 - S[i][k] / run_pk[i]) * 100:.0f}% from its peak', RED))
    events.sort()
    peaks = {i: max(range(n), key=lambda k: S[i][k]) for i in ids}

    # ---- timeline ----
    intro, anim, fin = int(2.0 * FPS), int(a.secs * FPS), int(5.5 * FPS)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)) or '.', exist_ok=True)
    enc = ['-crf', '30', '-maxrate', '400k', '-bufsize', '800k'] if a.fmt == '4x5' else ['-crf', '22', '-maxrate', '3500k', '-bufsize', '7000k']
    proc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                             '-c:v', 'libx264', '-preset', 'veryfast', *enc, '-pix_fmt', 'yuv420p', '-movflags', '+faststart', a.out], stdin=subprocess.PIPE)
    CX0, CX1, CY0, CY1 = 70, W - 250, 350 + OY, H - 150 - BOT
    ymax_s = None
    bg_static = Image.new('RGB', (W, H), BG)

    def header(d, im):
        x = 60
        for k, i in enumerate(ids):
            im.paste(lg_hdr[i], (int(x), 44 + OY), lg_hdr[i])
            d.text((x + 88, 52 + OY), name(i), font=fH, fill=col[i])
            x += 88 + d.textlength(name(i), font=fH) + 24
            if k < len(ids) - 1:
                d.text((x, 66 + OY), 'vs', font=fS, fill=MUTED)
                x += d.textlength('vs', font=fS) + 24
        d.text((60, 150 + OY), f'${a.amt:,.0f} every month into each', font=fM, fill=TEXT)

    def pill(d, txt, x1, y, fill, fg, font):
        w = d.textlength(txt, font=font)
        d.rounded_rectangle((x1 - w - 40, y, x1, y + 58), radius=29, fill=fill)
        d.text((x1 - w - 20, y + 10), txt, font=font, fill=fg)

    def footer(d):
        d.text((60, H - 104 - BOT), 'whatifstack.com', font=fM, fill=ACC)
        src = 'Binance daily closes' if daily else 'Monthly closes'
        d.text((60, H - 62 - BOT), f'{src} · price only · not investment advice', font=fX, fill=MUTED)

    total = intro + anim + fin
    ease = lambda tt: tt if tt < .85 else .85 + (1 - (1 - (tt - .85) / .15) ** 2) * .15
    ev_fr = [(intro + next((f for f in range(anim) if ease(f / (anim - 1)) * (n - 1) >= k_), anim), txt, c) for k_, txt, c in events]
    # keep banners from overlapping: push each to start after the previous one ends
    keep, last = [], -999
    for ef, txt, c in ev_fr:          # never shift a banner in time (it would label the wrong moment) — drop overlaps instead
        if ef >= last + int(1.6 * FPS):
            keep.append((ef, txt, c))
            last = ef
    ev_fr = keep
    GRAD = Image.new('L', (W, H), 0)   # area fill alpha: 0.32 at the top of the chart → 0.03 at the axis
    gdr = ImageDraw.Draw(GRAD)
    for yy in range(int(CY0) - 40, int(CY1) + 1):
        tt = min(1, max(0, (yy - CY0 + 40) / (CY1 - CY0 + 40)))
        gdr.line((0, yy, W, yy), fill=int(255 * (0.32 - 0.29 * tt)))
    for fr in range(total):
        im = bg_static.copy()
        d = ImageDraw.Draw(im, 'RGBA')
        if fr < intro:
            # ---------- hook intro ----------
            k = len(ids)
            sz = 230 if k == 2 else 180
            gapx = (W - k * sz) / (k + 1)
            y = (H - BOT - OY) / 2 - 300 + OY
            for q, i in enumerate(ids):
                x = gapx + q * (sz + gapx)
                bob = 6 * math.sin(fr / 6 + q * 2)
                L = lg_intro[i] if sz == 230 else LG(i, sz)
                im.paste(L, (int(x), int(y + bob)), L)
                t = name(i)
                d.text((x + sz / 2 - d.textlength(t, font=fH) / 2, y + sz + 26), t, font=fH, fill=col[i])
                if q < k - 1:
                    vx = x + sz + gapx / 2
                    d.text((vx - d.textlength('vs', font=fB) / 2, y + sz / 2 - 24), 'vs', font=fB, fill=MUTED)
            lines = [f'${a.amt:,.0f} every month', f'since {since_txt}.', 'Who wins?']
            yy = y + sz + 140
            for q, t in enumerate(lines):
                fc = ACC if q == 2 else TEXT
                d.text((W / 2 - d.textlength(t, font=f_hook) / 2, yy), t, font=f_hook, fill=fc)
                yy += 76
            footer(d)
        elif fr < intro + anim:
            # ---------- race ----------
            t = (fr - intro) / (anim - 1)
            e = ease(t)   # ease out the last stretch
            pos = e * (n - 1)
            j = int(pos)
            fj = pos - j
            j1 = min(j + 1, n - 1)
            val = lambda s: s[j] + (s[j1] - s[j]) * fj
            cv = {i: val(S[i]) for i in ids}
            invd = val(inv)
            header(d, im)
            cd = days[j]
            pill(d, f'{MON[cd.month - 1]} {cd.year}'.upper(), W - 60, 140 + OY, (238, 245, 241), BG, fB)
            d.text((60, 196 + OY), f'Invested so far: {money(inv[j])}', font=fS, fill=MUTED)
            ymax_t = max(max(max(S[i][:j + 2]) for i in ids), invd) * 1.10
            ymax_s = ymax_t if ymax_s is None else ymax_s + (ymax_t - ymax_s) * .10
            ymax = max(ymax_s, ymax_t / 1.10 * 1.03, invd * 1.05)
            X = lambda q: CX0 + (CX1 - CX0) * q / max(1, pos)
            Y = lambda v: CY1 - (CY1 - CY0) * v / ymax
            raw_st = ymax / 4
            mag = 10 ** math.floor(math.log10(raw_st))
            st = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw_st)   # round steps: stable labels
            g = 0
            while g * st <= ymax:
                gy = Y(g * st)
                d.line((CX0, gy, CX1, gy), fill=LINE, width=2)
                d.text((CX1 + 16, gy - 14), money(g * st), font=fX, fill=MUTED)
                g += 1
            # year ticks
            yrs = [q for q in range(1, j + 1) if days[q].year != days[q - 1].year]
            ev = 1
            while len(yrs) > 1 and (X(yrs[1]) - X(yrs[0])) * ev < 70:
                ev = {1: 2, 2: 5, 5: 10}.get(ev, ev * 2)
            for q in yrs:
                if days[q].year % ev == 0 and X(q) > CX0 + 40:
                    d.text((X(q) - 26, CY1 + 12), str(days[q].year), font=fX, fill=MUTED)
            step = max(1, int(pos / 420))              # ~420 points per line keeps drawing fast
            idx = list(range(0, j + 1, step)) + [j]
            order = sorted(ids, key=lambda i: -cv[i])   # biggest first, so the smaller one's fill is on top
            for i in order:   # gradient area: strong under the line, fading to the axis
                pts = [(X(q), Y(S[i][q])) for q in idx] + [(X(pos), Y(cv[i]))]
                mk = Image.new('L', (W, H), 0)
                ImageDraw.Draw(mk).polygon(pts + [(X(pos), CY1), (CX0, CY1)], fill=255)
                im.paste(col[i], mask=ImageChops.multiply(mk, GRAD))
            # invested (dashed)
            ipts = [(X(q), Y(inv[q])) for q in idx] + [(X(pos), Y(invd))]
            for q in range(0, len(ipts) - 1, 2):
                d.line(ipts[q] + ipts[q + 1], fill=MUTED + (200,), width=3)
            # glow: the lines drawn at quarter size, blurred, screened onto the frame
            gl = Image.new('RGB', (W // 4, H // 4), (0, 0, 0))
            gd = ImageDraw.Draw(gl)
            for i in order:
                pts = [(X(q) / 4, Y(S[i][q]) / 4) for q in idx] + [(X(pos) / 4, Y(cv[i]) / 4)]
                gd.line(pts, fill=col[i], width=3, joint='curve')
                hx4, hy4 = X(pos) / 4, Y(cv[i]) / 4
                gd.ellipse((hx4 - 5, hy4 - 5, hx4 + 5, hy4 + 5), fill=col[i])
            im = ImageChops.screen(im, gl.filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BILINEAR))
            d = ImageDraw.Draw(im, 'RGBA')
            for i in order:
                pts = [(X(q), Y(S[i][q])) for q in idx] + [(X(pos), Y(cv[i]))]
                d.line(pts, fill=col[i], width=6, joint='curve')
            # peak markers once passed
            for i in ids:
                pk = peaks[i]
                if pk <= j and S[i][pk] > inv[pk] * 1.5:
                    px_, py_ = X(pk), Y(S[i][pk])
                    d.ellipse((px_ - 7, py_ - 7, px_ + 7, py_ + 7), fill=col[i], outline=TEXT, width=2)
                    lab = f'peak {money(S[i][pk])}'
                    lx = min(max(px_ - d.textlength(lab, font=fX) / 2, CX0), CX1 - d.textlength(lab, font=fX))
                    d.text((lx, max(py_ - 36, CY0 - 30)), lab, font=fX, fill=col[i])
            # heads
            heads = sorted(((Y(cv[i]), i) for i in ids))
            placed, leader = [], heads[0][1]
            for yy, i in heads:
                ly = yy
                for p_ in placed:
                    if abs(ly - p_) < 84:
                        ly = p_ + 84
                placed.append(ly)
                hx = X(pos)
                d.ellipse((hx - 10, yy - 10, hx + 10, yy + 10), fill=col[i], outline=TEXT, width=3)
                lx = int(hx) + 24
                if abs(ly - yy) > 4:
                    d.line((hx + 10, yy, lx, ly), fill=col[i] + (160,), width=3)
                if i == leader:
                    gr = 42 + 5 * math.sin(fr / 4)
                    d.ellipse((lx + 32 - gr, ly - gr, lx + 32 + gr, ly + gr), fill=col[i] + (55,))
                    rv.crown(d, lx + 32, ly - 32 - 28, 34)
                im.paste(lg_head[i], (lx, int(ly) - 32), lg_head[i])
                roi = cv[i] / invd - 1 if invd else 0
                d.text((lx + 74, ly - 34), money(cv[i]), font=fM, fill=col[i])
                d.text((lx + 74, ly + 2), f'{roi * 100:+.0f}%', font=fX, fill=ACC if roi >= 0 else RED)
            # story banner (shown 1.7 s after its step is reached)
            for ef, txt, c in ev_fr:
                if ef <= fr < ef + int(1.5 * FPS):
                    al = min(1, (fr - ef) / 5, (ef + int(1.5 * FPS) - fr) / 5)
                    w = d.textlength(txt, font=fB)
                    bx, by = (W - w) / 2 - 34, 252 + OY
                    d.rounded_rectangle((bx, by, bx + w + 68, by + 66), radius=33, fill=c + (int(235 * al),))
                    d.text((bx + 34, by + 10), txt, font=fB, fill=BG + (int(255 * al),))
            footer(d)
        else:
            # ---------- finale ----------
            k = min(1.0, (fr - intro - anim) / 10)
            header(d, im)
            pill(d, (f'{d1.day} ' if daily else '') + f'{MON[d1.month - 1]} {d1.year}'.upper(), W - 60, 140 + OY, (238, 245, 241), BG, fB)
            rank = sorted(ids, key=lambda i: -S[i][-1])
            y = 250 + OY
            d.text((60, y), f'PROFIT ON {money(inv[-1])} EACH', font=fS, fill=MUTED)
            mons = sum(1 for q in range(1, n) if days[q].month != days[q - 1].month) + 1
            sub = f'{mons} buys · {since_txt} to {MON[d1.month - 1]} {d1.year}'
            d.text((W - 60 - d.textlength(sub, font=fX), y + 4), sub, font=fX, fill=MUTED)
            y += 60
            vmax = max(S[i][-1] for i in ids)
            rowh = 290 if len(ids) == 2 else (215 if len(ids) == 3 else 150)
            # 3 rows: smaller profit figure so it never runs into the bar
            bdy, pdy, boff = (100, 128, 46) if len(ids) == 2 else ((96, 104, 36) if len(ids) == 3 else (70, 84, 46))
            for r, i in enumerate(rank):
                v, pr = S[i][-1], S[i][-1] - inv[-1]
                im.paste(lg_fin[i] if rowh > 160 else lg_head[i], (60, int(y)), lg_fin[i] if rowh > 160 else lg_head[i])
                vn = f'Value now {money(v)}'
                nx = 170 if rowh > 160 else 140
                room = W - 60 - d.textlength(vn, font=fS) - 24 - nx
                fn = full(i)
                if d.textlength(fn, font=fB) > room:      # long fund names: use the ticker so it never runs into «Value now»
                    fn = name(i)
                d.text((nx, y + 18), fn, font=fB, fill=col[i])
                d.text((W - 60 - d.textlength(vn, font=fS), y + 26), vn, font=fS, fill=MUTED)
                big = f'{money(pr * k, sign=True)}'
                fb = f_huge if len(ids) == 2 else fT
                d.text((60, y + bdy), big, font=fb, fill=col[i] if pr >= 0 else RED)
                pct = f'{(v / inv[-1] - 1) * 100:+.1f}%'
                d.text((W - 60 - d.textlength(pct, font=fH), y + pdy), pct, font=fH, fill=ACC if pr >= 0 else RED)
                by = y + (rowh - boff)
                d.rounded_rectangle((60, by, W - 60, by + 26), radius=13, fill=LINE)
                d.rounded_rectangle((60, by, 60 + max(26, (W - 120) * v / vmax * k), by + 26), radius=13, fill=col[i])
                y += rowh + 30
            y += 30 if len(ids) == 2 else 0
            if len(rank) >= 2 and S[rank[1]][-1] > 0:
                x = S[rank[0]][-1] / S[rank[1]][-1]
                t1 = 'Same $%s every month. Same dates.' % f'{a.amt:,.0f}'
                t2 = f'{name(rank[0])} ended with {x:.2f}× {name(rank[1])}\'s balance'
                d.text((W / 2 - d.textlength(t1, font=fH) / 2, y + 10), t1, font=fH, fill=TEXT)
                d.text((W / 2 - d.textlength(t2, font=fM) / 2, y + 76), t2, font=fM, fill=MUTED)
            footer(d)
        proc.stdin.write(im.tobytes())
    proc.stdin.close()
    proc.wait()
    if a.music != 'none':   # owner 2026-12-20: videos must not be silent on X, YouTube, Telegram
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import bgmusic
        bgmusic.add(a.out, None if a.music == 'auto' else a.music)
    res = {i: dict(val=round(S[i][-1]), roi=round(S[i][-1] / inv[-1] - 1, 4), profit=round(S[i][-1] - inv[-1])) for i in ids}
    print(json.dumps(dict(out=a.out, since=since_txt, end=str(d1), invested=inv[-1], res=res, events=[(str(days[k]), t) for k, t, _ in events])))


if __name__ == '__main__':
    main()
