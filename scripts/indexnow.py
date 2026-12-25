#!/usr/bin/env python3
"""IndexNow ping (owner «так» 2026-12-25): tells Bing, Yandex and other IndexNow engines about new or changed
posts right after they are pushed, so they get crawled in hours instead of weeks. Google does not use IndexNow.

Usage: python scripts/indexnow.py <before_sha> <after_sha>   (feed.yml passes the push range)
       python scripts/indexnow.py --urls https://whatifstack.com/news/x/ ...
Never fails the workflow: network errors and rejections are printed and the script exits 0.
The key file https://whatifstack.com/<KEY>.txt is written by build.py (live after a deploy); until then the
engines answer 403 and nothing happens.
"""
import json
import os
import subprocess
import sys
import urllib.request

KEY = 'c09ba3ce8fdaef9cb04c95cec7606c79'   # same as INDEXNOW_KEY in scripts/build.py
SITE = 'https://whatifstack.com'
HOST = 'whatifstack.com'
DEFAULT = 'uk'   # Ukrainian pages live at the root, other languages under /<lang>/
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def page_url(path):
    """content/news/<lang>/<slug>.md → page URL; content/blog/… → /blog/; content/profiles/uk/<id>.md → /<id>/."""
    parts = path.split('/')
    if len(parts) != 4 or parts[0] != 'content' or not parts[3].endswith('.md'):
        return None
    kind, lang, slug = parts[1], parts[2], parts[3][:-3]
    pre = SITE + ('' if lang == DEFAULT else '/' + lang)
    if kind in ('news', 'blog'):
        return f'{pre}/{kind}/{slug}/'
    if kind == 'profiles':
        return f'{pre}/{slug}/'
    return None


def changed(before, after):
    zero = not before or set(before) == {'0'}
    paths = ['--', 'content/news', 'content/blog', 'content/profiles']
    r = None
    if not zero:
        r = subprocess.run(['git', 'diff', '--name-only', '--diff-filter=AM', before, after, *paths],
                           cwd=ROOT, capture_output=True, text=True)
    if r is None or r.returncode:   # first push of a branch, or the range is outside the shallow clone
        r = subprocess.run(['git', 'diff', '--name-only', '--diff-filter=AM', after + '~1', after, *paths],
                           cwd=ROOT, capture_output=True, text=True)
    out = r.stdout
    return [p for p in out.split() if os.path.exists(os.path.join(ROOT, p))]


def ping(urls):
    urls = list(dict.fromkeys(u for u in urls if u))[:10000]
    if not urls:
        print('indexnow: nothing to send')
        return
    body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': f'{SITE}/{KEY}.txt', 'urlList': urls}).encode()
    req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, method='POST',
                                 headers={'Content-Type': 'application/json; charset=utf-8'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f'indexnow: {r.status} for {len(urls)} URLs')
    except urllib.error.HTTPError as e:
        print(f'indexnow: HTTP {e.code} for {len(urls)} URLs (403 = key file not live yet)')
    except Exception as e:   # network trouble must never break the feed job
        print(f'indexnow: failed: {e}')
    for u in urls[:20]:
        print('  ', u)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--urls']:
        ping(a[1:])
    else:
        ping([page_url(p) for p in changed(a[0] if a else '', a[1] if len(a) > 1 else 'HEAD')])
