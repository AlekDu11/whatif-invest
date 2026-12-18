#!/usr/bin/env python3
"""Branded cover images (1200x630 JPEG) for articles and news briefs.

Usage:
  python3 scripts/cover.py --missing          # render covers for every post that has none yet
  python3 scripts/cover.py --all              # re-render everything (after a design change)
  python3 scripts/cover.py blog en my-slug    # one cover

Output: content/covers/<blog|news>/<lang>/<slug>.jpg (build.py uses it as the share image and the article hero).
Optional front matter: `stat: +52%` (big gold number) and `stat_label: $10 a day for 5 years` (small line under it).
Languages whose script the brand fonts do not cover (ja, ko, zh, th, hi, ar) fall back to the English cover.
Needs Pillow (pip install pillow).
"""
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from i18n_n import N  # noqa: E402
from i18n_ai import AI  # noqa: E402
from i18n_act import ACT  # noqa: E402

FD = os.path.join(ROOT, 'scripts', 'fonts')
F_BOLD, F_SEMI, F_TEXT = (os.path.join(FD, f) for f in ('geologica-700.ttf', 'geologica-600.ttf', 'onest.ttf'))
CMAP = set(TTFont(F_BOLD).getBestCmap()) & set(TTFont(F_TEXT).getBestCmap())
W, H = 1200, 630
BG, CARD, LINE = (12, 22, 19), (18, 32, 27), (24, 42, 36)
TEXT, MUTED, GREEN, GOLD = (236, 244, 240), (150, 172, 163), (63, 209, 155), (240, 181, 58)
LOGOS = os.path.join(ROOT, 'data', 'logos')
_B = None
# Non-Latin scripts: system fonts (Noto CJK, TLWG, FreeFont, DejaVu; libraqm shapes Arabic/Devanagari). Skipped when missing.
_CJK = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
SCRIPT_FONTS = {'ja': (_CJK, 0), 'ko': (_CJK, 1), 'zh': (_CJK, 2), 'th': ('/usr/share/fonts/opentype/tlwg/Loma-Bold.otf', 0),
                'hi': ('/usr/share/fonts/truetype/freefont/FreeSansBold.ttf', 0), 'ar': ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 0)}
CHAR_WRAP = {'ja', 'zh'}   # no spaces between words


def script_font(lang):
    f = SCRIPT_FONTS.get(lang)
    return f if f and os.path.exists(f[0]) else None


def B():
    """build.py resolves {{shortcodes}} in titles to today's numbers and holds the price series."""
    global _B
    if _B is None:
        sys.argv = sys.argv[:1]
        import build as _b
        _B = _b
    return _B


def front(path):
    raw = open(path, encoding='utf-8').read()
    if not raw.startswith('---'):
        return {}
    head = raw[3:].split('\n---', 1)[0]
    return {k.strip(): v.strip().strip('"') for k, _, v in (l.partition(':') for l in head.strip().splitlines()) if k.strip()}


def fits(text):
    return all(ord(c) in CMAP or c in ' \n' for c in text)


def wrap(draw, text, font, width, chars=False):
    words, lines, cur = (re.findall(r'[A-Za-z0-9.,%$~+\-–]+|.', text) if chars else text.split()), [], ''
    for w in words:
        t = (cur + w) if chars else (cur + ' ' + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if chars:   # CJK: a line never starts with closing punctuation
        for i in range(1, len(lines)):
            while lines[i] and lines[i][0] in '？！、。，）」』：；?!,.):;%':
                lines[i - 1] += lines[i][0]
                lines[i] = lines[i][1:]
        lines = [ln.strip() for ln in lines if ln.strip()]
    return lines


def stack(d, x, y, s):
    for bx, by, bw, bh, c in ((3, 15, 18, 5, GOLD), (5, 9.5, 14, 4.5, GREEN), (7.5, 4, 9, 4.5, TEXT)):
        X, Y = x + bx * s, y + by * s
        d.rounded_rectangle([X, Y, X + bw * s, Y + bh * s], radius=bh * s / 2, fill=c)


def label(kind, lang, cat):
    n = N.get(lang) or N['en']
    if kind == 'news':
        return n['n_nav']
    cats = n['cats'].split('|')
    return {'analytics': cats[1], 'guides': cats[2], 'reports': cats[3], 'ai': (AI.get(lang) or AI['en'])['nav'], 'activities': (ACT.get(lang) or ACT['en'])['nav']}.get(cat, cats[1])


def render(kind, lang, slug, meta, out):
    title = meta.get('title', '')
    if '{{' in title:
        title = B().post_meta_title(dict(meta), lang)
    title = re.sub(r'\s+', ' ', title).strip()
    stat, stat_l = meta.get('stat', ''), meta.get('stat_label', '')
    sf_ = None
    if not title or not fits(title + stat + stat_l + label(kind, lang, meta.get('category', 'analytics'))):
        sf_ = script_font(lang) if title else None
        if not sf_:
            return False
    if sf_ is None and kind != 'x':
        return render_v2(kind, lang, slug, meta, title, out)
    rtl = sf_ is not None and lang == 'ar'
    kw = {'direction': 'rtl'} if rtl else {}
    def TF(path, size):   # title/label font: the script font when the text is not Latin/Cyrillic
        return ImageFont.truetype(sf_[0], size, index=sf_[1]) if sf_ else ImageFont.truetype(path, size)
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 60):
        d.line([(x, 0), (x, H)], fill=(16, 28, 24))
    d.rectangle([0, 0, 10, H], fill=GOLD)
    ids = [a.strip() for a in meta.get('assets', '').split(',') if a.strip()]
    try:
        A = B().A
        ser = next((A[i]['p'][-61:] for i in ids if i in A and len(A[i].get('p', [])) > 12), None)
    except Exception:
        ser = None
    if ser:
        lo, hi = min(ser), max(ser)
        band = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        bd = ImageDraw.Draw(band)
        pts = [(40 + k * (W - 80) / (len(ser) - 1), 600 - (v - lo) / ((hi - lo) or 1) * 230) for k, v in enumerate(ser)]
        up = ser[-1] >= ser[0]
        col = (63, 209, 155) if up else (240, 110, 110)
        bd.polygon(pts + [(W - 40, 630), (40, 630)], fill=col + (22,))
        bd.line(pts, fill=col + (110,), width=4, joint='curve')
        im.paste(band, (0, 0), band)
        d = ImageDraw.Draw(im)
    # brand + category
    stack(d, 64, 46, 2.1)
    d.text((120, 52), 'whatifstack', font=ImageFont.truetype(F_BOLD, 30), fill=TEXT)
    cf = TF(F_SEMI, 24)
    cat = meta.get('label') or label(kind, lang, meta.get('category', 'analytics'))
    cw = d.textlength(cat, font=cf, **kw)
    d.rounded_rectangle([W - 64 - cw - 36, 46, W - 64, 92], radius=23, fill=CARD, outline=LINE, width=2)
    d.text((W - 64 - cw - 18, 55 if not sf_ else 53), cat, font=cf, fill=GREEN, **kw)
    # title: largest size that fits in 4 lines
    right = 64 + (360 if stat else 0)
    tw = W - 128 - (380 if stat else 0)
    for size in (68, 62, 56, 50, 46, 42):
        f = TF(F_BOLD, size)
        lines = wrap(d, title, f, tw, chars=sf_ is not None and lang in CHAR_WRAP)
        if len(lines) <= 4:
            break
    lines = lines[:4]
    y = 150 + (4 - len(lines)) * size * 0.28
    for ln in lines:
        x0 = (64 + tw - d.textlength(ln, font=f, **kw)) if rtl else 64
        d.text((x0, y), ln, font=f, fill=TEXT, **kw)
        y += size * (1.14 if not sf_ else 1.3)
    # optional big number on the right
    if stat:
        for ss in (96, 84, 72, 62, 54, 46):   # shrink long stats so they never run into the title
            sf = ImageFont.truetype(F_BOLD, ss)
            sw = d.textlength(stat, font=sf)
            if sw <= 370:
                break
        d.text((W - 64 - sw, 230), stat, font=sf, fill=GOLD if not stat.startswith(('-', '−')) else (240, 110, 110))
        if stat_l:
            lf = TF(F_TEXT, 24)
            for k, ln in enumerate(wrap(d, stat_l, lf, 330, chars=sf_ is not None and lang in CHAR_WRAP)[:2]):
                d.text((W - 64 - d.textlength(ln, font=lf, **kw), 350 + k * 32), ln, font=lf, fill=MUTED, **kw)
    # bottom: asset logos + date + site
    x = 64
    for aid in [a.strip() for a in meta.get('assets', '').split(',') if a.strip()][:4]:
        p = os.path.join(LOGOS, aid + '.webp')
        if os.path.exists(p):
            lg = Image.open(p).convert('RGBA').resize((56, 56), Image.LANCZOS)
            mask = Image.new('L', (56, 56), 0)
            ImageDraw.Draw(mask).ellipse([0, 0, 55, 55], fill=255)
            d.ellipse([x - 3, 527, x + 59, 589], fill=TEXT)
            im.paste(lg, (x, 530), mask)
            x += 70
    bf = ImageFont.truetype(F_TEXT, 24)
    date = meta.get('date', '')[:10]
    d.text((x + (16 if x > 64 else 0), 545), date, font=bf, fill=MUTED)
    site = 'whatifstack.com'
    d.text((W - 64 - d.textlength(site, font=bf), 545), site, font=bf, fill=MUTED)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.save(out, 'JPEG', quality=84, optimize=True, progressive=True)
    return True


RED = (255, 107, 107)


def _num(v):
    """3353 → «3 353», 0.0123 → «0,0123», 64210.5 → «64 211» (cover labels, no currency)."""
    if v >= 100:
        return f'{v:,.0f}'.replace(',', ' ')
    if v >= 1:
        return f'{v:,.2f}'.replace(',', ' ').replace('.', ',')
    return f'{v:.4g}'.replace('.', ',')


def _bars(meta):
    """front matter  bars: Золото=3353, S&P 500=2679, Долар=1660   (+ optional  bars_line: 1803 ціни +80%)"""
    out = []
    for part in (meta.get('bars') or '').split(','):
        k, _, v = part.rpartition('=')
        try:
            out.append((k.strip(), float(v.strip().replace(' ', ''))))
        except ValueError:
            pass
    ln = (meta.get('bars_line') or '').split(None, 1)
    try:
        line = (float(ln[0]), ln[1] if len(ln) > 1 else '')
    except (ValueError, IndexError):
        line = None
    return out[:7], line


def render_v2(kind, lang, slug, meta, title, out):
    """Cover v2 (owner 2026-12-18: «картинка дуже погана і не цікава»): short hook + big number on the left,
    a real chart on the right — the article's own numbers as bars (front matter bars:) or the price chart of the
    first asset — so the cover itself tells the story. 2× supersampled for clean edges."""
    S = 2
    im = Image.new('RGB', (W * S, H * S), BG)
    d = ImageDraw.Draw(im)
    F = lambda path, size: ImageFont.truetype(path, int(size * S))
    stack(d, 60 * S, 40 * S, 2.0 * S)
    d.text((112 * S, 45 * S), 'whatifstack', font=F(F_BOLD, 28), fill=TEXT)
    cat = meta.get('label') or label(kind, lang, meta.get('category', 'analytics'))
    cf = F(F_SEMI, 22)
    cw = d.textlength(cat, font=cf)
    d.rounded_rectangle([(560 * S) - cw - 36 * S, 40 * S, 560 * S, 84 * S], radius=22 * S, fill=CARD, outline=LINE, width=2 * S)
    d.text(((560 * S) - cw - 18 * S, 48 * S), cat, font=cf, fill=GREEN)
    # left column: hook (cover_title or the title) + big number
    hook = re.sub(r'\s+', ' ', meta.get('cover_title') or title).strip()
    stat, stat_l = meta.get('stat', ''), meta.get('stat_label', '')
    if re.fullmatch(r'\d{4,}', stat):
        stat = f'{int(stat):,}'.replace(',', ' ')
    lw = 500 * S
    max_lines = 3 if stat else 5
    for size in (60, 54, 48, 44, 40, 36, 32):
        f = F(F_BOLD, size)
        lines = wrap(d, hook, f, lw)
        if len(lines) <= max_lines:
            break
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(' ,.:;—-') + '…'
    y = 124 * S
    for ln in lines:
        d.text((60 * S, y), ln, font=f, fill=TEXT)
        y += int(size * 1.16 * S)
    if stat:
        y += 18 * S
        for ss in (104, 92, 80, 68, 58):
            sf = F(F_BOLD, ss)
            if d.textlength(stat, font=sf) <= lw:
                break
        neg = stat.startswith(('-', '−'))
        d.text((58 * S, y), stat, font=sf, fill=RED if neg else GOLD)
        y += int(ss * 1.08 * S)
        lf = F(F_TEXT, 24)
        for ln in wrap(d, stat_l, lf, lw)[:2]:
            d.text((60 * S, y), ln, font=lf, fill=MUTED)
            y += 32 * S
    # right column: chart card
    cx0, cy0, cx1, cy1 = 600 * S, 40 * S, 1144 * S, 572 * S
    d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=28 * S, fill=CARD, outline=LINE, width=2 * S)
    bars, bline = _bars(meta)
    ids = [a.strip() for a in meta.get('assets', '').split(',') if a.strip()]
    drawn = False
    if len(bars) >= 2:
        n = len(bars)
        top, base = 120 * S, 500 * S
        mx = max(v for _, v in bars + ([('', bline[0])] if bline else [])) * 1.08
        gap = 14 * S
        bw = ((cx1 - cx0) - 60 * S - gap * (n - 1)) / n
        Y = lambda v: base - (base - top) * v / mx
        if bline:
            yl = Y(bline[0]); x = cx0 + 24 * S
            while x < cx1 - 24 * S:
                d.line([(x, yl), (min(x + 12 * S, cx1 - 24 * S), yl)], fill=TEXT, width=3 * S); x += 24 * S
        vf, nf = F(F_BOLD, 22 if n <= 6 else 19), F(F_SEMI, 18 if n <= 6 else 16)
        for k, (nm_, v) in enumerate(bars):
            x = cx0 + 30 * S + k * (bw + gap)
            c = GOLD if k == 0 else (GREEN if not bline or v >= bline[0] else RED)
            d.rounded_rectangle([x, Y(v), x + bw, base], radius=10 * S, fill=c)
            lab = _num(v); tw = d.textlength(lab, font=vf)
            d.rectangle([x + (bw - tw) / 2 - 5 * S, Y(v) - 34 * S, x + (bw + tw) / 2 + 5 * S, Y(v) - 6 * S], fill=CARD)
            d.text((x + (bw - tw) / 2, Y(v) - 34 * S), lab, font=vf, fill=TEXT)
            nm_l = wrap(d, nm_, nf, bw + gap - 4 * S)[:2]
            for j, ln in enumerate(nm_l):
                d.text((x + (bw - d.textlength(ln, font=nf)) / 2, base + (12 + j * 22) * S), ln, font=nf, fill=MUTED)
        if bline and bline[1]:
            bf_ = F(F_BOLD, 20); t = bline[1]; tw = d.textlength(t, font=bf_)
            d.rectangle([cx1 - 30 * S - tw - 8 * S, Y(bline[0]) - 36 * S, cx1 - 22 * S, Y(bline[0]) - 6 * S], fill=CARD)
            d.text((cx1 - 26 * S - tw, Y(bline[0]) - 34 * S), t, font=bf_, fill=TEXT)
        if meta.get('bars_title'):
            d.text((cx0 + 30 * S, cy0 + 26 * S), meta['bars_title'], font=F(F_SEMI, 22), fill=MUTED)
        drawn = True
    if not drawn:
        try:
            A = B().A
            aid = next((i for i in ids if i in A and len(A[i].get('p', [])) > 12), None)
        except Exception:
            aid = None
        if aid:
            a = A[aid]
            months = 12 if kind == 'news' else 60
            ser = list(a['p'][-months:])
            if a.get('price'):
                ser[-1] = a['price']
            nm_ = (a.get('name') or {}).get(lang) or (a.get('name') or {}).get('en') or a.get('tk', aid)
            # header: logo + name + change
            hx = cx0 + 30 * S
            lp = os.path.join(LOGOS, aid + '.webp')
            if os.path.exists(lp):
                lg = Image.open(lp).convert('RGBA').resize((52 * S, 52 * S), Image.LANCZOS)
                mask = Image.new('L', lg.size, 0); ImageDraw.Draw(mask).ellipse([0, 0, lg.size[0] - 1, lg.size[1] - 1], fill=255)
                d.ellipse([hx - 2 * S, cy0 + 26 * S, hx + 54 * S, cy0 + 82 * S], fill=TEXT)
                im.paste(lg, (int(hx), int(cy0 + 28 * S)), mask); hx += 68 * S
            d.text((hx, cy0 + 26 * S), nm_[:22], font=F(F_BOLD, 28), fill=TEXT)
            yrs = months // 12
            per = ({'uk': 'за рік', 'ru': 'за год'}.get(lang, '1 year') if yrs == 1 else {'uk': f'за {yrs} р.', 'ru': f'за {yrs} г.'}.get(lang, f'{yrs} years'))
            d.text((hx, cy0 + 62 * S), per, font=F(F_TEXT, 20), fill=MUTED)
            ch = ser[-1] / ser[0] - 1 if ser[0] else 0
            pill = f'{"+" if ch >= 0 else "−"}{abs(ch) * 100:.0f}%'
            pf = F(F_BOLD, 26); pw = d.textlength(pill, font=pf)
            col = GREEN if ch >= 0 else RED
            d.rounded_rectangle([cx1 - 30 * S - pw - 28 * S, cy0 + 30 * S, cx1 - 30 * S, cy0 + 76 * S], radius=23 * S, fill=col)
            d.text((cx1 - 30 * S - pw - 14 * S, cy0 + 36 * S), pill, font=pf, fill=BG)
            # line + area
            lo, hi = min(ser), max(ser)
            gx0, gx1, gy0, gy1 = cx0 + 30 * S, cx1 - 30 * S, cy0 + 130 * S, cy1 - 70 * S
            pts = [(gx0 + k * (gx1 - gx0) / (len(ser) - 1), gy1 - (v - lo) / ((hi - lo) or 1) * (gy1 - gy0)) for k, v in enumerate(ser)]
            area = Image.new('RGBA', im.size, (0, 0, 0, 0)); ad = ImageDraw.Draw(area)
            ad.polygon(pts + [(gx1, gy1), (gx0, gy1)], fill=col + (48,))
            im.paste(area, (0, 0), area); d = ImageDraw.Draw(im)
            d.line(pts, fill=col, width=5 * S, joint='curve')
            ex, ey = pts[-1]
            d.ellipse([ex - 9 * S, ey - 9 * S, ex + 9 * S, ey + 9 * S], fill=col, outline=CARD, width=3 * S)
            af = F(F_SEMI, 20)
            y0l = a.get('end', '')[:4]
            st = a.get('start', '')
            try:
                sy, sm = map(int, st.split('-')); ey_, em = map(int, a['end'].split('-'))
                k0 = (ey_ * 12 + em) - (len(ser) - 1)
                y0l = str((k0 - 1) // 12)
            except Exception:
                pass
            d.text((gx0, gy1 + 16 * S), y0l, font=af, fill=MUTED)
            nl = 'зараз' if lang == 'uk' else ('сейчас' if lang == 'ru' else 'now')
            d.text((gx1 - d.textlength(nl, font=af), gy1 + 16 * S), nl, font=af, fill=MUTED)
            hl = '$' + _num(hi); ll = '$' + _num(lo)
            d.text((gx0, gy0 - 30 * S), hl, font=af, fill=MUTED)
            drawn = True
    if not drawn:   # no data: big brand mark instead of an empty card
        stack(d, cx0 + (cx1 - cx0) / 2 - 90 * S, cy0 + (cy1 - cy0) / 2 - 110 * S, 9 * S)
    # bottom line
    bf = F(F_TEXT, 22)
    d.text((60 * S, 586 * S), meta.get('date', '')[:10], font=bf, fill=MUTED)
    site = 'whatifstack.com'
    d.text((1144 * S - d.textlength(site, font=F(F_BOLD, 22)), 586 * S), site, font=F(F_BOLD, 22), fill=TEXT)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.resize((W, H), Image.LANCZOS).save(out, 'JPEG', quality=88, progressive=True)
    return True


def posts():
    for kind in ('blog', 'news'):
        base = os.path.join(ROOT, 'content', kind)
        for lang in sorted(os.listdir(base)) if os.path.isdir(base) else []:
            for fn in sorted(os.listdir(os.path.join(base, lang))):
                if fn.endswith('.md'):
                    yield kind, lang, fn[:-3], os.path.join(base, lang, fn)


def out_path(kind, lang, slug):
    return os.path.join(ROOT, 'content', 'covers', kind, lang, slug + '.jpg')


def main():
    args = sys.argv[1:]
    if args[:1] == ['--x']:   # card for an X post: --x <slug> --lang en --title ... [--stat ..] [--stat-label ..] [--assets btc,eth] [--label ..]
        import argparse, datetime
        ap = argparse.ArgumentParser()
        ap.add_argument('--x'); ap.add_argument('--lang', default='en'); ap.add_argument('--title', required=True)
        ap.add_argument('--stat', default=''); ap.add_argument('--stat-label', default=''); ap.add_argument('--assets', default=''); ap.add_argument('--label', default='')
        o = ap.parse_args(args)
        meta = dict(title=o.title, stat=o.stat, stat_label=o.stat_label, assets=o.assets, label=o.label, date=datetime.date.today().isoformat())
        path = out_path('x', o.lang, o.x)
        print(path if render('x', o.lang, o.x, meta, path) else 'skipped (unsupported script)')
        return
    if len(args) == 3:
        kind, lang, slug = args
        ok = render(kind, lang, slug, front(os.path.join(ROOT, 'content', kind, lang, slug + '.md')), out_path(kind, lang, slug))
        print('rendered' if ok else 'skipped (unsupported script or no title)')
        return
    every = '--all' in args
    n = 0
    for kind, lang, slug, path in posts():
        o = out_path(kind, lang, slug)
        if every or not os.path.exists(o):
            n += render(kind, lang, slug, front(path), o)
    print(f'covers rendered: {n}')


if __name__ == '__main__':
    main()
