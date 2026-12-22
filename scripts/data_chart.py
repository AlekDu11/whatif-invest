#!/usr/bin/env python3
"""Own data charts for «Звіт WhatIfStack» articles (owner 2026-12-23: «як CryptoRank — свої дані, свої скріни, від свого імені»).

Same look as the v3 covers: dark card, Geologica headings, Onest text, green/red accents, 2× render, WebP into content/img/.
Images under /assets/img/* are served from GitHub content/img when they are not in the deploy, so a new article needs no deploy.

  python3 scripts/data_chart.py ls  <out.webp> "<title>" "<subtitle>" "BTC=273.2:470.7" "HYPE=273.2:107.2" ...   (longs vs shorts, $M)
  python3 scripts/data_chart.py rows <out.webp> "<title>" "<subtitle>" "col1|col2|col3|col4" "a|b|c|d" ...        (a ranked table card)
  python3 scripts/data_chart.py bars <out.webp> "<title>" "<subtitle>" "Label=value" ...                          (simple ranked bars)
Needs: pillow.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(ROOT, 'scripts', 'fonts')
K = 2   # render scale
BG, CARD, LINE, TEXT, MUTED = (11, 20, 17), (18, 32, 27), (34, 54, 46), (236, 244, 240), (150, 168, 160)
GOOD, BAD, ACC = (52, 211, 153), (255, 107, 107), (63, 209, 155)
W = 1200


def F(kind, size):
    f = {'h': 'geologica-700.ttf', 's': 'geologica-600.ttf', 't': 'onest.ttf'}[kind]
    return ImageFont.truetype(os.path.join(FD, f), size * K)


def money(v):
    v = float(v)
    if abs(v) >= 1000:
        return f'${v / 1000:.2f} млрд'.replace('.', ',')
    return f'${v:.1f} млн'.replace('.', ',')


def canvas(h, title, sub):
    im = Image.new('RGB', (W * K, h * K), BG)
    d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle((16 * K, 16 * K, (W - 16) * K, (h - 16) * K), radius=26 * K, fill=CARD, outline=LINE, width=2 * K)
    d.text((48 * K, 44 * K), title, font=F('h', 34), fill=TEXT)
    d.text((48 * K, 92 * K), sub, font=F('t', 19), fill=MUTED)
    foot = 'whatifstack.com · дані WhatIfStack'
    d.text((48 * K, (h - 58) * K), foot, font=F('s', 16), fill=ACC)
    return im, d


def glow_bar(im, box, col, r):
    """Bar with a soft glow under it (quarter-size blur, screen blend)."""
    x0, y0, x1, y1 = box
    g = Image.new('RGB', im.size, (0, 0, 0))
    ImageDraw.Draw(g).rounded_rectangle(box, radius=r, fill=tuple(int(c * .55) for c in col))
    g = g.resize((im.size[0] // 4, im.size[1] // 4)).filter(ImageFilter.GaussianBlur(4)).resize(im.size)
    from PIL import ImageChops
    im.paste(ImageChops.screen(im, g))
    ImageDraw.Draw(im, 'RGBA').rounded_rectangle(box, radius=r, fill=col)


def longs_shorts(out, title, sub, rows):
    """rows: [(label, longs $M, shorts $M)] → one stacked bar per row, % of shorts on the right."""
    h = 190 + 74 * len(rows) + 80
    im, d = canvas(h, title, sub)
    mx = max(l + s for _, l, s in rows) or 1
    x0, x1 = 230 * K, (W - 220) * K
    y = 176 * K
    d.text((x0, (y // K - 34) * K), 'лонги', font=F('s', 16), fill=GOOD)
    d.text((x0 + 90 * K, (y // K - 34) * K), 'шорти', font=F('s', 16), fill=BAD)
    for lab, l, s in rows:
        d = ImageDraw.Draw(im, 'RGBA')
        d.text((48 * K, y + 6 * K), lab, font=F('h', 24), fill=TEXT)
        wl = (x1 - x0) * l / mx
        ws = (x1 - x0) * s / mx
        if wl > 4 * K:
            glow_bar(im, (x0, y, x0 + wl, y + 40 * K), GOOD, 10 * K)
        if ws > 4 * K:
            glow_bar(im, (x0 + wl + 4 * K, y, x0 + wl + 4 * K + ws, y + 40 * K), BAD, 10 * K)
        d = ImageDraw.Draw(im, 'RGBA')
        sh = s / (l + s) * 100 if l + s else 0
        col = BAD if sh >= 50 else GOOD
        d.text((x1 + 24 * K, y + 2 * K), f'{sh:.0f}% шорти', font=F('h', 22), fill=col)
        d.text((x1 + 24 * K, y + 30 * K), money(l + s), font=F('t', 15), fill=MUTED)
        y += 74 * K
    save(im, out)


def rows_card(out, title, sub, head, rows):
    n = len(head)
    h = 190 + 62 * len(rows) + 70
    im, d = canvas(h, title, sub)
    xs = [48] + [48 + 330 + i * ((W - 48 - 330 - 60) // (n - 1)) for i in range(n - 1)]
    y = 150
    for i, t in enumerate(head):
        d.text((xs[i] * K, y * K), t, font=F('s', 16), fill=MUTED)
    y += 36
    for k, r in enumerate(rows):
        if k % 2 == 0:
            d.rounded_rectangle((32 * K, (y - 10) * K, (W - 32) * K, (y + 46) * K), radius=12 * K, fill=(24, 42, 35))
        for i, t in enumerate(r):
            col = TEXT
            if t.startswith('+'):
                col = GOOD
            elif t.startswith('−') or t.startswith('-'):
                col = BAD
            if t in ('Лонг', 'LONG'):
                col = GOOD
            if t in ('Шорт', 'SHORT'):
                col = BAD
            d.text((xs[i] * K, (y + 4) * K), t, font=F('h' if i == 0 else 's', 21 if i == 0 else 20), fill=col)
        y += 62
    save(im, out)


def bars(out, title, sub, rows):
    h = 170 + 64 * len(rows) + 80
    im, d = canvas(h, title, sub)
    mx = max(abs(v) for _, v in rows) or 1
    x0, x1 = 300 * K, (W - 200) * K
    y = 150 * K
    for lab, v in rows:
        d = ImageDraw.Draw(im, 'RGBA')
        d.text((48 * K, y + 4 * K), lab, font=F('s', 21), fill=TEXT)
        w = (x1 - x0) * abs(v) / mx
        glow_bar(im, (x0, y, x0 + max(w, 6 * K), y + 36 * K), GOOD if v >= 0 else BAD, 9 * K)
        d = ImageDraw.Draw(im, 'RGBA')
        d.text((x0 + w + 16 * K, y + 2 * K), f'{v:+.1f}%'.replace('.', ',').replace('-', '−'), font=F('h', 22), fill=GOOD if v >= 0 else BAD)
        y += 64 * K
    save(im, out)


def save(im, out):
    im = im.resize((im.size[0] // K, im.size[1] // K), Image.LANCZOS)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    im.save(out, 'WEBP', quality=88, method=6)
    print(out, im.size)


if __name__ == '__main__':
    kind, out, title, sub, *rest = sys.argv[1:]
    if kind == 'ls':
        rows = []
        for x in rest:
            lab, v = x.split('=', 1)
            l, s = v.split(':')
            rows.append((lab, float(l), float(s)))
        longs_shorts(out, title, sub, rows)
    elif kind == 'rows':
        rows_card(out, title, sub, rest[0].split('|'), [r.split('|') for r in rest[1:]])
    elif kind == 'bars':
        bars(out, title, sub, [(x.split('=')[0], float(x.split('=')[1])) for x in rest])
