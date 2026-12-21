"""On-demand asset pages for languages whose long tail is not written as static files.

Vercel serves static files first; vercel.json rewrites /<lang>/<asset>/ to this function only when no
file exists. It renders the page with the same code and data as scripts/build.py (bundled with the
deployment), so the HTML is identical to a static page. The CDN caches each page for a day
(the cache is reset by every deploy, so asset versions always match).
"""
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs, unquote, urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import build  # noqa: E402  (loads data once per cold start, ~0.6 s)

LEGACY = {'bubbles': '', 'screener': '', 'calendar': '', 'heatmap': '', 'chip': 'crypto', 'beamx': 'crypto', 'broccoli714': 'memes', 'gns': 'crypto'}   # 2026-12-04: last 404s from Search Console   # removed tools / dropped coin
SECTIONS = {'blog', 'news', 'converter', 'compare', 'categories', 'crypto-exchanges', 'investors', 'learn', 'guide', 'memes', 'calculators'}
LANGS = set(build.ORDER)   # uk/en too: since 2026-11-22 their incomplete (noindex) pages are not static files either
_VER = {}
_404 = {}
RAW = 'https://raw.githubusercontent.com/AlekDu11/whatif-invest/main/'
_FEED = {}   # {'t': fetched at, 'i': data/feed/index.json}


def feed_index():
    """data/feed/index.json from GitHub (made by scripts/feed.py on every content push), cached 2 min per instance."""
    import time
    if _FEED.get('i') is None or time.time() - _FEED.get('t', 0) > 120:
        try:
            with urllib.request.urlopen(RAW + 'data/feed/index.json', timeout=4) as r:
                _FEED['i'] = json.loads(r.read())
            _FEED['t'] = time.time()
            build.DRIP_EXTRA = dict(((_FEED['i'].get('an') or {}).get('uk') or {}))   # drip_ok ranks analyses written after the deploy too
        except Exception as e:
            print('feed index failed', repr(e))
            return _FEED.get('i') or {}
    return _FEED['i']


_cover0 = build.cover


def _cover(kind, lang, slug):   # covers of posts newer than the deploy are not in the bundle → GitHub copy
    c = _cover0(kind, lang, slug)
    if c:
        return c
    langs = (feed_index().get(kind) or {}).get(slug) or {}
    for lg in (lang, 'en'):
        if langs.get(lg):   # served from GitHub by the /assets/covers/ rewrite in vercel.json until the deploy copies it
            return f'/assets/covers/{kind}/{langs[lg].split("/covers/")[1].split("/", 1)[1]}' if '/covers/' in langs[lg] else None
    return None


build.cover = _cover


def fresh_post(kind, lang, slug):
    """Owner 2026-12-05: new articles/news must work at their real URL (indexable) without a deploy.
    Fetches content/<kind>/<lang>/<slug>.md from GitHub and adds it to build.POSTS/NEWS; other languages of the
    same post get light placeholders so hreflang links are complete. Returns True when the post can be rendered."""
    src = build.POSTS if kind == 'blog' else build.NEWS
    have = (src.get(lang) or {}).get(slug)
    if have and not have.get('_stub'):
        return True
    langs = (feed_index().get(kind) or {}).get(slug)
    if not langs or lang not in langs:
        return False
    try:
        with urllib.request.urlopen(f'{RAW}content/{kind}/{lang}/{urllib.parse.quote(slug)}.md', timeout=4) as r:
            meta = build.parse_post(r.read().decode('utf-8'))
    except Exception as e:
        print('fresh post failed', kind, lang, slug, repr(e))
        return False
    src.setdefault(lang, {})[slug] = meta
    for lg in langs:
        if lg != lang and slug not in src.setdefault(lg, {}):
            src[lg][slug] = dict(meta, _stub=1)
    return True


_PROF = {}   # (lang, id) -> (fetched at, meta or None)


def fresh_profile(lang, aid):
    """2026-12-15 (owner: «точково, без оновлення всього сайту»): an analysis written after the deploy is read from GitHub
    (content/profiles/<lang>/<id>.md, cached 30 min per instance) and shown on the on-demand page right away; it also lifts the
    page's noindex (index_ok) because PROFILES now has it. Returns True when the page has a full analysis."""
    import time
    have = (build.PROFILES.get(lang) or {}).get(aid)
    if have and have.get('kind') == 'analysis' and not have.get('_fresh'):
        return True
    an = (feed_index().get('an') or {}).get(lang)
    if an is not None and aid not in an:   # the feed index lists every analysis on main → no GitHub request for the rest
        return bool(have and have.get('kind') == 'analysis')
    t, meta = _PROF.get((lang, aid), (0, None))
    if time.time() - t > 1800:
        meta = None
        try:
            with urllib.request.urlopen(f'{RAW}content/profiles/{lang}/{urllib.parse.quote(aid)}.md', timeout=4) as r:
                meta = build.parse_post(r.read().decode('utf-8'))
                meta['_fresh'] = 1
        except Exception as e:   # 404 = no analysis yet (the usual case)
            if '404' not in repr(e):
                print('fresh profile failed', lang, aid, repr(e))
            meta = have   # keep what the bundle has
        _PROF[(lang, aid)] = (time.time(), meta)
    if meta:
        build.PROFILES.setdefault(lang, {})[aid] = meta
    return bool(meta and meta.get('kind') == 'analysis')


_AUTH = {}


def fresh_author():
    """Owner 2026-12-15: the author bio (data/author.json) changes without a deploy — read from GitHub, cached 10 min per instance."""
    import time
    if time.time() - _AUTH.get('t', 0) > 600:
        _AUTH['t'] = time.time()
        try:
            with urllib.request.urlopen(RAW + 'data/author.json', timeout=4) as r:
                build.author_update(json.loads(r.read()))
        except Exception as e:
            print('author json failed', repr(e))   # keep the bundled copy


def uk_new_sitemap():
    """Owner 2026-12-15 («живий sitemap»): Ukrainian asset pages whose analysis was written after the deploy, so Google finds them
    the same day. The deploy moves them into sitemap-uk.xml. Same rule as the static one: index_ok + not google_thin."""
    an = (feed_index().get('an') or {}).get('uk') or {}
    out = []
    for aid, d in sorted(an.items(), key=lambda x: x[1], reverse=True):
        if aid not in build.A or build.has_analysis(aid, 'uk') or build.google_thin(aid) or not build.page_ok(aid, 'uk') or not build.drip_ok(aid):
            continue
        lm = f'<lastmod>{d}</lastmod>' if len(d) == 10 else ''
        out.append(f'<url><loc>{build.SITE}{build.url("uk", aid)}</loc>{lm}</url>')
    return '\n'.join(['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'] + out[:5000] + ['</urlset>'])


def ver(host):
    if not _VER:
        v = None
        for p in (os.path.join(ROOT, 'dist/assets/ver.json'),):
            if os.path.isfile(p):
                v = json.load(open(p))
        if v is None and host:
            try:
                with urllib.request.urlopen(f'https://{host}/assets/ver.json', timeout=3) as r:
                    v = json.loads(r.read())
            except Exception:
                v = None
        if v is None:
            return dict(css='0', js='0', ref='0', index='0')   # not cached: retry on the next request
        _VER.update(v)
    return _VER


def not_found(host):
    if 'h' not in _404:
        try:
            with urllib.request.urlopen(f'https://{host}/404.html', timeout=3) as r:
                _404['h'] = r.read()
        except Exception:
            return b'<!doctype html><meta charset="utf-8"><title>Not found</title><p>Page not found. <a href="/">WhatIfStack</a></p>'
    return _404['h']


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        q = parse_qs(urlparse(self.path).query)
        if (q.get('sm') or [''])[0] == 'uk-new':
            body = uk_new_sitemap().encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'application/xml; charset=utf-8')
            self.send_header('CDN-Cache-Control', 'public, s-maxage=3600, stale-while-revalidate=86400')
            self.end_headers()
            self.wfile.write(body)
            return
        lang, aid = (q.get('l') or [''])[0], unquote((q.get('a') or [''])[0]).lower()
        host = self.headers.get('x-forwarded-host') or self.headers.get('host') or 'whatifstack.com'
        lc, pg = (q.get('lc') or [None])[0], (q.get('p') or [''])[0]
        if lang in LANGS and lc is not None:   # world company rankings past the static pages (owner 2026-11-24: every company, not only the top 300)
            tab = {s or 'mcap': k for k, s in build.LC_TABS}.get(lc)
            if tab and pg.isdigit() and 1 < int(pg) <= build.lc_np(tab, None):
                try:
                    build.set_numfmt(lang)
                    _, html = build.lc_page(lang, tab, None, ver(host), int(pg))
                    self.send_response(200)
                    self.send_header('Content-Type', 'text/html; charset=utf-8')
                    self.send_header('Cache-Control', 'public, max-age=0, must-revalidate')
                    self.send_header('CDN-Cache-Control', 'public, s-maxage=604800, stale-while-revalidate=604800')
                    self.send_header('X-Rendered', 'on-demand')
                    self.end_headers()
                    self.wfile.write(html.encode('utf-8'))
                    return
                except Exception as e:
                    print('lc render failed', lang, lc, pg, repr(e))
            body = not_found(host)
            self.send_response(404)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(body)
            return
        sub = unquote((q.get('b') or [''])[0]).lower()
        if lang in LANGS and aid in ('blog', 'news') and sub and fresh_post(aid, lang, sub):
            try:
                build.set_numfmt(lang)
                body = (build.blog_post if aid == 'blog' else build.news_article)(lang, sub, ver(host)).encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Cache-Control', 'public, max-age=0, must-revalidate')
                self.send_header('CDN-Cache-Control', 'public, s-maxage=600, stale-while-revalidate=3600')
                self.send_header('X-Rendered', 'on-demand-post')
                self.end_headers()
                self.wfile.write(body)
                return
            except Exception as e:
                print('post render failed', lang, aid, sub, repr(e))
        if lang in ('uk', 'ru', 'en') and aid == 'author' and sub == build.AUTHOR['id']:   # author page: bio text live from data/author.json
            try:
                fresh_author()
                build.set_numfmt(lang)
                body = build.author_page(lang, ver(host)).encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Cache-Control', 'public, max-age=0, must-revalidate')
                self.send_header('CDN-Cache-Control', 'public, s-maxage=600, stale-while-revalidate=86400')
                self.send_header('X-Rendered', 'on-demand-author')
                self.end_headers()
                self.wfile.write(body)
                return
            except Exception as e:
                print('author render failed', lang, repr(e))
        loc = None   # old URLs Google still crawls (Search Console 404 report, 2026-11-26) → closest live page, never a 404
        if lang in LANGS and sub in ('null', 'undefined', 'nan'):   # broken links «/<lang>/<page>/null/» seen in logs (2026-12-10) → the page itself
            loc = (f'/{lang}' if lang != 'uk' else '') + f'/{aid}/'
        elif lang in LANGS and sub:
            if aid in build.A and sub in build.SM_KINDS:      # stock metric page that left the top list → the stock page
                loc = build.url(lang, aid)
            elif aid in SECTIONS:                             # article / converter / compare… not in this language → the section
                loc = build.url(lang, aid)
        elif lang in LANGS and aid in LEGACY:
            loc = build.url(lang, LEGACY[aid])
        if loc:
            fresh = aid in ('blog', 'news')
            self.send_response(302 if fresh else 301)
            self.send_header('Location', loc)
            self.send_header('CDN-Cache-Control', 'public, s-maxage=' + ('120' if fresh else '604800'))
            self.end_headers()
            return
        if lang in LANGS and 0 < len(aid) <= 80 and '/' not in aid and aid in build.A and not sub:   # ids can be non-Latin (Chinese memecoins)
            try:
                build.set_numfmt(lang)
                full = fresh_profile(lang, aid) if lang in build.GOOGLE_LANGS else True
                body = build.asset(aid, lang, ver(host)).encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Cache-Control', 'public, max-age=0, must-revalidate')
                # a Ukrainian page still waiting for its analysis is re-checked every 6 h (fewer function calls; analyses land ~hourly); with an analysis (or another language) it is cached a week
                self.send_header('CDN-Cache-Control', 'public, s-maxage=604800, stale-while-revalidate=604800' if full else 'public, s-maxage=21600, stale-while-revalidate=86400')
                self.send_header('X-Rendered', 'on-demand')
                self.end_headers()
                self.wfile.write(body)
                return
            except Exception as e:  # render bug → let the visitor reach the English page instead of an error
                print('render failed', lang, aid, repr(e))
                self.send_response(302)
                self.send_header('Location', build.url('en', aid))
                self.send_header('Cache-Control', 'no-store')
                self.end_headers()
                return
        _m = build.market['assets'].get(aid) if lang in LANGS else None
        if _m:   # dropped asset (owner 2026-11-23: no-exchange coins, stale, delisted) → its list page, never a 404
            hub = {v: k for k, v in build.HUBS.items()}.get(_m.get('cat'), 'crypto')
            self.send_response(301)
            self.send_header('Location', build.url(lang, hub))
            self.send_header('CDN-Cache-Control', 'public, s-maxage=604800')
            self.end_headers()
            return
        body = not_found(host)
        self.send_response(404)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('CDN-Cache-Control', 'public, s-maxage=3600')
        self.end_headers()
        self.wfile.write(body)

    def do_HEAD(self):
        self.do_GET()
