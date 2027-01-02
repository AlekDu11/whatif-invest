"""Generate the static whatif.invest site into ./dist/ (Vercel runs this on every deploy).

Input:  data/market.json (prices, from scripts/fetch_data.py), data/assets.json (curated list),
        scripts/i18n*.py (20 languages).
Output: per language — home, compare and asset pages; index.js, per-asset price files, sitemaps.
Only the Python standard library is used, so it runs in Vercel's build image as is.
Run: python3 scripts/build.py
"""
import calendar, hashlib, html, json, math, os, re as _re, shutil, sys, time
import urllib.parse as _up
from datetime import date, datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i18n import LANGS as TR, ORDER, FULL, DEFAULT  # noqa: E402
from i18n_t import T as TT  # noqa: E402
from i18n_e import E as EX  # noqa: E402
from i18n_hubfaq import HUB_FAQ  # noqa: E402
from i18n_n import N as NW, FOOT, SHARE, HOT
from i18n_s import S as SEA  # noqa: E402
from i18n_i import I as INF  # noqa: E402
from i18n_world import W as WA, WN, WD  # noqa: E402
from i18n_ctry import C as CTRY, MKTS, MKT_LANG, CCY_SIGN  # noqa: E402  # noqa: E402
from i18n_mem5 import MEM5, MOST  # noqa: E402  (memes: pick of the day + traffic light)
from i18n_mem4 import MEM4  # noqa: E402  (memes: Binance Web3 stages + security check)
from i18n_mem3 import MEM3  # noqa: E402  (memes hub: start here, honest numbers, 5 checks)
from i18n_learn import LRN, TRACKS, TRACK_ICON  # noqa: E402  («Learn» section)
from i18n_earn import EARN, ENAV, ALLST, WD as WDAY  # noqa: E402  (stocks today + earnings calendar)
from i18n_ctry3 import SUFFIX3  # noqa: E402  (Yahoo suffix -> market, currency, TradingView exchange)
from i18n_p import P as POLL, OPTS as POLL_OPTS  # noqa: E402
from i18n_ai import AI as AIS  # noqa: E402
from i18n_me import ME  # noqa: E402
from i18n_mem import MEM  # noqa: E402
from i18n_acc import ACC, ACC2  # noqa: E402
from i18n_tags import CATS, TG, VS, VS_PAIRS, EMB2, GL  # noqa: E402
from i18n_mem2 import MEM2  # noqa: E402
for _lg in MEM:
    MEM[_lg].update(MEM2.get(_lg, MEM2['en']))
from i18n_act import ACT  # noqa: E402
from i18n_prof import P as PROF_T  # noqa: E402
from i18n_pf import PF  # noqa: E402
from i18n_pf2 import PF2, TRK, STK2  # noqa: E402
from i18n_dep import DEP, MONTH as DEP_M, MONTH_T as DEP_MT  # noqa: E402
from i18n_bp import BP  # noqa: E402
from i18n_ai import AIC  # noqa: E402
from i18n_emb import EMB, EXT  # noqa: E402
from i18n_ic import IC  # noqa: E402
from i18n_calc2 import DV, AV, OV  # noqa: E402
from i18n_ap import AP  # noqa: E402
from i18n_home2 import HM  # noqa: E402
from i18n_ks import KS, SECT  # noqa: E402
from i18n_lcx import LCX  # noqa: E402
from i18n_trd import TRDW, TRD  # noqa: E402
from i18n_side import SIDE, ATHX, ATHN, ATHC  # noqa: E402
from i18n_memcx import MEMCX  # noqa: E402
from i18n_mco import MCO, MCO_LANGS, MCOA, MCOC  # noqa: E402
from i18n_fng import FNGP  # noqa: E402
from i18n_offer import OFFER_TGW  # noqa: E402
from i18n_lc import LC, LC_CT  # noqa: E402
from i18n_mem6 import MEM6  # noqa: E402
from i18n_mem7 import MEM7  # noqa: E402
from i18n_tour import TOUR  # noqa: E402  (first-visit onboarding tour, owner 2026-11-23)
from i18n_lcw import LCW  # noqa: E402
from i18n_xc import XC  # noqa: E402
from i18n_cv import CV, CV_CCY  # noqa: E402
from i18n_fb import FB  # noqa: E402
from i18n_sup import SUP  # noqa: E402
from i18n_scn import SCN  # noqa: E402
from i18n_sm import SM, SM_LANGS, SM_KINDS  # noqa: E402
from i18n_al import AL  # noqa: E402
from i18n_nl import NL  # noqa: E402
from i18n_tgj import TGJ  # noqa: E402
from i18n_my import MY, BR  # noqa: E402
from i18n_ch import CH  # noqa: E402
from i18n_inv import INV, INV2, INV_BIO  # noqa: E402
from i18n_holders import HOLD, HOLD2  # noqa: E402  (big crypto holders on /investors/, owner 2026-11-23)
from i18n_mkt import MKT, LEAD as MLEAD, FG as MFG, CALC as MCALC  # noqa: E402
from i18n_st import ST as STX  # noqa: E402
from i18n_xc2 import XC2  # noqa: E402
from i18n_bonus import BON, BON_LANGS, BONX  # noqa: E402
from i18n_tax import TAX  # noqa: E402
from i18n_ua import UA_LANGS, UA_ASOF, OB, OBI, OBT, UA_SRC, BUYG, BUYG_SRC, OVP, OB_GO, INZ  # noqa: E402
from i18n_bpd import BPD, IDEA as BP_IDEA  # noqa: E402
from i18n_cmd import CMD, NAMES as CMD_NAMES, NOTE as CMD_NOTE, AB as AUTO_AB, CH as OWN_CH, CH2 as OWN_CH2  # noqa: E402
SOCIAL = [('Telegram', 'https://t.me/WhatIfStack'), ('X (Twitter)', 'https://x.com/WhatIfStack'), ('Bluesky', 'https://bsky.app/profile/whatifstack.bsky.social'),
          ('YouTube', 'https://www.youtube.com/@whatifstack'), ('Medium', 'https://medium.com/@whatifstack'), ('Pinterest', 'https://www.pinterest.com/whatifstack/')]   # owner 2026-11-20: Instagram + Teletype blocked, only the main networks; # no GitHub link on the site (owner, 2026-11-19)
# Founder / responsible editor (owner 2026-12-15: «можна і мене під справжнім імʼям і псевдонімом»). Only verified facts (TradingView profile checked
# 2026-12-15: joined Jun 2019, 344 ideas, 10 scripts, 4.2K followers; links from copy.mytimebox.app). Texts are AI-assisted — the byline says so.
AUTHOR = {'id': 'aleksdu', 'nick': 'AleksDU',
          'name': {'uk': 'Олександр Валідуда', 'ru': 'Александр Валидуда', 'en': 'Oleksandr Validuda'},
          'role': {'uk': 'засновник і відповідальний редактор WhatIfStack', 'ru': 'основатель и ответственный редактор WhatIfStack', 'en': 'founder and responsible editor of WhatIfStack'},
          'links': [('TradingView', 'https://www.tradingview.com/u/AleksDU/'), ('YouTube', 'https://www.youtube.com/@Aleks_Du'),
                    ('Telegram', 'https://t.me/AleksDuAdmin'), ('Binance Square', 'https://www.binance.com/en/square/profile/chowtrade'),
                    ('Binance Copy Trading', 'https://www.binance.com/en/copy-trading/lead-details/4974307081469916928'), ('Copy trading strategy', 'https://copy.mytimebox.app/')],
          'bio': {
            'uk': ['Олександр Валідуда (AleksDU) — трейдер і автор ринкової аналітики, засновник WhatIfStack. З 2019 року публікує на TradingView ідеї та власні скрипти-індикатори (понад 340 ідей і 10 скриптів, понад 4 тисячі підписників), веде YouTube і Telegram-канали про трейдинг.',
                   'Як провідний трейдер веде публічний портфель копітрейдингу на Binance — його результати видно на сторінці портфеля.',
                   'Зараз досліджує, як штучний інтелект змінює фінанси. WhatIfStack він створює разом із ШІ (Claude Code від Anthropic), щоб пояснювати ринки простою мовою на реальних цифрах і з часом додавати нові інструменти.',
                   'Як створюються тексти: статті, новини й аналізи готуються з допомогою ШІ за редакційною політикою сайту. Кожен факт має джерело в кінці тексту, ціни й показники беруться з відкритих даних і оновлюються автоматично. Автоматичний аналіз налаштував і контролює Олександр (AleksDU): він відповідає за сайт і його правила. Ми не даємо порад купувати чи продавати.'],
            'ru': ['Александр Валидуда (AleksDU) — трейдер и автор рыночной аналитики, основатель WhatIfStack. С 2019 года публикует на TradingView идеи и собственные скрипты-индикаторы (более 340 идей и 10 скриптов, более 4 тысяч подписчиков), ведёт YouTube и Telegram-каналы о трейдинге.',
                   'Как ведущий трейдер ведёт публичный портфель копитрейдинга на Binance — его результаты видны на странице портфеля.',
                   'Сейчас изучает, как искусственный интеллект меняет финансы. WhatIfStack он создаёт вместе с ИИ (Claude Code от Anthropic), чтобы объяснять рынки простым языком на реальных цифрах.',
                   'Как создаются тексты: статьи, новости и аналитика готовятся с помощью ИИ по редакционной политике сайта. У каждого факта есть источник в конце текста, цены и показатели берутся из открытых данных и обновляются автоматически. Мы не даём советов покупать или продавать.'],
            'en': ['Oleksandr Validuda (AleksDU) is a trader, market analyst and the founder of WhatIfStack. Since 2019 he has published trading ideas and his own indicator scripts on TradingView (more than 340 ideas and 10 scripts, over 4,000 followers) and runs YouTube and Telegram channels about trading.',
                   'As a lead trader he runs a public copy-trading portfolio on Binance, where its results can be checked.',
                   'He now explores how artificial intelligence is changing finance. He builds WhatIfStack together with AI (Claude Code by Anthropic) to explain markets in plain language with real numbers.',
                   'How our texts are made: articles, news and analyses are prepared with the help of AI under the site\'s editorial policy. Every fact has a source at the end of the text; prices and figures come from open data and update automatically. Oleksandr (AleksDU) set up and oversees this automated analysis and is responsible for the site and its rules. We never give buy or sell advice.']}}
def author_update(d):
    """data/author.json (owner 2026-12-15: bio edits go live without a deploy) overrides name/role/links/bio."""
    for k in ('name', 'role', 'bio'):
        if isinstance(d.get(k), dict):
            AUTHOR[k].update(d[k])
    if isinstance(d.get('links'), list) and d['links']:
        AUTHOR['links'] = [tuple(x[:2]) for x in d['links']]
    for k in ('social', 'photo', 'avatar'):   # 2026-12-18: photo + social widgets (owner: «віджети на соцмережі, а не просто написи»)
        if d.get(k):
            AUTHOR[k] = d[k]


# brand icons for the author's social widgets (simple single-colour marks)
SOC_IC = {
    'tg': ('#229ED9', '<path d="M21.5 4.3 2.9 11.5c-1.2.5-1.2 1.2-.2 1.5l4.8 1.5 1.8 5.6c.2.6.4.8.9.8.4 0 .6-.2.9-.5l2.3-2.2 4.7 3.5c.9.5 1.5.2 1.7-.8l3.1-14.6c.3-1.3-.5-1.9-1.4-1.5ZM9 14.2l9.4-5.9c.4-.3.8-.1.5.2l-7.6 6.9-.3 3.2L9 14.2Z" fill="#fff"/>'),
    'ig': ('linear-gradient(45deg,#f9a73d,#e1306c 50%,#8a3ab9)', '<rect x="4" y="4" width="16" height="16" rx="5" fill="none" stroke="#fff" stroke-width="2"/><circle cx="12" cy="12" r="3.6" fill="none" stroke="#fff" stroke-width="2"/><circle cx="16.9" cy="7.2" r="1.2" fill="#fff"/>'),
    'yt': ('#FF0000', '<path d="M9.5 8.3v7.4L16 12z" fill="#fff"/>'),
    'bn': ('#F0B90B', '<path d="m12 4 2.3 2.3-2.3 2.3-2.3-2.3L12 4Zm-4.2 4.2 2.3 2.3-2.3 2.3-2.3-2.3 2.3-2.3Zm8.4 0 2.3 2.3-2.3 2.3-2.3-2.3 2.3-2.3ZM12 12.4l2.3 2.3-2.3 2.3-2.3-2.3 2.3-2.3Zm0-4.2 2.3 2.3L12 12.8l-2.3-2.3L12 8.2Zm0 8.4 2.3 2.3L12 21.2l-2.3-2.3 2.3-2.3Z" fill="#181A20"/>'),
    'tv': ('#131722', '<path d="M3.5 7.5h7v2.6H8.4V17H5.6v-6.9H3.5V7.5Zm11.3 0h3.1l-3.6 9.5h-2.9l1.4-3.6-2.4-5.9h3l1.3 3.4 1.1-3.4Z" fill="#fff"/><circle cx="12.3" cy="9.3" r="1.6" fill="#fff"/>'),
    'x': ('#000', '<path d="M5 4h4.3l3.3 4.6L16.4 4H19l-5.2 6.1L19.6 20h-4.3l-3.6-5.1L7.3 20H4.7l5.7-6.6L5 4Z" fill="#fff"/>'),
}


def author_social(lang, compact=False):
    """Social widgets (icon + name + short line) like on the owner's site; «main» = the dark «message me» tile."""
    items = AUTHOR.get('social') or []
    if not items:
        return ''
    l = lang if lang in ('uk', 'ru', 'en') else 'en'
    out = []
    for it in items:
        bg, ic = SOC_IC.get(it.get('k'), SOC_IC['tg'])
        T = lambda f: (it.get(f) or {}).get(l) or (it.get(f) or {}).get('en') or ''
        out.append(f'<a class="soc{" main" if it.get("main") else ""}" href="{esc(it["u"])}" target="_blank" rel="me noopener">'
                   f'<span class="socic" style="background:{bg}"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">{ic}</svg></span>'
                   f'<span><b>{esc(T("t"))}</b><small>{esc(T("s"))}</small></span></a>')
    return f'<div class="socg{" sm" if compact else ""}">' + ''.join(out) + '</div>'


def _noemo(v):
    """Menu labels without leading emoji/flags (owner 2026-12-18: some items had icons, some not, 🇺🇦 showed as «UA» on Windows)."""
    v = str(v)
    return v if v.startswith('<') else (_re.sub(r'^[^\w(«"<]+', '', v).strip() or v)


def author_av(lang, cls='auav', big=False):
    ph = AUTHOR.get('photo' if big else 'avatar')
    if ph and os.path.exists(os.path.join(ROOT, 'src', ph.replace('/assets/', '', 1))):
        return f'<a class="{cls} ph" href="{author_url(lang)}" aria-hidden="true" tabindex="-1"><img src="{ph}" alt="" width="{96 if big else 60}" height="{96 if big else 60}" loading="lazy"></a>'
    return f'<a class="{cls}" href="{author_url(lang)}" aria-hidden="true" tabindex="-1">AD</a>'


AUTHOR_L = {'uk': ('Автоматичний аналіз', 'Відповідальний редактор'), 'ru': ('Автоматический анализ', 'Ответственный редактор'),
            'en': ('Automated analysis', 'Responsible editor')}   # owner 2026-12-15: «просто Відповідальний редактор AleksDU, налаштував автоматичний аналіз»


def author_url(lang):
    return url(lang if lang in ('uk', 'en') else 'en', 'author/' + AUTHOR['id'])


def author_byline(lang):
    """Visible byline under every article / news brief / analysis (E-E-A-T for finance pages, 2026-12-15)."""
    l = lang if lang in AUTHOR_L else 'en'
    ai, ed = AUTHOR_L[l]
    return (f'<span class="aby">{esc(ai)} · {esc(ed)}: <a href="{author_url(lang)}" rel="author">{AUTHOR["nick"]}</a></span>')


def author_ld(lang):
    l = lang if lang in AUTHOR['name'] else 'en'
    return {"@type": "Person", "name": AUTHOR['name'][l], "alternateName": AUTHOR['nick'], "url": SITE + author_url(lang), "sameAs": [u for _, u in AUTHOR['links']],
            "jobTitle": AUTHOR['role'][l]}


# article layout strings (owner 2026-12-17: «приховуй джерела, підпис автора, зручніше оформлення статей»): by, toc, sources, min read, about the author
ARTX = {'uk': ('Автор', 'Зміст', 'Джерела', 'хв читання', 'Про автора'), 'en': ('Author', 'Contents', 'Sources', 'min read', 'About the author'),
        'es': ('Autor', 'Contenido', 'Fuentes', 'min de lectura', 'Sobre el autor'), 'pt': ('Autor', 'Conteúdo', 'Fontes', 'min de leitura', 'Sobre o autor'),
        'de': ('Autor', 'Inhalt', 'Quellen', 'Min. Lesezeit', 'Über den Autor'), 'fr': ('Auteur', 'Sommaire', 'Sources', 'min de lecture', "À propos de l'auteur"),
        'it': ('Autore', 'Indice', 'Fonti', 'min di lettura', "Sull'autore"), 'pl': ('Autor', 'Spis treści', 'Źródła', 'min czytania', 'O autorze'),
        'tr': ('Yazar', 'İçindekiler', 'Kaynaklar', 'dk okuma', 'Yazar hakkında'), 'nl': ('Auteur', 'Inhoud', 'Bronnen', 'min lezen', 'Over de auteur'),
        'ru': ('Автор', 'Содержание', 'Источники', 'мин чтения', 'Об авторе'), 'id': ('Penulis', 'Daftar isi', 'Sumber', 'mnt baca', 'Tentang penulis'),
        'vi': ('Tác giả', 'Mục lục', 'Nguồn', 'phút đọc', 'Về tác giả'), 'th': ('ผู้เขียน', 'สารบัญ', 'แหล่งที่มา', 'นาทีในการอ่าน', 'เกี่ยวกับผู้เขียน'),
        'hi': ('लेखक', 'विषय-सूची', 'स्रोत', 'मिनट पढ़ने का समय', 'लेखक के बारे में'), 'ja': ('著者', '目次', '出典', '分で読めます', '著者について'),
        'ko': ('작성자', '목차', '출처', '분 읽기', '작성자 소개'), 'zh': ('作者', '目录', '来源', '分钟阅读', '关于作者'),
        'ar': ('الكاتب', 'المحتويات', 'المصادر', 'دقائق للقراءة', 'عن الكاتب'), 'fil': ('May-akda', 'Nilalaman', 'Mga pinagmulan', 'minutong basa', 'Tungkol sa may-akda')}
_SRC_WORDS = {'джерела', 'источники', 'sources', 'fuentes', 'fontes', 'quellen', 'fonti', 'źródła', 'kaynaklar', 'bronnen', 'sumber', 'nguồn', 'แหล่งที่มา',
              'स्रोत', '出典', '출처', '来源', 'المصادر', 'mga pinagmulan', 'джерела даних', 'источники данных', 'data sources'}


_CL_RE = _re.compile(r'\bClaude\b(?!\s+(?:Shannon|Monet|Debussy|Lévi|Levi|Chabrol|Lelouch|Makélélé|Puel))')


def claude_ref(h):
    """Owner 2026-12-21: the first mention of Claude in an article/news text links to our referral (/go/claude, rel=sponsored).
    Only plain text outside links, headings and code; one link per post."""
    out, depth, done = [], 0, False
    for part in _re.split(r'(<[^>]+>)', h):
        if part.startswith('<'):
            tg = _re.match(r'</?\s*([a-zA-Z0-9]+)', part)
            nm_ = tg.group(1).lower() if tg else ''
            if nm_ in ('a', 'h1', 'h2', 'h3', 'h4', 'code', 'pre', 'summary', 'figcaption'):
                depth += -1 if part.startswith('</') else (0 if part.endswith('/>') else 1)
            out.append(part)
        elif not done and depth <= 0 and _CL_RE.search(part):
            part = _CL_RE.sub('<a href="/go/claude?from=article" target="_blank" rel="sponsored noopener">Claude</a>', part, count=1)
            done = True
            out.append(part)
        else:
            out.append(part)
    return ''.join(out)


def fold_sources(h, lang):
    """«## Sources» + its list → a closed <details> (long source lists were hard to read; links stay in the HTML for search engines)."""
    h = claude_ref(h)
    def rep(m):
        n = m.group(2).count('<li>')
        return f'<details class="srcs"><summary>{m.group(1)} <span class="muted">({n})</span></summary>{m.group(2)}</details>'
    return _re.sub(r'<h2>([^<]{2,40})</h2>\s*(<ul>.*?</ul>)', lambda m: rep(m) if m.group(1).strip().lower() in _SRC_WORDS else m.group(0), h, flags=_re.S)


def ed_line(lang):
    """Small editor line at the very end of an article / news brief (owner 2026-12-21: no author card, only «responsible editor» + our e-mail)."""
    l = lang if lang in AUTHOR_L else 'en'
    return (f'<p class="edline muted">{esc(AUTHOR_L[l][1])}: {AUTHOR["nick"]} · <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>'
            f' · <a href="{pol_url(lang)}">{esc(ACT[lang]["pol"])}</a></p>')


def read_time(lang, text):
    return f'<div class="readt muted">⏱ {read_min(text)} {esc(ARTX.get(lang, ARTX["en"])[3])}</div>'


def read_min(text):
    return max(1, round(len(_re.findall(r'\w+', text)) / 200))


def author_card(lang, top=True, mins=None):
    """Byline card with the author's initials avatar, name → author page, role (and reading time on top)."""
    l = lang if lang in AUTHOR['name'] else 'en'
    t = ARTX.get(lang, ARTX['en'])
    av = author_av(lang)
    nm_ = f'<a href="{author_url(lang)}" rel="author"><b>{esc(AUTHOR["name"][l])}</b></a> <span class="muted">({AUTHOR["nick"]})</span>'
    if top:
        return f'<div class="aucard">{av}<div><small class="muted">{esc(t[0])}</small><div>{nm_}</div><small class="muted">{esc(AUTHOR["role"][l])}' + (f' · ⏱ {mins} {esc(t[3])}' if mins else '') + '</small></div></div>'
    bio = AUTHOR.get('bio', {}).get(lang if lang in AUTHOR.get('bio', {}) else 'en') or []
    bio = bio[0] if isinstance(bio, list) and bio else (bio if isinstance(bio, str) else '')
    links = author_social(lang, compact=True) or ('<div class="aul">' + ' '.join(f'<a class="chip" href="{esc(u)}" target="_blank" rel="noopener me">{esc(n)}</a>' for n, u in AUTHOR['links'][:4]) + '</div>')
    return (f'<section class="aucard aubox">{av}<div><small class="muted">{esc(t[4])}</small><div>{nm_}</div><small class="muted">{esc(AUTHOR["role"][l])}</small>'
            + (f'<p>{esc(bio)}</p>' if bio else '') + f'{links}</div></section>')


CONTACT_EMAIL = 'support@whatifstack.com'   # public contact address shown under 'Follow us' (set when the owner confirms which mailbox)   # [(label, url)], e.g. ('Telegram', 'https://t.me/WhatIfStack'); the 'Follow us' column appears when filled
from i18n_h import H as HB, PRICES as HPRICE, SCEN as HSCEN, UNITS as HUNITS, CONV as HCONV  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if os.path.exists(os.path.join(ROOT, 'data', 'author.json')):
    author_update(json.load(open(os.path.join(ROOT, 'data', 'author.json'), encoding='utf-8')))
DIST = os.path.join(ROOT, 'dist')
OUT = DIST
BASE = ''
SITE = 'https://whatifstack.com'
BRAND = 'WhatIfStack'
AMOUNT = 10
TOP_N = 300            # 2026-11-21: 1000 → 300 (smaller deploys; the rest is rendered on demand by api/page.py).
# asset pages in languages outside FULL — step 1 towards every asset in every language (1 deploy/day frees storage); next steps after checking Vercel Deployment Storage

market = json.load(open(os.path.join(ROOT, 'data/market.json'), encoding='utf-8'))
pinned = json.load(open(os.path.join(ROOT, 'data/assets.json'), encoding='utf-8'))
UPDATED = market['updated']
OG_LANGS = {f[:-4] for f in os.listdir(os.path.join(ROOT, 'src', 'og')) if f.endswith('.jpg')} if os.path.isdir(os.path.join(ROOT, 'src', 'og')) else set()
END = UPDATED[:7]
END_DAY = int(UPDATED[8:10])
PIN_ORDER = {a['id']: k for k, a in enumerate(pinned)}
RESERVED = set(ORDER) | {'assets', 'blog', 'compare', 'crypto', 'stocks', 'etfs', 'metals', 'converter', 'calendar', 'heatmap', 'news', 'bubbles', 'screener', 'habits', 'millionaire', 'compound-interest', 'inflation', 'ath', 'bitcoin-halving', 'exchanges', 'ai', 'me', 'memes', 'stocks-ukraine', 'stocks-poland', 'stocks-germany', 'world-assets', 'guide', 'commodities', 'widgets', 'embed', 'dividends', 'average-price', 'ovdp', 'largest-companies', 'crypto-exchanges', 'partners', 'buy-stocks-ukraine', 'calculators', 'investors', 'watchlist', 'read', 'deposits-ukraine', 'bonuses', 'taxes', 'trading', 'market-cap-of', 'fear-and-greed', 'scenarios'}
RESERVED |= {v[0] for v in MKTS.values()} | {'learn', 'earnings-calendar', 'world-assets', 'activities', 'editorial-policy', 'about', 'author', 'portfolios', 'privacy', 'terms', 'categories'}
# asset ids that clash with a language folder or a section get a suffix (ko -> ko-stock, fil -> fil-crypto)
_END_I0 = (lambda s: int(s[:4]) * 12 + int(s[5:7]) - 1)(market['updated'][:7])
# owner 2026-11-23 quality filter: crypto only if it trades on an exchange we read (Binance/Gate/MEXC/OKX/Kraken/Yahoo);
# CoinGecko-only coins (src cg-spot / coingecko: no exchange, no chart) are dropped → redirect stubs to /crypto/, DEX tokens live on /memes/
NOEX_SRC = ('cg-spot', 'coingecko')
# owner 2026-12-04 «only clear, quality coins — remove wrappers and inactive coins, keep real projects of any size»:
#  - wrappers: tokenized funds/stocks/metals (Ondo «… Portfolio», xStocks, Robinhood tokens) and fiat stablecoins (stablecoins live as st-* in mkt.json)
#  - inactive: under $25k traded in 24 h on all exchanges (CoinGecko)
#  - wrong identity: the exchange price × supply is far from CoinGecko's market cap → the ticker belongs to another coin there, or the pair is
#    delisted/stale (ONE, XAI, AI, ANT, WAVES…). fetch_data.py now checks this before picking an exchange; until then such pages are dropped.
_CI0 = json.load(open(os.path.join(ROOT, 'data/coininfo.json'))) if os.path.exists(os.path.join(ROOT, 'data/coininfo.json')) else {}
WRAP_CATS = {'Ondo Tokenized Assets', 'Tokenized Stocks', 'Tokenized Pre-IPO Stocks', 'PreStocks Ecosystem', 'Four.Meme Tokenized Stocks (4Stock)',
             'Robinhood Chain Stocks Ecosystem', 'Tokenized Gold', 'Tokenized Uranium', 'Tokenized Treasury Bills (T-Bills)', 'Tokenized Treasury Bonds (T-Bonds)',
             'Tokenized Exchange-Traded Funds (ETFs)', 'Stablecoins', 'EUR Stablecoin', 'GBP Stablecoin', 'Fiat-backed Stablecoin'}
_WRAP_RX = _re.compile(r'Ondo .*(Portfolio|Powered by)|Robinhood Token|xStock|Tokeni[sz]ed ', _re.I)
_PINNED_IDS = {a['id'] for a in pinned}


def crypto_drop(aid, a):
    """why a crypto asset is not shown (None = shown)."""
    if a.get('cat') != 'crypto' or aid in _PINNED_IDS:
        return None
    if a.get('src') in NOEX_SRC:
        return 'noex'
    if set((_CI0.get(a.get('cgid') or '') or {}).get('cat') or []) & WRAP_CATS or _WRAP_RX.search((a.get('name') or {}).get('en', '') if isinstance(a.get('name'), dict) else str(a.get('name'))):
        return 'wrapper'
    if (a.get('vol') or 0) < 25e3:
        return 'inactive'
    if a.get('mcap') and a.get('circ') and a.get('price'):
        r = a['price'] * a['circ'] / a['mcap']
        if not 0.6 < r < 1.67:
            return 'identity'
    return None


# the same stock added twice with the same Yahoo symbol (owner 2026-12-17: «два Shopify»): the copy is dropped and its URL
# redirects to the kept page (redirect stubs below). Different listings of one company (SHOP on NYSE + SHOP.TO) stay, labelled by exchange.
DUP_STOCK = {'rkt-etf': 'rkt', 'sn-etf': 'sn', 'bb-etf': 'bb', '11-bit-studios': '11b', 'g-it': 'g', 'alpha-gr': 'alpha', 'mft-nz': 'mft'}
# delisted or stale series (last price older than a month) are dropped: "today" numbers would be false
A = {(f"{aid}-{a['cat']}" if aid in RESERVED else aid): a for aid, a in market['assets'].items()
     if a.get('p') and (lambda s: int(s[:4]) * 12 + int(s[5:7]) - 1)(a['end']) >= _END_I0 - 1
     and not crypto_drop(aid, a) and aid not in DUP_STOCK}
_tkc = {}
for _a in A.values():
    if _a.get('cat') == 'stock' and _a.get('yahoo'):
        _tkc.setdefault(_a.get('tk'), set()).add(_a['yahoo'])
_DUAL = {t: 1 for t, v in _tkc.items() if len(v) > 1}
XCH_LABEL = {'': 'US', 'TO': 'TSX', 'DE': 'XETRA', 'L': 'LSE', 'MC': 'BME', 'AS': 'Euronext', 'PA': 'Euronext', 'MI': 'Borsa Italiana', 'SW': 'SIX',
             'HK': 'HKEX', 'T': 'Tokyo', 'AX': 'ASX', 'NS': 'NSE', 'KS': 'KRX', 'SA': 'B3', 'ST': 'Nasdaq Stockholm', 'CO': 'Copenhagen', 'OL': 'Oslo',
             'HE': 'Helsinki', 'WA': 'GPW', 'BR': 'Euronext', 'VI': 'Vienna', 'IR': 'Euronext Dublin', 'NZ': 'NZX', 'ME': 'MOEX', 'IS': 'Borsa Istanbul'}
# Yahoo quotes grains, softs and livestock futures in US cents (595 = $5.95 a bushel): show them in dollars
CENT_FUT = {'ZW=F', 'ZC=F', 'ZS=F', 'ZL=F', 'ZO=F', 'SB=F', 'KC=F', 'CT=F', 'OJ=F', 'LE=F', 'HE=F', 'KE=F', 'GF=F'}
for _a in A.values():
    if _a.get('yahoo') in CENT_FUT:
        _a['p'] = [float(f'{x / 100:.6g}') for x in _a['p']]
        for _f in ('price', 'lp', 'ath', 'atl'):
            if isinstance(_a.get(_f), (int, float)):
                _a[_f] = float(f'{_a[_f] / 100:.6g}')
# index funds are shown as what they are: an ETF that tracks the index (its price is the fund's, not the index level)
for _k, _n in (('spy', 'S&P 500 ETF'), ('qqq', 'Nasdaq-100 ETF'), ('dia', 'Dow Jones ETF'), ('iwm', 'Russell 2000 ETF')):
    if _k in A:
        A[_k]['name'] = {'en': _n, 'uk': _n}
for _k, _a in A.items():
    _a['_id'] = _k
    if _a.get('cat') == 'stock' and not _a.get('mkt') and not any(c in (_a.get('yahoo') or '') for c in '.:'):
        _a['mkt'] = 'us'   # US-listed stocks -> /stocks-usa/
_SPF = os.path.join(ROOT, 'data/logo-sprite.json')
SPRITE = json.load(open(_SPF)) if os.path.exists(_SPF) and os.path.exists(os.path.join(ROOT, 'data/logo-sprite.webp')) else {'ids': {}}
SPRITE_CSS = ''
if SPRITE['ids']:
    _sv = hashlib.md5(open(os.path.join(ROOT, 'data/logo-sprite.webp'), 'rb').read()).hexdigest()[:8]
    SPRITE_CSS = (f'<style>.ic.sp{{background-image:url(/assets/logo-sprite.webp?v={_sv});background-size:{SPRITE["cols"] * 100}% {SPRITE["rows"] * 100}%;'
                  f'background-repeat:no-repeat;background-color:transparent}}</style>')
_gp = os.path.join(ROOT, 'data/global.json')
G = json.load(open(_gp, encoding='utf-8')) if os.path.exists(_gp) else {}
_fp = os.path.join(ROOT, 'data/fx.json')
FX = json.load(open(_fp, encoding='utf-8')) if os.path.exists(_fp) else {'rates': {}}
_cp = os.path.join(ROOT, 'data/cpi.json')
CPI = json.load(open(_cp, encoding='utf-8')) if os.path.exists(_cp) else {'c': {}}
TV_LOC = {'en': 'en', 'uk': 'uk', 'ru': 'ru', 'es': 'es', 'pt': 'br', 'de': 'de_DE', 'fr': 'fr', 'it': 'it', 'pl': 'pl', 'tr': 'tr',
          'nl': 'nl_NL', 'id': 'id', 'vi': 'vi_VN', 'th': 'th_TH', 'hi': 'in', 'ja': 'ja', 'ko': 'kr', 'zh': 'zh_CN', 'ar': 'ar_AE', 'fil': 'en'}


FUT_EX = {'COMEX': ('GC', 'SI', 'HG', 'ALI'), 'NYMEX': ('PL', 'PA', 'CL', 'NG', 'HO', 'RB'), 'CBOT': ('ZW', 'ZC', 'ZS', 'ZL', 'ZO', 'ZR'),
          'ICEUS': ('SB', 'KC', 'CC', 'CT', 'OJ'), 'CME': ('LE', 'HE'), 'ICEEUR': ('BZ',)}


FUT_TV = {'PL=F': 'OANDA:XPTUSD', 'PA=F': 'OANDA:XPDUSD', 'HG=F': 'OANDA:XCUUSD', 'ZW=F': 'OANDA:WHEATUSD', 'ZC=F': 'OANDA:CORNUSD',
          'ZS=F': 'OANDA:SOYBNUSD', 'SB=F': 'OANDA:SUGARUSD', 'NG=F': 'OANDA:NATGASUSD', 'CL=F': 'OANDA:WTICOUSD', 'BZ=F': 'OANDA:BCOUSD'}

# Exchanges whose charts TradingView does not allow in free embeds (they fall back to AAPL) -> our own chart
TV_NOCHART = ('CG:', 'LSE:', 'BIST:', 'TSE:', 'KRX:', 'HKEX:', 'TWSE:', 'SET:', 'HOSE:', 'TADAWUL:', 'BMV:',
              'SGX:', 'JSE:', 'MYX:', 'NZX:', 'BCS:')   # 2026-11-22: checked one by one in the widget («only available on TradingView»)
# data/tv_ok.json (scripts/tv_check.py, daily): {symbol: [1|0, date]} from TradingView's symbol search. A symbol TradingView does
# not know would show Apple in the widget → our own chart instead. Crypto on smaller exchanges must be confirmed first.
_tvp = os.path.join(ROOT, 'data', 'tv_ok.json')
TV_OK = json.load(open(_tvp)) if os.path.exists(_tvp) else {}


def tv_embeddable(sym):
    if not sym or sym.startswith(TV_NOCHART) or sym.startswith('GT:'):
        return False
    v = TV_OK.get(sym)
    if v is not None:
        return bool(v[0])
    return not sym.startswith(('GATEIO:', 'MEXC:', 'HTX:', 'BINGX:', 'KUCOIN:', 'BITGET:', 'KRAKEN:', 'BYBIT:', 'OKX:'))   # unconfirmed small-exchange pair → own chart


def tv_symbol(a):
    if a['cat'] == 'crypto':
        if a.get('src') in ('kraken', 'yahoo-cc'):   # delisted from Binance (Monero...): Kraken's USD pair
            return f"KRAKEN:{a['tk']}USD"
        if a.get('src') in ('coingecko', 'cg-spot'):   # not on our main exchanges: the exchange/DEX pool found by fetch_coin_venues.py
            v = VENUES.get(a.get('cgid') or '') or {}
            if v.get('x') in TV_EX:
                return f"{TV_EX[v['x']]}:{a['tk']}USDT"
            if v.get('dex'):
                return 'GT:' + '/'.join(v['dex'])
            return 'CG:' + (a.get('cgid') or a['tk'].lower())   # nothing found yet → own chart until the next check
        ex = {'gate': 'GATEIO', 'mexc': 'MEXC', 'okx': 'OKX', 'bybit': 'BYBIT'}.get(a.get('src'), 'BINANCE')
        return f"{ex}:{a['tk']}USDT"
    if a['cat'] == 'metal' and a['tk'] in ('XAU', 'XAG'):
        return 'OANDA:XAUUSD' if a['tk'] == 'XAU' else 'OANDA:XAGUSD'
    if (a.get('yahoo') or '').endswith('=F'):   # exchange futures are not allowed in free embeds -> OANDA CFD or no widget
        return FUT_TV.get(a['yahoo'])
    y = a.get('yahoo') or ''
    if y.startswith('MOEX:'):
        return y
    for suf, ex in (('.WA', 'GPW'), ('.DE', 'XETR'), ('.L', 'LSE'), ('.PA', 'EURONEXT'), ('.AS', 'EURONEXT'), ('.MC', 'BME'), ('.MI', 'MIL'),
                    ('.IS', 'BIST'), ('.T', 'TSE'), ('.KS', 'KRX'), ('.NS', 'BSE'), ('.SA', 'BMFBOVESPA'), ('.HK', 'HKEX'), ('.SS', 'SSE'),
                    ('.SZ', 'SZSE'), ('.TW', 'TWSE'), ('.JK', 'IDX'), ('.BK', 'SET'), ('.PS', 'PSE'), ('.VN', 'HOSE'), ('.SR', 'TADAWUL'),
                    ('.SW', 'SIX'), ('.TO', 'TSX'), ('.AX', 'ASX'), ('.MX', 'BMV')) + tuple((k, v[2]) for k, v in SUFFIX3.items()):
        if y.endswith(suf):
            t = y[:-len(suf)]
            if ex in ('OMXSTO', 'OMXCOP', 'OMXHEX', 'OSL'):   # Nordic share classes: TradingView writes VOLV_B, not VOLV.B
                return f"{ex}:{t.replace('-', '_').replace('.', '_')}"
            return f"{ex}:{t.lstrip('0') if suf == '.HK' else t.replace('-', '.')}"
    return a['tk'].replace('-', '.')


def nm(a, lang):
    n = a['name']
    if a['tk'] in ('XAU', 'XAG') and a.get('cat') == 'metal':
        return TR[lang]['gold' if a['tk'] == 'XAU' else 'silver']
    if not isinstance(n, dict):
        return n
    return n.get(lang) or n.get('en') or a['tk']


def order_key(item):
    aid, a = item
    if aid in PIN_ORDER:
        return (0, PIN_ORDER[aid], '')
    if a['cat'] == 'crypto':
        return (1, a.get('rank') or 9999, a['tk'])
    if a['cat'] in ('etf', 'metal', 'cmd'):
        return (2, 0, a['tk'])
    return (3, 0, nm(a, 'en').lower())


ORDERED = [aid for aid, _ in sorted(A.items(), key=order_key)]
# Home-table default order: what people look for first, mixed across classes; niche commodities later
_HOME_FIRST = ['btc', 'eth', 'spy', 'gold', 'nvda', 'aapl', 'msft', 'qqq', 'googl', 'amzn', 'meta', 'tsla', 'sol', 'xrp', 'bnb', 'silver', 'avgo',
               'tsm', 'vt', 'doge', 'jpm', 'v', 'lly', 'wmt', 'ada', 'trx', 'pltr', 'amd', 'nflx', 'orcl', 'schd', 'link', 'ko', 'ton', 'vti', 'smh', 'wti',
               'ltc', 'dot', 'brent', 'platinum', 'copper']
_hf = [i for i in _HOME_FIRST if i in A]
_niche = [i for i in ORDERED if i not in _hf and A[i]['cat'] in ('cmd', 'metal')]
_rest = [i for i in ORDERED if i not in _hf and i not in _niche]
HOME_ORDER = _hf + _rest[:150] + _niche + _rest[150:]
HOME_POS = {aid: k for k, aid in enumerate(HOME_ORDER)}
ORD = {aid: k for k, aid in enumerate(ORDERED)}
TOP = set(ORDERED[:TOP_N])


HUBS = {'crypto': 'crypto', 'stocks': 'stock', 'etfs': 'etf', 'metals': 'metal', 'commodities': 'cmd'}
for _lg in TR:   # commodities tab labels (scripts/i18n_cmd.py)
    TR[_lg]['ui'].update(cmd=CMD[_lg][0], u_cmd=CMD[_lg][2])
    TR[_lg]['cat_cmd'] = CMD[_lg][1]
CSLUG = {v[0]: k for k, v in MKTS.items()}   # 'stocks-poland' -> 'pl'
TOOLS = ['converter']
CALCS = ['millionaire', 'compound-interest', 'inflation', 'ath', 'bitcoin-halving', 'exchanges', 'news', 'about', 'widgets', 'dividends', 'average-price', 'ovdp']
BLOG_LANGS = {l for l in ORDER if os.path.isdir(os.path.join(ROOT, 'content/blog', l)) and any(f.endswith('.md') for f in os.listdir(os.path.join(ROOT, 'content/blog', l)))}  # a language gets a blog once it has a post
assert not (set(HUBS) | set(TOOLS) | {'blog', 'compare'}) & set(A), 'asset id collides with a section slug'


_CVS = {}


def has_page(lang, aid):
    if aid == 'deposits-ukraine':   # owner «так» 2026-12-22: uk + ru only — no switcher/hreflang link to a missing /en/ page
        return lang in UA_LANGS
    if aid is None or aid == 'compare' or aid in HUBS or aid in TOOLS:
        return True
    if aid in ('ai', 'me', 'memes', 'world-assets', 'activities', 'portfolios', 'largest-companies', 'calculators', 'memes/token') or (aid or '').startswith(('portfolios/', 'largest-companies/')):
        return True
    if aid in ('trading', 'trading/hyperliquid', 'trading/hyperliquid/trader', 'market-cap-of', 'fear-and-greed', 'scenarios'):
        return True
    if (aid or '').startswith('market-cap-of/'):
        return lang in MCO_LANGS
    if aid == 'ai/connect':
        return lang in ('uk', 'en', 'ru')
    if aid == 'memes/glossary':
        return lang in GLOSS
    if aid == 'partners':
        return lang in PARTNER_TXT
    if aid == 'buy-stocks-ukraine' or aid == 'ovdp/brokers':
        return lang in UA_LANGS
    if aid == 'bonuses':
        return lang in BON_LANGS and bool(BONUS.get('countries'))
    if aid == 'taxes':
        return lang in TAX and any(lang in c['langs'] for c in TAXD.values())
    if (aid or '').startswith('taxes/'):
        c = TAXD.get(aid[6:])
        return bool(c) and lang in TAX and lang in c['langs']
    if '/' in (aid or '') and aid.rsplit('/', 1)[1] in SM_KINDS:
        return lang in SM_LANGS and sm_ok(aid.rsplit('/', 1)[0], aid.rsplit('/', 1)[1])
    if aid == 'investors':
        return bool(INVD)
    if (aid or '').startswith('investors/'):
        return aid.split('/', 1)[1] in INVD or aid.split('/', 1)[1] in HOLDERS
    if (aid or '').startswith('converter/'):
        return aid in _CVS.setdefault(lang, {cv_slug(i, c) for i, c in cv_pairs(lang)})
    if (aid or '').startswith('ovdp/brokers/'):
        return lang in UA_LANGS and aid.rsplit('/', 1)[1] in OBI
    if aid == 'crypto-exchanges' or (aid or '').startswith('crypto-exchanges/'):
        return xc_has(lang, None if aid in ('crypto-exchanges', 'crypto-exchanges/derivatives') else aid.split('/', 1)[1])
    if aid == 'editorial-policy':
        return lang in POLICY
    if aid in ('privacy', 'terms'):
        return lang in LEGAL[aid]
    if aid in ('categories', 'crypto/gainers-losers', 'earnings-calendar', 'learn') or (aid or '').startswith('categories/') or (aid or '').startswith('compare/'):
        return True
    if aid == 'guide':
        return lang in GUIDE
    if aid in CSLUG:
        return any(a.get('mkt') == CSLUG[aid] for a in A.values())
    if aid in CALCS:
        if aid == 'about':
            return lang in ABOUT
        if aid == 'ovdp':
            return lang in OV
        return aid != 'inflation' or bool(CPI['c'])
    if aid == 'author/' + AUTHOR['id']:
        return lang in ABOUT
    if aid == 'habits' or (aid or '').startswith('habits/'):
        return True
    if (aid or '').startswith('news/'):
        return aid[5:] in NEWS.get(lang, {})
    if aid == 'blog' or (aid or '').startswith('blog/'):
        return lang in BLOG_LANGS and (aid == 'blog' or aid[5:] in POSTS.get(lang, {}))
    return lang in FULL or aid in A   # every asset exists in every language; static_asset() says which are files, the rest render on demand (api/page.py)


def static_asset(lang, aid):
    """Asset pages written as static files; the long tail in other languages is rendered by api/page.py (CDN-cached) to keep each deploy small."""
    # 2026-11-22 (going to 10k stocks): uk/en static only for complete pages (page_ok) — incomplete ones are noindex anyway and render on demand
    # 2026-12-15 «точкове оновлення» (owner): in the Google language a page is static only once it has its written analysis; until then
    # api/page.py renders it on demand and picks up a new analysis from GitHub within ~1 h, so analyses go live without a deploy
    if lang in GOOGLE_LANGS:   # 2026-12-22: a held (drip) analysis renders live, so it opens to Google on its day without a deploy
        return has_analysis(aid, lang) and drip_ok(aid)
    return aid in TOP or (lang in FULL and page_ok(aid, lang)) or (aid in A and MKT_LANG.get(A[aid].get('mkt')) == lang)


def has_analysis(aid, lang):
    return (PROFILES.get(lang, {}).get(aid) or {}).get('kind') == 'analysis'


# ---------------- math (mirrors src/app.js) ----------------
def ym2i(s):
    y, m = map(int, s.split('-'))
    return y * 12 + m - 1


def i2ym(i):
    return f"{i // 12}-{i % 12 + 1:02d}"


END_I = ym2i(END)


def per_month(i):
    return END_DAY if i2ym(i) == END else calendar.monthrange(i // 12, i % 12 + 1)[1]


def simulate(aid, start_i, amt=AMOUNT):
    P = A[aid]
    s0, e = ym2i(P['start']), ym2i(P['end'])
    frm = max(start_i, s0)
    units = inv = 0.0
    anniv = frm == start_i and start_i < END_I and (END_I - start_i) % 12 == 0   # "N years" = exactly N*365 days
    for i in range(frm, e + 1):
        c = amt * (per_month(i) - (END_DAY if anniv and i == frm else 0))
        units += c / P['p'][i - s0]
        inv += c
    val = units * P['p'][e - s0]
    return dict(inv=inv, val=val, roi=(val / inv - 1) if inv else None, frm=frm)


def dca_roi(aid, years):
    st = END_I - years * 12
    return None if ym2i(A[aid]['start']) > st else simulate(aid, st)['roi']


METRICS = {aid: dict(r1=dca_roi(aid, 1), r3=dca_roi(aid, 3), r5=dca_roi(aid, 5), spark=a['p'][-13:],
                     price=a.get('price', a['p'][-1]), chg=a.get('chg')) for aid, a in A.items()}


# ---------------- formatting ----------------
def mlabel(ym, lang, long=False):
    y, m = map(int, ym.split('-'))
    S = TR[lang]
    mon = (S['since_months'] if long else S['months'])[m - 1]
    return S['date'].format(m=mon, y=y)


# Number style per page language (set in the build loop): group sep, decimal sep, currency after the number, big-number words
NBSP, NNBSP = '\u00a0', '\u202f'
NUMFMT = {
    'en': (',', '.', False, ('K', 'M', 'B', 'T')), 'uk': (NBSP, ',', True, ('тис.', 'млн', 'млрд', 'трлн')), 'ru': (NBSP, ',', True, ('тыс.', 'млн', 'млрд', 'трлн')),
    'pl': (NBSP, ',', True, ('tys.', 'mln', 'mld', 'bln')), 'de': ('.', ',', True, ('Tsd.', 'Mio.', 'Mrd.', 'Bio.')), 'fr': (NNBSP, ',', True, ('k', 'M', 'Md', 'Bn')),
    'it': ('.', ',', True, ('mila', 'Mln', 'Mrd', 'Bln')), 'es': ('.', ',', True, ('mil', 'M', 'mil M', 'B')), 'pt': ('.', ',', False, ('mil', 'mi', 'bi', 'tri')),
    'tr': ('.', ',', False, ('B', 'Mn', 'Mr', 'Tn')), 'nl': ('.', ',', False, ('K', 'mln', 'mld', 'bln')), 'id': ('.', ',', False, ('rb', 'jt', 'M', 'T')),
    'vi': ('.', ',', True, ('N', 'Tr', 'T', 'NT')), 'th': (',', '.', False, ('K', 'M', 'B', 'T')), 'hi': (',', '.', False, ('K', 'M', 'B', 'T')),
    'ja': (',', '.', False, ('K', 'M', 'B', 'T')), 'ko': (',', '.', False, ('K', 'M', 'B', 'T')), 'zh': (',', '.', False, ('K', 'M', 'B', 'T')),
    'ar': (',', '.', False, ('K', 'M', 'B', 'T')), 'fil': (',', '.', False, ('K', 'M', 'B', 'T')),
}
CUR_FMT = ['en']


def set_numfmt(lang):
    CUR_FMT[0] = lang if lang in NUMFMT else 'en'


def _num(x, dec):
    g, d, _, _ = NUMFMT[CUR_FMT[0]]
    s = f"{x:,.{dec}f}"
    return s.replace(',', '\x00').replace('.', d).replace('\x00', g)


def _money(body, neg=False):
    after = NUMFMT[CUR_FMT[0]][2]
    sign = '−' if neg else ''
    return f"{sign}{body}{NBSP}$" if after else f"{sign}${body}"


def usd(v):
    if v is None:
        return '—'
    a = abs(v)
    w = NUMFMT[CUR_FMT[0]][3]
    if a >= 1e12 and len(w) > 3:
        body = _num(a / 1e12, 2) + NBSP + w[3]
    elif a >= 1e9:
        body = _num(a / 1e9, 2) + NBSP + w[2]
    elif a >= 1e6:
        body = _num(a / 1e6, 2) + NBSP + w[1]
    elif a >= 1e3:
        body = _num(a, 0)
    else:
        body = _num(a, 2)
        dsep = NUMFMT[CUR_FMT[0]][1]
        if body.endswith(dsep + '00'):
            body = body[:-3]
    return _money(body, v < 0)


def usd_h(v):
    """usd() for visible page text: the currency switcher converts it in the browser."""
    return f'<span data-u="{v:.6g}">{usd(v)}</span>' if v is not None else '—'


def price(v):
    if v is None:
        return '—'
    if v >= 1:
        return _money(_num(v, 2))
    return _money(_num(v, 4)) if v >= 0.01 else _money(_num(v, 8).rstrip('0'))


def pct(p):
    if p is None:
        return '—'
    a = abs(p * 100)
    s = _num(a, 0) if a >= 100 else _num(a, 1) if a >= 10 else _num(a, 2)
    return ('+' if p >= 0 else '−') + s + '%'


def cls(p):
    return '' if p is None else ('good' if p >= 0 else 'bad')


def esc(s):
    return html.escape(str(s), quote=True)


INDEXNOW_KEY = 'c09ba3ce8fdaef9cb04c95cec7606c79'   # public by design (IndexNow protocol); same value in scripts/indexnow.py


def url(lang, p=None):
    pre = BASE + ('' if lang == DEFAULT else '/' + lang)
    return pre + '/' + (p + '/' if p else '')


def aurl(lang, aid):
    """Asset link: same language if that page exists, else English."""
    return url(lang if has_page(lang, aid) else 'en', aid)


LOGO_DIR = os.path.join(ROOT, 'data/logos')
_LOGOS = {f[:-5] for f in os.listdir(LOGO_DIR) if f.endswith('.webp')} if os.path.isdir(LOGO_DIR) else set()
for _aid, _a in A.items():                      # self-hosted logo (downloaded once by fetch_data.py) beats a remote one
    _src = _aid if _aid in _LOGOS else _aid.rsplit('-', 1)[0] if _aid.rsplit('-', 1)[0] in _LOGOS else None
    if _src:
        _a['logo'] = f'{BASE}/assets/logo/{_src}.webp'
METAL_IC = {'GC=F': ('#d4a017', 'Au'), 'SI=F': ('#9ea3ab', 'Ag'), 'PL=F': ('#8d97a5', 'Pt'), 'PA=F': ('#7b8794', 'Pd'), 'HG=F': ('#c06a3c', 'Cu'),
            'ALI=F': ('#a7b1bb', 'Al'), 'ZW=F': ('#d9b45a', '🌾'), 'ZC=F': ('#e3b23c', '🌽'), 'ZS=F': ('#b9a35a', '🫘'), 'ZL=F': ('#c9a83c', '🫗'),
            'ZO=F': ('#cdb07a', '🌾'), 'ZR=F': ('#d8cfb8', '🍚'), 'SB=F': ('#d6d0c4', '🍬'), 'KC=F': ('#7a4a2a', '☕'), 'CC=F': ('#6b3e26', '🍫'),
            'CT=F': ('#cfd6dc', '☁'), 'OJ=F': ('#f0a030', '🍊'), 'LE=F': ('#9a6b4a', '🐄'), 'HE=F': ('#e3a0a0', '🐖'), 'CL=F': ('#333a44', '🛢'),
            'BZ=F': ('#3f4a58', '🛢'), 'NG=F': ('#4a7fc0', '🔥'), 'HO=F': ('#5a5f6a', '🛢'), 'RB=F': ('#c04a3a', '⛽')}


def hue(s):
    h = 0
    for c in s:
        h = (h * 31 + ord(c)) % 360
    return h


def icon(a, big=False):
    c = ' lg' if big else ''
    if a.get('cat') in ('metal', 'cmd') and not a.get('logo'):
        bg, t = METAL_IC.get(a.get('yahoo'), ('#b8a06a', a['tk'][:2]))
        return f'<span class="ic{c} mi" style="background:{bg}">{t}</span>'
    k = SPRITE['ids'].get(a.get('_id'))
    if k is not None:
        cols, rows = SPRITE['cols'], SPRITE['rows']
        return f'<span class="ic sp{c}" style="background-position:{k % cols * 100 / (cols - 1):.4g}% {k // cols * 100 / max(1, rows - 1):.4g}%"></span>'
    if a.get('logo'):
        return (f'<span class="ic{c}" style="background:hsl({hue(a["tk"])} 55% 52%)"><img src="{esc(a["logo"])}" alt="" loading="lazy" width="26" height="26" '
                f'onerror="this.parentNode.textContent=\'{esc(a["tk"][:2])}\'"></span>')
    return f'<span class="ic{c}" style="background:hsl({hue(a["tk"])} 55% 52%)">{esc(a["tk"][:2])}</span>'


def spark(arr, w=110, h=34, band=0, smooth=False):
    if not arr or len(arr) < 2:
        return ''
    mn, mx = min(arr), max(arr)
    if band:   # pegged coins: a ±band window so a 0.01% wiggle does not look like a crash
        mid = sum(arr) / len(arr)
        mn, mx = min(mn, mid * (1 - band)), max(mx, mid * (1 + band))
    r = (mx - mn) or 1
    if len(arr) > 14:   # lighter pages: at most ~13 points, integer coordinates
        st = (len(arr) - 1) / 12
        arr = [arr[round(k * st)] for k in range(13)]
    pts = ' '.join(f"{round(i / (len(arr) - 1) * w)},{round(h - 2 - (v - mn) / r * (h - 4))}" for i, v in enumerate(arr))
    up = arr[-1] >= arr[0]
    if smooth:   # owner 2026-12-10: crisp, smooth mini-charts (monotone curve, no overshoot) + soft gradient fill
        P = [(i / (len(arr) - 1) * w, h - 3 - (v - mn) / r * (h - 6)) for i, v in enumerate(arr)]
        d = smooth_path(P)
        global _SPK_N
        _SPK_N += 1
        gid = f'sg{_SPK_N}'
        return (f'<svg class="spk sm {"up" if up else "dn"}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true">'
                f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="currentColor" stop-opacity=".22"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/></linearGradient></defs>'
                f'<path class="a" d="{d} L{w},{h} L0,{h}Z" fill="url(#{gid})"/><path class="l" d="{d}" vector-effect="non-scaling-stroke"/></svg>')
    return (f'<svg class="spk {"up" if up else "dn"}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<polygon points="0,{h} {pts} {w},{h}"/><polyline points="{pts}"/></svg>')


_SPK_N = 0


def smooth_path(P):
    """Monotone cubic (Fritsch–Carlson) SVG path through points P — smooth, never overshoots the data."""
    n = len(P)
    if n < 3:
        return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in P)
    dx = [P[i + 1][0] - P[i][0] for i in range(n - 1)]
    sl = [(P[i + 1][1] - P[i][1]) / dx[i] if dx[i] else 0 for i in range(n - 1)]
    m = [sl[0]] + [0 if sl[i - 1] * sl[i] <= 0 else (sl[i - 1] + sl[i]) / 2 for i in range(1, n - 1)] + [sl[-1]]
    for i in range(n - 1):
        if sl[i] == 0:
            m[i] = m[i + 1] = 0
        else:
            a, b = m[i] / sl[i], m[i + 1] / sl[i]
            t = a * a + b * b
            if t > 9:
                t = 3 / t ** .5
                m[i], m[i + 1] = t * a * sl[i], t * b * sl[i]
    d = f'M{P[0][0]:.1f},{P[0][1]:.1f}'
    for i in range(n - 1):
        (x0, y0), (x1, y1), h3 = P[i], P[i + 1], dx[i] / 3
        d += f'C{x0 + h3:.1f},{y0 + m[i] * h3:.1f} {x1 - h3:.1f},{y1 - m[i + 1] * h3:.1f} {x1:.1f},{y1:.1f}'
    return d


# ---------------- page shell ----------------
def write(rel, content):
    full = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(content)


def h8(s):
    return hashlib.md5(s.encode()).hexdigest()[:8]


# Crisp line icons for header + phone tab bar (owner 2026-12-10: emoji icons looked blurry/uneven). Lucide shapes (ISC licence).
_IC = {
 'star': '<path d="M12 2.5l2.94 5.96 6.56.95-4.75 4.63 1.12 6.54L12 17.5l-5.87 3.08 1.12-6.54L2.5 9.41l6.56-.95z"/>',
 'case': '<rect x="2.5" y="7" width="19" height="13.5" rx="2.5"/><path d="M8 7V5.5A2.5 2.5 0 0 1 10.5 3h3A2.5 2.5 0 0 1 16 5.5V7M2.5 12.5h19"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4.5 21a7.5 7.5 0 0 1 15 0"/>',
 'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>',
 'moon': '<path d="M20.5 14.2A8.5 8.5 0 1 1 9.8 3.5a6.6 6.6 0 0 0 10.7 10.7z"/>',
 'gift': '<rect x="3" y="8" width="18" height="4.5" rx="1"/><path d="M12 8v13M19.5 12.5V19a2 2 0 0 1-2 2h-11a2 2 0 0 1-2-2v-6.5M12 8H8a2.5 2.5 0 0 1 0-5c2.5 0 4 3 4 5zm0 0h4a2.5 2.5 0 0 0 0-5c-2.5 0-4 3-4 5z"/>',
 'mkt': '<path d="M3 3v18h18"/><path d="M8 7v2M8 15v2M16 4v2M16 13v3"/><rect x="6.5" y="9" width="3" height="6" rx=".8"/><rect x="14.5" y="6" width="3" height="7" rx=".8"/>',
 'news': '<path d="M4 21h15a2 2 0 0 0 2-2V5a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v14a2 2 0 0 1-4 0v-8a2 2 0 0 1 2-2h2"/><path d="M10 7h7M10 11h7M10 15h4"/>',
 'up': '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
 'idea': '<path d="M9 18h6M10 21.5h4M8.5 14.5C7 13.3 6 11.5 6 9.5a6 6 0 0 1 12 0c0 2-1 3.8-2.5 5-.6.5-1 1.2-1 2v.5h-5V16.5c0-.8-.4-1.5-1-2z"/>',
 'grid': '<rect x="3" y="3" width="7.5" height="7.5" rx="1.5"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="1.5"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="1.5"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="1.5"/>',
}
def ic(name, size=18):
    return f'<svg class="uic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_IC[name]}</svg>'
SEARCH_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'


def strip(lang, home=False):
    S = TR[lang]
    items = []
    # home keeps its approved first screen (owner, 2026-11-19): the six prices; other pages: market totals first + four prices
    lst = (('btc', 'BTC'), ('eth', 'ETH'), ('spy', 'S&P 500 (SPY)'), ('qqq', 'Nasdaq-100 (QQQ)'), ('gold', S['gold']), ('silver', S['silver'])) if home else \
          (('btc', 'BTC'), ('eth', 'ETH'), ('spy', 'S&P 500 (SPY)'), ('gold', S['gold']))
    for aid, label in lst:
        if aid in A:
            m = METRICS[aid]
            items.append(f'<a href="{aurl(lang, aid)}">{esc(label)} <b data-p="{aid}">{price(m["price"])}</b> <span class="{cls(m["chg"])}" data-c="{aid}">{pct(m["chg"])}</span></a>')
    # CoinMarketCap-style market totals first: crypto market cap, 24h volume, BTC dominance, Fear & Greed
    w, mc = S['w'], G.get('mcap')
    tot = ''
    if mc and not home:
        ch = (G.get('mcap_chg') or 0) / 100
        tot += f'<span>{esc(w["mcap"])} <b>{big_usd(mc)}</b> <span class="{cls(ch)}">{pct(ch)}</span></span>'
    if G.get('vol') and not home:
        tot += f'<span>{esc(w["vol"])} <b>{big_usd(G["vol"])}</b></span>'
    if G.get('btc_dom') and not home:
        tot += f'<span>{esc(w["dom"])} <b>{G["btc_dom"]:.1f}%</b></span>'
    fv = (G.get('fng') or [None])[0]
    if fv is not None and not home:
        tot += f'<a class="stfng" href="{url(lang, "fear-and-greed")}">{esc(MFG[lang])} <b><span data-fng>{fv}</span>/100</b></a>'
    return (f'<div class="strip"><div class="in">{tot}{"".join(items)}'
            f'<span>{S["updated"]} <b>{UPDATED}</b></span></div></div>')


def lang_menu(lang, p):
    opts = ''.join(f'<option value="{url(lg, p) if has_page(lg, p) else url(lg)}"{" selected" if lg == lang else ""}>{esc(TR[lg]["name"])}</option>' for lg in ORDER)
    return (f'<select class="ccysel" id="ccysel" aria-label="Currency"><option>USD</option></select>'
            f'<select class="langsel" aria-label="Language" onchange="location.href=this.value">{opts}</select>')


# Brand-coloured round icons for the "Follow us" block under every article (simple glyphs, no external files)
_G = {
    'Telegram': ('#229ED9', '<path d="M5 12.5 19 6.5 16.6 18.2 11.8 14.8 9.6 17 9.9 13.6 16.4 8.4 8.3 12.9z" fill="#fff"/>'),
    'X (Twitter)': ('#000', '<path d="M6.5 6h3.2l8 12h-3.2z" fill="#fff"/><path d="M17 6 7 18" stroke="#fff" stroke-width="1.6"/>'),
    'Instagram': ('#E1306C', '<rect x="6" y="6" width="12" height="12" rx="3.5" fill="none" stroke="#fff" stroke-width="1.7"/><circle cx="12" cy="12" r="2.9" fill="none" stroke="#fff" stroke-width="1.7"/><circle cx="15.6" cy="8.4" r=".9" fill="#fff"/>'),
    'Threads': ('#111', '<text x="12" y="16.6" text-anchor="middle" font-size="13" font-weight="700" fill="#fff" font-family="Arial">@</text>'),
    'Bluesky': ('#1185FE', '<path d="M12 11.2C10.6 8.5 7.6 6.3 6.2 6.9c-1.4.6-.4 4.4 1.6 5.1-2.2.6-2.4 2.6-.6 3.5 1.9.9 3.8-.9 4.8-3.3 1 2.4 2.9 4.2 4.8 3.3 1.8-.9 1.6-2.9-.6-3.5 2-.7 3-4.5 1.6-5.1-1.4-.6-4.4 1.6-5.8 4.3z" fill="#fff"/>'),
    'Facebook': ('#1877F2', '<path d="M13.2 19v-6h2l.3-2.4h-2.3V9.1c0-.7.2-1.2 1.2-1.2h1.2V5.8c-.2 0-1-.1-1.8-.1-1.8 0-3 1.1-3 3.1v1.8h-2V13h2v6z" fill="#fff"/>'),
    'YouTube': ('#FF0000', '<path d="M10 8.6v6.8l5.8-3.4z" fill="#fff"/>'),
    'Pinterest': ('#E60023', '<text x="12" y="17" text-anchor="middle" font-size="14" font-weight="800" fill="#fff" font-family="Georgia">P</text>'),
    'Medium': ('#000', '<ellipse cx="9" cy="12" rx="3.6" ry="3.8" fill="#fff"/><ellipse cx="15" cy="12" rx="1.7" ry="3.6" fill="#fff"/><ellipse cx="18" cy="12" rx=".7" ry="3.2" fill="#fff"/>'),
    'Flipboard': ('#E12828', '<path d="M7 7h10v3.3h-6.7v3.4H7z" fill="#fff"/><path d="M7 13.7h3.3V17H7z" fill="#fff" opacity=".8"/>'),
    'Teletype': ('#0c1613', '<text x="12" y="16.5" text-anchor="middle" font-size="12" font-weight="800" fill="#f2b632" font-family="Arial">T</text>'),
    'GitHub': ('#24292f', '<path d="M12 5.5a6.5 6.5 0 0 0-2 12.7c.3 0 .4-.1.4-.3v-1.2c-1.8.4-2.2-.8-2.2-.8-.3-.8-.7-1-.7-1-.6-.4 0-.4 0-.4.7 0 1 .7 1 .7.6 1 1.6.7 2 .6 0-.4.2-.7.4-.9-1.4-.2-3-.7-3-3.2 0-.7.3-1.3.7-1.7-.1-.2-.3-.8.1-1.7 0 0 .5-.2 1.8.7a6 6 0 0 1 3.2 0c1.2-.9 1.8-.7 1.8-.7.3.9.1 1.5 0 1.7.4.4.7 1 .7 1.7 0 2.5-1.5 3-3 3.2.3.2.5.6.5 1.2v1.8c0 .2.1.4.4.3A6.5 6.5 0 0 0 12 5.5z" fill="#fff"/>'),
}


def nl_block(lang, src=''):
    """Weekly e-mail report signup (api/subscribe.js)."""
    t = NL[lang]
    return (f'<section class="card nlbox"><div><b>{esc(_noemo(t["h"]))}</b><p>{esc(t["d"])}</p></div>'
            f'<form class="nlf" data-ok="{esc(t["ok"])}" data-err="{esc(t["err"])}" data-src="{esc(src)}"><input type="email" required maxlength="120" placeholder="{esc(t["ph"])}" aria-label="{esc(t["ph"])}">'
            f'<input type="text" name="hp" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true"><button class="btn" type="submit">{esc(t["btn"])}</button></form>'
            f'<p class="muted nln">{esc(t["note"])}</p></section>')


def follow_block(lang):
    """'Follow us' card with round brand icons, shown under every article and news brief."""
    t = FOOT[lang][2]
    items = ''.join(f'<a class="fol" href="{u}" target="_blank" rel="me noopener" title="{esc(l)}"><svg viewBox="0 0 24 24" width="40" height="40" aria-hidden="true">'
                    f'<circle cx="12" cy="12" r="12" fill="{_G[l][0]}"/>{_G[l][1]}</svg><span>{esc(l.split(" ")[0])}</span></a>' for l, u in SOCIAL if l in _G)
    return f'<section class="card follow"><b>{esc(t)}</b><div class="folrow">{items}</div></section>'


def poll_block(lang):
    return ''   # poll hidden for now (owner, 2026-11-16)
    q, opts, thanks = POLL[lang]
    b = ''.join(f'<button data-o="{k}">{esc(v)}</button>' for k, v in zip(POLL_OPTS, opts.split('|')))
    return f'<section class="card section poll" id="poll" hidden data-thanks="{esc(thanks)}"><b>🗳 {esc(q)}</b><div class="pollb">{b}</div></section>'


def footer_cols(lang):
    S, n, f = TR[lang], NW[lang], FOOT[lang]
    blog_l = lang if lang in BLOG_LANGS else 'en'
    pop = [(aurl(lang, i), nm(A[i], lang)) for i in ('btc', 'eth', 'sol', 'xrp', 'nvda', 'aapl', 'tsla', 'gold', 'spy', 'qqq') if i in A]
    mk = [(url(lang), HM[lang]['nav']), (url(lang, 'compare'), S['nav_cmp'])] + [(url(lang, k), S['cat_' + v]) for k, v in HUBS.items()]
    mk += [(url(lang, sl), CTRY[lang][3][m][0]) for m, (sl, fl) in sorted(MKTS.items(), key=lambda kv: (MKT_LANG.get(kv[0]) != lang, kv[0] != 'ua')) if has_page(lang, sl)][:5]
    tools = [(url(lang, k), v) for k, v in [x for x in tools_menu(lang) if x]]
    ins = [(url(lang if lang in GUIDE else 'en', 'guide'), guide_meta(lang).get('nav', 'Guide')), (url(lang, 'news'), n['n_nav']), (url(blog_l, 'blog'), n['i_nav']), (url(blog_l, 'blog') + 'rss.xml', 'RSS'),
           (url(lang, 'activities'), ACT[lang]['nav']), (url(lang, 'exchanges'), EX[lang]['nav']), (url(lang if lang in ABOUT else 'en', 'about'), n['about']), (pol_url(lang), ACT[lang]['pol']), (legal_url(lang, 'privacy'), LEGAL['privacy'].get(lang, LEGAL['privacy']['en'])['nav']), (legal_url(lang, 'terms'), LEGAL['terms'].get(lang, LEGAL['terms']['en'])['nav']),
           (url(lang if lang in PARTNER_TXT else 'en', 'partners'), PARTNER_NAV[lang])]
    cols = [(f[0], pop), (f[1], mk), (TR[lang]['x']['nav_tools'], tools), (n['i_nav'], ins)]
    soc = ''
    if SOCIAL:   # owner 2026-12-21: «Ми в соцмережах» as a tidy icon grid + e-mails (same links as before)
        ico = ''.join(f'<a class="fsi" href="{u}" target="_blank" rel="me noopener"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="{_G[l][0]}"/>{_G[l][1]}</svg>{esc(l)}</a>'
                      if l in _G else f'<a class="fsi" href="{u}" target="_blank" rel="me noopener">{esc(l)}</a>' for l, u in SOCIAL)
        mails = ''.join(f'<a class="fml" href="mailto:{e}">{e}</a>' for e in (CONTACT_EMAIL, PARTNER_EMAIL) if e)
        cdl = f'<a class="fcdir" href="{url(lang, "ai/connect")}">✓ {esc(CDIR.get(lang, CDIR["en"])["f"])}</a>'   # owner 2026-12-24: listed in the Claude directory
        soc = f'<details open class="fsoc"><summary><b>{esc(f[2])}</b></summary><div><div class="fsig">{ico}</div>{mails}{cdl}</div></details>'
    return ('<div class="fcols">' + soc + ''.join(f'<details open><summary><b>{esc(t)}</b></summary><div>' + ''.join(f'<a href="{h}"{" rel=\"me noopener\" target=\"_blank\"" if h.startswith("https://") and "whatifstack.com" not in h else ""}>{esc(l)}</a>' for h, l in items) + '</div></details>' for t, items in cols) + '</div>')


def cover(kind, lang, slug):
    """Branded cover (content/covers/<kind>/<lang>/<slug>.jpg, made by scripts/cover.py); English cover as fallback."""
    for lg in (lang, 'en'):
        if os.path.exists(os.path.join(ROOT, 'content', 'covers', kind, lg, slug + '.jpg')):
            return f'/assets/covers/{kind}/{lg}/{slug}.jpg'
    return None


# Microsoft Clarity (heatmaps): loaded only after the page has finished loading and the browser is idle, so it never slows the first paint
CLARITY = ('<script>addEventListener("load",function(){var go=function(){(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};'
           't=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y)})(window,document,"clarity","script","zekg137lbv")};window.requestIdleCallback?requestIdleCallback(go,{timeout:3000}):setTimeout(go,1500)})</script>')
# Google Analytics 4 (owner, 2026-11-20; measurement ID G-1Z0DV7H95K, stream "WhatIfStack site"): same lazy load as Clarity, never blocks the first paint
CLARITY += ('<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag("js",new Date());gtag("config","G-1Z0DV7H95K");'
            'addEventListener("load",function(){var go=function(){var t=document.createElement("script");t.async=1;t.src="https://www.googletagmanager.com/gtag/js?id=G-1Z0DV7H95K";document.head.appendChild(t)};'
            'window.requestIdleCallback?requestIdleCallback(go,{timeout:3000}):setTimeout(go,1500)})</script>')
# Sentry error monitoring (owner, 2026-11-20; org whatifstack-hd, project whatifstack-web, EU): the tiny loader script loads the SDK only when an error happens
CLARITY += ('<script>window.sentryOnLoad=function(){Sentry.init({ignoreErrors:["Script error.","Script error",/Transition was aborted/,/skipTransition/,/view transition/i,/xbrowser is not defined/],'   # «xbrowser is not defined» (execute_auto_fill) = an autofill script injected by some Android in-app browsers, not our code (2026-12-26). «Script error.» = a cross-origin script (TradingView, ads, extensions) failed: no details, nothing we can fix
            'denyUrls:[/extensions\\//i,/^chrome-extension:\\/\\//i,/^moz-extension:\\/\\//i]})}</script>')
CLARITY += '<script src="https://js-de.sentry-cdn.com/8ffd53d4b42a0cb29a938ff3f2526ba5.min.js" crossorigin="anonymous" defer></script>'
AHREFS = ('<meta name="ahrefs-site-verification" content="f5a16ec7b7cfa87b5d531c2c5286aac58ddf73ffe836a8b623afe21b43719d5a">'
          '<meta name="p:domain_verify" content="a0820406d681ddd5d800b84175a15303">')   # + Pinterest site claim   # Ahrefs Webmaster Tools ownership


def ai_widget(lang, cfg):
    t = dict(AIC[lang], fb=FB[lang], sup=dict(SUP[lang], bot=TG_BOT, mail='support@whatifstack.com'))   # support chat next to «Ask AI» (owner 2026-12-06)
    aid = cfg.get('asset')
    if aid and aid in A:
        t['n'] = nm(A[aid], lang)
    return f'<div id="aiw" data-cfg="{esc(json.dumps(t, ensure_ascii=False))}"></div>'


def embed_page():
    """/embed/?a=btc&amt=10&f=d|w|m&s=2021-01&l=uk&th=light|dark|auto&n=Name — iframe widget for other sites."""
    L = {lg: dict(share=TR[lg]['ui']['share'], inv=TR[lg]['ui']['invested'], per_d=TR[lg]['ui']['per_d'], per_w=TR[lg]['ui']['per_w'],
                  per_m=TR[lg]['ui']['per_m'], cta=EMB[lg]['cta'], intl=TR[lg]['intl'], dir=TR[lg]['dir'],
                  pre='' if lg == DEFAULT else '/' + lg) for lg in ORDER}
    return """<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>WhatIfStack DCA widget</title><style>
:root{--bg:#fff;--tx:#10231b;--mu:#5d6f67;--ln:#e3ebe7;--ac:#0b7a55;--gd:#0f8a4e;--bd:#c8463d;--inv:#9aa8a2}
.dark{--bg:#0f1a16;--tx:#e8f1ed;--mu:#93a49c;--ln:#22332c;--ac:#3fd19b;--gd:#3fd19b;--bd:#ff7a6e;--inv:#5d6f67}
*{box-sizing:border-box}html,body{margin:0;background:transparent}
body{font:14px/1.4 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--tx)}
.w{background:var(--bg);border:1px solid var(--ln);border-radius:14px;padding:14px 16px 10px;max-width:520px}
.h{display:flex;align-items:center;gap:8px;font-weight:700;font-size:15px}.h img{width:24px;height:24px;border-radius:50%}
.h small{color:var(--mu);font-weight:600;font-size:12px;border:1px solid var(--ln);border-radius:6px;padding:0 5px}
.q{color:var(--mu);font-size:13px;margin:6px 0 2px}.v{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
.v b{font-size:28px;letter-spacing:-.02em}.v i{font-style:normal;font-weight:700}.up{color:var(--gd)}.dn{color:var(--bd)}
.s{color:var(--mu);font-size:13px}svg{display:block;width:100%;height:64px;margin:8px 0 6px}
.f{display:flex;justify-content:space-between;align-items:center;border-top:1px solid var(--ln);padding-top:8px;font-size:13px}
.f a{color:var(--ac);font-weight:700;text-decoration:none}.f a:hover{text-decoration:underline}.f span{color:var(--mu)}
</style></head><body><div class="w" id="w"><div class="s">…</div></div><script>
const L=""" + json.dumps(L, ensure_ascii=False, separators=(',', ':')) + """;
const Q=new URLSearchParams(location.search),id=(Q.get('a')||'btc').replace(/[^a-z0-9-]/g,''),lg=L[Q.get('l')]?Q.get('l'):'en',T=L[lg];
const amt=Math.max(1,Math.min(1e6,+Q.get('amt')||10)),f=['d','w','m'].includes(Q.get('f'))?Q.get('f'):'d',th=Q.get('th')||'light';
if(th==='dark'||(th==='auto'&&matchMedia('(prefers-color-scheme: dark)').matches))document.documentElement.className='dark';
document.documentElement.lang=lg;document.documentElement.dir=T.dir;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const ym=s=>{const[y,m]=s.split('-').map(Number);return y*12+m-1};
const money=v=>{try{return new Intl.NumberFormat(T.intl,{style:'currency',currency:'USD',currencyDisplay:'narrowSymbol',minimumFractionDigits:0,maximumFractionDigits:v>=100||Number.isInteger(v)?0:2}).format(v)}catch(e){return '$'+Math.round(v)}};
fetch('/assets/p/'+id+'.json').then(r=>r.json()).then(P=>{
  const s0=ym(P.start),e=ym(P.end),now=new Date(),qs=Q.get('s'),okS=qs&&/^\\d{4}-\\d{2}$/.test(qs);let from=okS?ym(qs):e-60;const anniv=!okS&&from>=s0;from=Math.max(from,s0);
  let u=0,inv=0;const pts=[];
  for(let i=from;i<=e;i++){const y=Math.floor(i/12),m=i%12+1;let d=new Date(y,m,0).getDate();if(i===e)d=Math.min(d,now.getDate());
    if(anniv&&i===from)d-=Math.min(d,now.getDate());const c=amt*(f==='d'?d:f==='w'?d/7:(i===e?0:1));u+=c/P.p[i-s0];inv+=c;pts.push([inv,u*P.p[i-s0]])}
  const val=u*P.p[e-s0],pct=inv?val/inv-1:0,name=Q.get('n')||P.n;
  let since;try{since=new Intl.DateTimeFormat(T.intl,{month:'short',year:'numeric'}).format(new Date(Math.floor(from/12),from%12,15))}catch(x){since=from}
  const pc=(pct>=0?'+':'')+(pct*100).toFixed(Math.abs(pct)<1?1:0)+'%';
  const sent=T.share.replace('${amt}',money(amt)).replace('{amt}',amt).replace('{per}',T['per_'+f]).replace('{asset}',name).replace('{since}',since).replace('{val}',money(val)).replace('{pct}',pc);
  const mx=Math.max(...pts.map(p=>Math.max(p[0],p[1])))||1,W=500,H=64,X=k=>(pts.length>1?k/(pts.length-1):0)*W,Y=v=>H-2-(v/mx)*(H-4);
  const line=j=>pts.map((p,k)=>X(k).toFixed(1)+','+Y(p[j]).toFixed(1)).join(' ');
  const href='https://whatifstack.com'+T.pre+'/'+id+'/?utm_source=embed&utm_medium=widget';
  document.getElementById('w').innerHTML=`<div class="h"><img src="/assets/logo/${id}.webp" alt="" onerror="this.remove()">${esc(name)} <small>${esc(P.t||'')}</small></div>
   <div class="q">${esc(sent)}</div><div class="v"><b>${money(val)}</b><i class="${pct>=0?'up':'dn'}">${pc}</i><span class="s">${esc(T.inv)} ${money(inv)}</span></div>
   <svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="none" aria-hidden="true"><polyline points="${line(0)}" fill="none" stroke="var(--inv)" stroke-width="1.5" stroke-dasharray="4 3" vector-effect="non-scaling-stroke"/>
   <polyline points="${line(1)}" fill="none" stroke="var(--${pct>=0?'gd':'bd'})" stroke-width="2" vector-effect="non-scaling-stroke"/></svg>
   <div class="f"><a href="${href}" target="_blank" rel="noopener">${esc(T.cta)} →</a><span>WhatIfStack</span></div>`;
}).catch(()=>{document.getElementById('w').innerHTML='<div class="f"><a href="https://whatifstack.com/" target="_blank" rel="noopener">WhatIfStack</a></div>'});
</script></body></html>"""


def embed_dca_page():
    """/embed/dca/?a=btc,eth,sol,gold&amt=10&y=5&l=uk&th=light|dark|auto — interactive «What if I invested $10 a day?» widget like the home
    calculator (owner 2026-12-05): asset picker, amount, 1/3/5/10 years, result, chart, link back. Data: /assets/p/<id>.json (monthly closes)."""
    L = {}
    for lg in ORDER:
        S, w = TR[lg], TR[lg]['w']
        L[lg] = dict(h=S['home_h1'], asset=w['q_asset'], years=w['q_years'], have=w['q_have'], inv=w['q_inv'], more=w['q_more'],
                     amt=S['ui'].get('amount') or 'Amount', intl=S['intl'], dir=S['dir'], pre='' if lg == DEFAULT else '/' + lg)
    return """<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>WhatIfStack — DCA calculator</title><style>
:root{--bg:#fff;--tx:#10231b;--mu:#5d6f67;--ln:#dde6e1;--soft:#f4f8f6;--ac:#0b7a55;--gd:#0f8a4e;--bd:#c8463d;--sel:#10231b;--selt:#fff}
.dark{--bg:#0f1a16;--tx:#e8f1ed;--mu:#93a49c;--ln:#24362e;--soft:#14221c;--ac:#3fd19b;--gd:#3fd19b;--bd:#ff7a6e;--sel:#e8f1ed;--selt:#0f1a16}
*{box-sizing:border-box}html,body{margin:0;background:transparent}
body{font:14px/1.4 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--tx)}
.w{background:linear-gradient(180deg,var(--bg),var(--soft));border:1px solid var(--ln);border-radius:18px;padding:18px 18px 14px;max-width:640px}
.t{font-weight:800;font-size:18px;margin:0 0 12px}.t em{font-style:italic}
.g{display:grid;grid-template-columns:1.6fr 1fr;gap:10px}.lb{font-size:12px;color:var(--mu);margin:0 0 5px;font-weight:600}
select,input{width:100%;font:inherit;font-weight:600;color:var(--tx);background:var(--bg);border:1px solid var(--ln);border-radius:12px;padding:10px 12px;outline:none}
select:focus,input:focus{border-color:var(--ac)}.am{position:relative}.am span{position:absolute;left:12px;top:50%;transform:translateY(-50%);color:var(--mu)}.am input{padding-left:24px}
.yr{display:grid;grid-template-columns:repeat(4,1fr);border:1px solid var(--ln);border-radius:12px;overflow:hidden;margin-top:4px}
.yr button{font:inherit;font-weight:700;border:0;background:var(--bg);color:var(--mu);padding:9px 0;cursor:pointer}.yr button+button{border-left:1px solid var(--ln)}
.yr button.on{background:var(--sel);color:var(--selt);border-radius:8px}.yr button:disabled{opacity:.35;cursor:default}
.r{margin-top:12px}.r .lb{margin:0}.v{font-size:34px;font-weight:800;letter-spacing:-.02em;color:var(--gd);line-height:1.15}.v.dn{color:var(--bd)}
.s{color:var(--mu);font-size:13px}.s b{color:var(--gd)}.s b.dn{color:var(--bd)}svg{display:block;width:100%;height:70px;margin:8px 0}
.f{display:flex;justify-content:space-between;align-items:center;gap:8px;font-size:13px}.f a{color:var(--ac);font-weight:700;text-decoration:none}.f a:hover{text-decoration:underline}
.f small{color:var(--mu)}@media(max-width:420px){.g{grid-template-columns:1fr}.v{font-size:28px}}
</style></head><body><div class="w" id="w"><div class="s">…</div></div><script>
const L=""" + json.dumps(L, ensure_ascii=False, separators=(',', ':')) + r""";
const Q=new URLSearchParams(location.search),lg=L[Q.get('l')]?Q.get('l'):'en',T=L[lg];
const ids=(Q.get('a')||'btc,eth,sol,gold,spy,nvda').split(',').map(x=>x.trim().toLowerCase().replace(/[^a-z0-9-]/g,'')).filter(Boolean).slice(0,12);
let amt=Math.max(1,Math.min(1e6,+Q.get('amt')||10)),yrs=[1,3,5,10].includes(+Q.get('y'))?+Q.get('y'):5,cur=ids[0];
const th=Q.get('th')||'light';if(th==='dark'||(th==='auto'&&matchMedia('(prefers-color-scheme: dark)').matches))document.documentElement.className='dark';
document.documentElement.lang=lg;document.documentElement.dir=T.dir;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const ym=s=>{const[y,m]=s.split('-').map(Number);return y*12+m-1};
const money=v=>{try{return new Intl.NumberFormat(T.intl,{style:'currency',currency:'USD',currencyDisplay:'narrowSymbol',minimumFractionDigits:0,maximumFractionDigits:v>=100||Number.isInteger(v)?0:2}).format(v)}catch(e){return '$'+Math.round(v)}};
const D={};const load=id=>D[id]?Promise.resolve(D[id]):fetch('/assets/p/'+id+'.json').then(r=>r.json()).then(P=>(D[id]=P));
const ten=()=>'<em>'+esc(money(amt))+'</em>';
const W=document.getElementById('w');
W.innerHTML=`<div class="t">${T.h.replace('{ten}',ten())}</div><div class="g"><div><div class="lb">${esc(T.asset)}</div><select id="as"></select></div>
<div><div class="lb">${esc(T.amt)}</div><div class="am"><span>$</span><input id="am" type="number" min="1" max="1000000" value="${amt}" inputmode="decimal"></div></div></div>
<div class="lb" style="margin-top:10px">${esc(T.years)}</div><div class="yr" id="yr">${[1,3,5,10].map(y=>`<button type="button" data-y="${y}">${y}</button>`).join('')}</div>
<div class="r"><div class="lb">${esc(T.have)}</div><div class="v" id="v">…</div><div class="s" id="s"></div><svg id="ch" viewBox="0 0 500 70" preserveAspectRatio="none" aria-hidden="true"></svg>
<div class="f"><a id="mo" target="_blank" rel="noopener" href="#">${esc(T.more)}</a><small>WhatIfStack</small></div></div>`;
const sel=document.getElementById('as');
Promise.all(ids.map(id=>load(id).catch(()=>null))).then(()=>{sel.innerHTML=ids.filter(i=>D[i]).map(i=>`<option value="${i}">${esc(D[i].n)} (${esc(D[i].t||'')})</option>`).join('');cur=sel.value;draw()});
sel.onchange=()=>{cur=sel.value;draw()};
document.getElementById('am').oninput=e=>{const v=+e.target.value;if(v>0){amt=Math.min(v,1e6);W.querySelector('.t').innerHTML=T.h.replace('{ten}',ten());draw()}};
document.getElementById('yr').onclick=e=>{const b=e.target.closest('button');if(b&&!b.disabled){yrs=+b.dataset.y;draw()}};
function draw(){const P=D[cur];if(!P)return;const s0=ym(P.start),e=ym(P.end),now=new Date(),have=e-s0;
  document.querySelectorAll('#yr button').forEach(b=>{const y=+b.dataset.y;b.disabled=y*12>have+1;b.classList.toggle('on',y===yrs)});
  if(yrs*12>have+1){const ok=[10,5,3,1].find(y=>y*12<=have+1);if(ok&&ok!==yrs){yrs=ok;return draw()}}
  let from=Math.max(e-yrs*12,s0),u=0,inv=0;const pts=[];
  for(let i=from;i<=e;i++){const y=Math.floor(i/12),m=i%12+1;let d=new Date(y,m,0).getDate();if(i===e)d=Math.min(d,now.getDate());if(i===from&&from>s0)d-=Math.min(d,now.getDate());
    const c=amt*d;u+=c/P.p[i-s0];inv+=c;pts.push([inv,u*P.p[i-s0]])}
  const val=u*P.p[e-s0],pct=inv?val/inv-1:0,up=pct>=0,pc=(up?'+':'')+(()=>{try{return new Intl.NumberFormat(T.intl,{maximumFractionDigits:1,minimumFractionDigits:1}).format(pct*100)}catch(x){return (pct*100).toFixed(1)}})()+'%';
  const v=document.getElementById('v');v.textContent=money(val);v.className='v'+(up?'':' dn');
  document.getElementById('s').innerHTML=`<b class="${up?'':'dn'}">${pc}</b> · ${esc(T.inv)} ${money(inv)}`;
  const mx=Math.max(...pts.map(p=>Math.max(p[0],p[1])))||1,X=k=>(pts.length>1?k/(pts.length-1):0)*500,Y=x=>68-(x/mx)*64;
  const ln=pts.map((p,k)=>X(k).toFixed(1)+','+Y(p[1]).toFixed(1)).join(' '),c=up?'var(--gd)':'var(--bd)';
  document.getElementById('ch').innerHTML=`<polygon points="0,70 ${ln} 500,70" fill="${c}" opacity=".12"/><polyline points="${ln}" fill="none" stroke="${c}" stroke-width="2" vector-effect="non-scaling-stroke"/>`;
  document.getElementById('mo').href='https://whatifstack.com'+T.pre+'/'+cur+'/?utm_source=embed&utm_medium=dca#calc'}
</script></body></html>"""


def embed_price_page():
    """/embed/price/?a=btc,eth,sol,gold&l=uk&th=light|dark|auto — live price table for other sites (Binance REST + WebSocket for coins,
    last stored price otherwise). The backlink sits under the iframe in the copied code (an iframe's own link passes no SEO value)."""
    L = {lg: dict(anchor=EMB2[lg]['anchor'], upd=EMB2[lg]['upd'], intl=TR[lg]['intl'], dir=TR[lg]['dir'], pre='' if lg == DEFAULT else '/' + lg) for lg in ORDER}
    return """<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>WhatIfStack live prices</title><style>
:root{--bg:#fff;--tx:#10231b;--mu:#5d6f67;--ln:#e3ebe7;--ac:#0b7a55;--gd:#0f8a4e;--bd:#c8463d}
.dark{--bg:#0f1a16;--tx:#e8f1ed;--mu:#93a49c;--ln:#22332c;--ac:#3fd19b;--gd:#3fd19b;--bd:#ff7a6e}
*{box-sizing:border-box}html,body{margin:0;background:transparent}body{font:14px/1.35 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--tx)}
.w{background:var(--bg);border:1px solid var(--ln);border-radius:14px;padding:6px 14px 8px;max-width:520px}
a.r{display:flex;align-items:center;gap:10px;padding:8px 0;border-bottom:1px solid var(--ln);color:inherit;text-decoration:none}a.r:hover b{color:var(--ac)}
.r img{width:22px;height:22px;border-radius:50%}.r b{flex:1}.r small{color:var(--mu);font-weight:600;margin-left:6px}.p{font-variant-numeric:tabular-nums;font-weight:700}
.c{min-width:64px;text-align:right;font-weight:700;font-variant-numeric:tabular-nums}.up{color:var(--gd)}.dn{color:var(--bd)}
.f{display:flex;justify-content:space-between;padding-top:6px;font-size:12px;color:var(--mu)}.f a{color:var(--ac);font-weight:700;text-decoration:none}
.lv{display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--gd);margin-right:5px;vertical-align:middle}
</style></head><body><div class="w" id="w">…</div><script>
const L=""" + json.dumps(L, ensure_ascii=False, separators=(',', ':')) + r""";
const Q=new URLSearchParams(location.search),lg=L[Q.get('l')]?Q.get('l'):'en',T=L[lg],th=Q.get('th')||'light';
if(th==='dark'||(th==='auto'&&matchMedia('(prefers-color-scheme: dark)').matches))document.documentElement.className='dark';
document.documentElement.lang=lg;document.documentElement.dir=T.dir;
const ids=(Q.get('a')||'btc,eth,sol,gold').toLowerCase().split(',').map(s=>s.replace(/[^a-z0-9-]/g,'')).filter(Boolean).slice(0,8);
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const fp=v=>{const d=v>=1?2:v>=0.01?4:8;try{return new Intl.NumberFormat(T.intl,{style:'currency',currency:'USD',currencyDisplay:'narrowSymbol',minimumFractionDigits:v>=1?2:0,maximumFractionDigits:d}).format(v)}catch(e){return '$'+v}};
const fc=c=>c==null?'':(c>=0?'+':'−')+Math.abs(c*100).toFixed(2)+'%';
Promise.all(ids.map(i=>fetch('/assets/p/'+i+'.json').then(r=>r.ok?r.json():null).catch(()=>null))).then(P=>{
  const rows=ids.map((i,k)=>P[k]&&{i,n:P[k].n,t:P[k].t,p:P[k].p[P[k].p.length-1],c:null}).filter(Boolean);
  const draw=()=>{document.getElementById('w').innerHTML=rows.map(r=>`<a class="r" target="_blank" rel="noopener" href="https://whatifstack.com${T.pre}/${r.i}/?utm_source=embed&utm_medium=price"><img src="/assets/logo/${r.i}.webp" alt="" onerror="this.style.visibility='hidden'"><b>${esc(r.n)}<small>${esc(r.t)}</small></b><span class="p" id="p-${r.i}">${fp(r.p)}</span><span class="c ${r.c==null?'':r.c>=0?'up':'dn'}" id="c-${r.i}">${fc(r.c)}</span></a>`).join('')
    +`<div class="f"><span><i class="lv"></i>${esc(T.upd)}</span><a href="https://whatifstack.com${T.pre}/" target="_blank" rel="noopener">WhatIfStack</a></div>`};
  draw();
  const set=(r,p,c)=>{r.p=p;if(c!=null)r.c=c;const a=document.getElementById('p-'+r.i),b=document.getElementById('c-'+r.i);if(a)a.textContent=fp(p);if(b){b.textContent=fc(r.c);b.className='c '+(r.c>=0?'up':'dn')}};
  const sym={};rows.forEach(r=>{if(/^[A-Z0-9]{2,10}$/.test(r.t))sym[r.t+'USDT']=r});
  const S=Object.keys(sym);if(!S.length)return;
  fetch('https://data-api.binance.vision/api/v3/ticker/24hr?symbols='+encodeURIComponent(JSON.stringify(S))).then(r=>r.ok?r.json():[]).then(d=>{
    const ok=[];(Array.isArray(d)?d:[]).forEach(x=>{const r=sym[x.symbol];if(r&&+x.lastPrice>0){set(r,+x.lastPrice,+x.priceChangePercent/100);ok.push(x.symbol.toLowerCase()+'@miniTicker')}});
    if(!ok.length||!('WebSocket' in window))return;
    const ws=new WebSocket('wss://data-stream.binance.vision/stream?streams='+ok.join('/'));
    ws.onmessage=e=>{let m;try{m=JSON.parse(e.data).data}catch(x){return}const r=m&&sym[m.s];if(r&&+m.c>0)set(r,+m.c,+m.o>0?m.c/m.o-1:null)};
  }).catch(()=>{});
});
</script></body></html>"""


# Instant page switches (owner 2026-11-23: tabs like Revenue / Market cap / Earnings felt like a full reload): Chrome/Edge
# fetch the next page's HTML when the pointer rests on a link (~200 ms) or on touch, so the click opens it from memory.
# Prefetch only (no prerender): no page scripts or analytics run for pages the visitor never opens.
SPEC_RULES = ('<script type="speculationrules">{"prefetch":[{"where":{"and":[{"href_matches":"/*"},'
              '{"not":{"href_matches":"/go/*"}},{"not":{"href_matches":"/api/*"}},'
              '{"not":{"selector_matches":"[target=_blank],[rel~=nofollow],[download]"}}]},"eagerness":"moderate"}]}</script>')


# GOOGLE = UKRAINIAN ONLY (owner «так» 2026-12-14, after the domain-wide demotion): Google indexes only Ukrainian pages; every other
# language stays live for people and for Bing/Yandex/Baidu but carries <meta name="googlebot" content="noindex, follow">
# (googlebot only, so Yandex/Bing keep indexing ru/en/…). Sitemaps for Google (sitemap.xml) list only uk; sitemap-all.xml (all
# languages) is for Bing/Yandex webmaster tools. Add a language here only when the owner says so.
GOOGLE_LANGS = ('uk',)


LC_MAIN = {'largest-companies'} | {f'largest-companies/{t}' for t in ('revenue', 'earnings', 'employees', 'dividend', 'pe-ratio')}


BING_LANGS = None   # sitemap-bing.xml languages: all 20 (owner «так» 2026-12-18: «для Bing усі 20 мов, лише якісні сторінки»); set below once ORDER exists
BING_HUBS = (None, 'crypto', 'stocks', 'largest-companies', 'news', 'blog', 'learn', 'guide', 'calculators', 'compare', 'fear-and-greed',
             'investors', 'taxes', 'ovdp', 'ovdp/brokers', 'deposits-ukraine', 'buy-stocks-ukraine', 'crypto-exchanges', 'about')


def google_thin(p):
    """Pages Google does not see even in Ukrainian (2026-12-14, «only the ~1,000 strongest»): per-stock data sub-pages
    (<asset>/market-cap|earnings|revenue/…), paginated lists (…/2/), country rankings, single exchange pages and category pages.
    They stay live for people and for Bing/Yandex."""
    if not isinstance(p, str) or not p:
        return False
    parts = p.strip('/').split('/')
    if len(parts) >= 2 and parts[0] in A:
        return True
    if parts[-1].isdigit():
        return True
    if parts[0] == 'largest-companies':
        return p.strip('/') not in LC_MAIN
    if parts[0] == 'crypto-exchanges':
        return len(parts) > 1 and parts[1] != 'derivatives'
    return parts[0] == 'categories' and len(parts) > 1


_LABEL_RE = _re.compile(r'(<label\b[^>]*>)(.*?)(</label>)', _re.S)


def fix_labels(h):
    """Valid HTML (W3C, 2026-12-15): a <label> may not contain <div>; every div inside a label has a flex class, so a span looks identical."""
    return _LABEL_RE.sub(lambda m: m.group(1) + m.group(2).replace('<div ', '<span ').replace('</div>', '</span>') + m.group(3)
                         if '<div' in m.group(2) else m.group(0), h)


# Ad landing mode (owner 2026-12-18: «ми заберемо посилання, будемо лише наш сайт рекламувати»): a visitor who came from a
# Google Ads click (gclid / gbraid / wbraid or utm_medium=cpc) sees the site without exchange links, bonuses and partner
# banners for the whole browser session (Google Ads policy for finance/crypto landing pages). Runs before the first paint.
ADS_JS = ('<script>try{var q=location.search;if(/[?&](gclid|gbraid|wbraid)=|[?&]utm_medium=cpc/.test(q))sessionStorage.setItem("wi_ads","1");'
          'if(sessionStorage.getItem("wi_ads"))document.documentElement.classList.add("ads")}catch(e){}</script>')


import re as _re
_DD_RE = _re.compile(r'(<script(?![^>]*json)[^>]*>[\s\S]*?</script>|<style[^>]*>[\s\S]*?</style>)')


def dedash_html(h):
    """Owner 2026-12-23 («взагалі без тире… теж в гугл»): Ukrainian pages carry no long dashes in visible text, titles,
    meta descriptions, FAQ and JSON-LD. Rules = scripts/dedash.py; JS code and CSS are left as they are."""
    import dedash
    return ''.join(x if i % 2 or ('—' not in x and ' – ' not in x) else
                   ''.join(y if ('—' not in y and ' – ' not in y) else dedash.fix(y) for y in _re.split(r'(<[^>]+>)', x))
                   for i, x in enumerate(_DD_RE.split(h)))


def hub_faq(p):
    """FAQ pairs of a hub page with live counts filled in (scripts/i18n_hubfaq.py)."""
    sp = lambda n: f'{n:,}'.replace(',', '\u202f')
    cr = [i for i in A if A[i].get('cat') == 'crypto']
    st = [i for i in A if A[i].get('cat') in ('stock', 'etf')]
    try:
        top = max((i for i in A if A[i].get('cat') == 'stock'), key=_mc)
        _nm = A[top]['name']
        top_co = (_nm.get('uk') or _nm.get('en')) if isinstance(_nm, dict) else _nm
    except ValueError:
        top_co = '—'
    try:
        _inv = json.load(open(os.path.join(ROOT, 'data', 'investors.json')))
        n_inv, inv_upd = len(_inv.get('inv') or []), str(_inv.get('updated', ''))[:10]
        inv_upd = '.'.join(reversed(inv_upd.split('-'))) if inv_upd else ''
    except (OSError, ValueError):
        n_inv, inv_upd = 16, ''
    f = dict(n_crypto=sp(len(cr)), n_stock=sp(len(st)), n_mkt=len({A[i].get('mkt') for i in st if A[i].get('mkt')}) or 49,
             n_total=sp(len(A)), top_co=top_co, n_inv=n_inv, inv_upd=inv_upd)
    return [(q.format(**f), a.format(**f)) for q, a in HUB_FAQ[p]]


def shell(lang, p, title, desc, body, cfg, ver, jsonld=()):
    h = fix_labels(_shell(lang, p, title, desc, body, cfg, ver, jsonld))
    # Owner «так» 2027-01-02: tables, ☆ and buy buttons never become the Google snippet («1, ☆ BitcoinBTC · Купити, …»)
    h = h.replace('<table', '<table data-nosnippet').replace('<button class="star"', '<button data-nosnippet class="star"').replace('<a class="buy"', '<a data-nosnippet class="buy"')
    if lang == 'uk':
        h = dedash_html(h)
    if 'max-image-preview' not in h:   # 2026-12-15: large images in Google Discover / Top Stories (only widens snippets, restricts nothing)
        h = h.replace('<link rel="canonical"', '<meta name="robots" content="max-image-preview:large"><link rel="canonical"', 1)
    if (lang not in GOOGLE_LANGS or google_thin(p)) and 'name="googlebot"' not in h:
        h = h.replace('<link rel="canonical"', '<meta name="googlebot" content="noindex, follow"><link rel="canonical"', 1)
    return h


def _shell(lang, p, title, desc, body, cfg, ver, jsonld=()):
    og_img = SITE + (cfg.pop('_og', None) or (f'/assets/og/{lang}.jpg' if lang in OG_LANGS else '/assets/og/en.jpg'))
    sec = cfg.pop('_sec', None) or p   # section to highlight in the nav
    S = TR[lang]
    canon = SITE + url(lang, p)
    alts = ''.join(f'<link rel="alternate" hreflang="{TR[lg]["loc"]}" href="{SITE + url(lg, p)}">' for lg in ORDER if has_page(lg, p) and (p not in A or index_ok(p, lg)))
    if has_page('en', p) and (p not in A or index_ok(p, 'en')):   # x-default only to an existing, indexable English page (Ahrefs 2026-12-21: uk-only news pointed x-default at a 302)
        alts += f'<link rel="alternate" hreflang="x-default" href="{SITE + url("en", p)}">'
    # SEO (2026-11-23): BreadcrumbList from the page's own visible crumbs (Google shows the path instead of the raw URL)
    _cm = _re.search(r'<nav class="crumbs">(.*?)</nav>', body, _re.S)
    if _cm:
        _items = [(_re.sub(r'<[^>]+>', '', t).strip(), h) for h, t in _re.findall(r'<a href="([^"]+)">(.*?)</a>', _cm.group(1))]
        _last = _re.sub(r'<[^>]+>', '', _cm.group(1).split('</a>')[-1]).strip(' /\n')
        _items = [(t, h if h.startswith('http') else SITE + h) for t, h in _items if t] + ([(html.unescape(_last), canon)] if _last else [])
        if len(_items) >= 2:
            jsonld = list(jsonld) + [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": html.unescape(t), "item": h} for i, (t, h) in enumerate(_items)]}]
    # Owner «так» 2027-01-02: a short FAQ on the main Ukrainian hubs (scripts/i18n_hubfaq.py), only where the page has no FAQ yet
    if lang == 'uk' and p in HUB_FAQ and 'FAQPage' not in json.dumps(list(jsonld)) and 'FAQPage' not in body:
        _qa = hub_faq(p)
        body = body + ('<section class="section hubfaq"><h2>Часті питання</h2>'
                       + ''.join(f'<details class="card faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in _qa) + '</section>')
        jsonld = list(jsonld) + [{"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": S['loc'],
                                  "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _qa]}]
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jsonld)
    # SEO: Google cuts snippets at ~160 characters — trim long descriptions at a word boundary instead of mid-word
    if len(desc) > 160:
        desc = desc[:157].rsplit(' ', 1)[0].rstrip(' ,.;:—–-') + '…'
    X = S['x']
    blog_l = lang if lang in BLOG_LANGS else 'en'
    news_on = p in ('news', 'ai') or sec == 'activities' or (sec or '').startswith('blog') or (p or '').startswith('news/')
    tools_on = p in ('portfolios', 'compound-interest') or (p or '').startswith('portfolios/') or p in TOOLS or (p in CALCS and p not in ("exchanges", "news", "about", "compound-interest")) or (p or "").startswith("habits") or p in ('memes', 'world-assets', 'calculators')
    # top nav (owner + UX audit 2026-11-19): Markets · Crypto · Stocks first; DCA portfolios and the investment calculator moved into Tools
    stk_on = (p or '').startswith('stocks') or p in ('earnings-calendar', 'largest-companies') or (p or '').startswith('largest-companies/')
    nav = (''.join(f'<a href="{url(lang, k)}" class="{"on" if k == p else ""}">{v}</a>' for k, v in ((None, HM[lang]['nav']), ('crypto', S['ui']['crypto'])))
           # owner 2026-11-24: «Stocks» opens a small menu with «Company earnings» (and the largest-companies ranking)
           + f'<details class="dd"><summary class="{"on" if stk_on else ""}">{S["ui"]["stock"]}</summary><div>'
           + f'<a href="{url(lang, "stocks")}">{esc(ALLST[lang])}</a><a href="{url(lang, "largest-companies")}">{esc(LC[lang]["nav"])}</a>'
           + f'<a href="{url(lang, "earnings-calendar")}">📅 {esc(ENAV[lang])}</a></div></details>'
           # owner 2026-11-28: «Trading» after Crypto · Stocks (Hyperliquid whale tracker)
           + f'<a href="{url(lang, "trading")}" class="{"on" if (p or "").startswith("trading") or sec == "trading" else ""}">{esc(TRD[lang]["nav"])}</a>'
           # owner 2026-11-22: «Exchanges» out of the top nav until the page is reworked (pages stay, linked from Tools/footer)
           + f'<a href="{url(lang, "memes")}" class="{"on" if (p or "").startswith("memes") else ""}">🐸 {esc(MEM[lang]["nav"])}</a>'
           + f'<details class="dd"><summary class="{"on" if news_on else ""}">{NW[lang]["n_nav"]}</summary><div>'
           + f'<a href="{url(lang, "news")}">{NW[lang]["n_nav"]}</a><a href="{url(blog_l, "blog")}">{NW[lang]["i_nav"]}</a>'
           + f'<a href="{url(lang, "ai")}">{AIS[lang]["nav"]}</a><a href="{url(lang, "activities")}">{ACT[lang]["nav"]}</a></div></details>'
           + f'<details class="dd ddt"><summary class="{"on" if tools_on else ""}">{X["nav_tools"]}</summary><div>'
           + f'<a href="#tour" data-tour>{esc(_noemo(TOUR[lang]["nav"]))}</a>'
           + ''.join(f'<a href="{url(lang, k)}">{_noemo(v)}</a>' for k, v in [('portfolios', BP[lang]['nav']), ('compound-interest', IC[lang]['nav'])] + [x for x in tools_menu(lang) if x]) + '</div></details>')
    i18n = dict(S['ui'], months=S['months'], intl=S['intl'], torec=ATHC[lang][0], torect=ATHC[lang][1], **{'mk_' + k: v for k, v in MKT[lang].items() if k in ('d7', 'mcap', 'vol', 'k7', 'stable')})
    mnav = ''.join(f'<a href="{h}" class="{"on" if on else ""}"><span>{ic}</span>{esc(lb)}</a>' for h, ic, lb, on in (
        (url(lang), ic('mkt', 20), HM[lang]['nav'], p is None), (url(lang, 'news'), ic('news', 20), NW[lang]['n_nav'], p == 'news'),
        (url(lang, 'stocks'), ic('up', 20), S['ui']['stock'], (p or '').startswith('stocks')), (url(blog_l, 'blog'), ic('idea', 20), NW[lang]['i_nav'], (p or '').startswith('blog'))))
    mnav += f'<button type="button" id="mmore"><span>{ic('grid', 20)}</span>{esc(X["nav_tools"])}</button>'
    msheet = ('<div class="msheet" id="msheet" hidden>' + f'<a href="#tour" data-tour>{esc(TOUR[lang]["nav"])}</a>' + ''.join(f'<a href="{url(lang, k)}">{esc(v)}</a>' for k, v in
              [('me', PF[lang]['h1']), ('portfolios', BP[lang]['nav']), ('compound-interest', IC[lang]['nav']), ('activities', ACT[lang]['nav']), ('ai', AIS[lang]['h1'].split(':')[0])] + xc_menu(lang)[1:2] + [x for x in tools_menu(lang) if x]) + '</div>')
    cfg = dict(cfg, lang=lang, base=BASE, prefix=url(lang).rstrip('/'), full=lang in FULL, topn=10**6, nudge=acct_nudge_cfg(lang), stk=dict(t=CAB[lang]['st_toast'], me=url(lang, 'me') + '#streak', v=STREAK) if lang in CAB else None,
               names={'gold': S['gold'], 'silver': S['silver'], **{k: v[lang] for k, v in CMD_NAMES.items()}})
    return f"""<!DOCTYPE html>
<html lang="{S['loc']}" dir="{S['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">{AHREFS if p is None else ""}{ADS_JS}
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
{alts}<link rel="alternate" type="application/rss+xml" title="{BRAND} RSS" href="{SITE + url(blog_l, 'blog')}rss.xml">
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}"><meta property="og:locale" content="{S['intl'].replace('-', '_')}">
<meta property="og:image" content="{og_img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{og_img}"><meta name="theme-color" content="#ffffff">
<script>(function(){{try{{var t=localStorage.getItem('wi_theme')}}catch(e){{}}if(!t)t='dark';if(t==='dark'){{document.documentElement.dataset.theme='dark';document.querySelector('meta[name=theme-color]').content='#080d0f'}}}})()</script>
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="{BASE}/assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{BASE}/assets/icon-192.png"><link rel="manifest" href="{BASE}/manifest.webmanifest">
<link rel="preload" href="{BASE}/assets/onest.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{BASE}/assets/geologica-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{BASE}/assets/style.css?v={ver['css']}">{SPRITE_CSS}
{ld}{SPEC_RULES}
</head>
<body>
{strip(lang, home=p is None)}
<div class="top"><div class="in">
  <a class="logo" href="{url(lang)}" aria-label="WhatIfStack"><svg class="mk" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="15" width="18" height="5" rx="2.5" fill="var(--gold)"/><rect x="5" y="9.5" width="14" height="4.5" rx="2.25" fill="var(--accent)"/><rect x="7.5" y="4" width="9" height="4.5" rx="2.25" fill="var(--text)"/></svg><span>whatif<b>stack</b></span></a>
  <div class="gsearch">{SEARCH_ICON}<input id="gs" type="search" autocomplete="off" aria-label="search"><div class="gres" id="gres"></div></div>
  <nav class="nav">{nav}</nav>
  {bon_btn(lang)}<a class="thm me" href="{url(lang, 'watchlist')}" title="{esc(PF2[lang]['wl'])}" aria-label="{esc(PF2[lang]['wl'])}">{ic('star')}</a>
  <a class="thm me" href="{url(lang, 'me')}" title="{esc(PF[lang]['h1'])}" aria-label="{esc(PF[lang]['h1'])}">{ic('case')}</a>
  {acct_btn(lang)}<button class="thm" id="thm" type="button" aria-label="theme"><span class="m">{ic('moon')}</span><span class="s">{ic('sun')}</span></button>
  {lang_menu(lang, p)}
</div></div>
<nav class="mnav">{mnav}</nav>{msheet}
<main class="wrap">
{body}
<div class="sharebar" data-l="{esc(SHARE[lang])}"></div>{gfav(lang, 'gfavf')}{footer_cols(lang)}<footer><span>{BRAND} · {S['sources']} · <a href="{url(lang if lang in ABOUT else 'en', 'about')}">{NW[lang]['about']}</a> · <a href="{pol_url(lang)}">{ACT[lang]['pol']}</a></span><span>{S['disclaimer']}</span></footer>
<nav class="langs">{' · '.join(f'<a href="{url(lg, p) if has_page(lg, p) else url(lg)}" hreflang="{TR[lg]["loc"]}">{esc(TR[lg]["name"])}</a>' for lg in ORDER)}</nav>
</main>
{ai_widget(lang, cfg)}
<script>window.PAGE={json.dumps(cfg, ensure_ascii=False)};window.I18N={json.dumps(i18n, ensure_ascii=False)};</script>
<script src="{BASE}/assets/index.js?v={ver['index']}" defer></script>
<script src="{BASE}/assets/ref.js?v={ver['ref']}" defer></script>
<script src="{BASE}/assets/app.js?v={ver['js']}" defer></script>
<script>window.si=window.si||function(){{(window.siq=window.siq||[]).push(arguments)}}</script><script defer src="/_vercel/speed-insights/script.js" data-sample-rate="0.25"></script>
{CLARITY}
</body>
</html>
"""


def tvw(kind, cfg, height):
    return f'<div class="tvw" style="height:{height}px" data-w="{kind}" data-cfg="{esc(json.dumps(cfg))}"></div>'


def own_chart(lang, a, aid):
    """Monthly price chart drawn from our own data (no TradingView symbol available). CSS-only range tabs."""
    ps, st = a.get('p') or [], a.get('start')
    xsrc = a.get('src') in ('binance', 'gate', 'mexc', 'okx', 'bybit') and _re.fullmatch(r'[A-Z0-9]{1,20}', (a.get('tk') or '').upper())
    cg = a.get('cat') == 'crypto' and (xsrc or a.get('cgid'))   # owner 2026-12-17 (DCTY): young MEXC/Gate coins (< 3 months) had no chart -> daily candles
    if (len(ps) < 3 or not st) and not cg:
        return ''
    if len(ps) < 3:   # «spot only» coin: no monthly series yet, the daily chart comes from CoinGecko (api/chart?s=cg:<id>)
        lw = dict(y=(f"x:{a['src']}:{a['tk'].upper()}" if xsrc else 'cg:' + a['cgid']), t=OWN_CH2[lang][0], avg=OWN_CH2[lang][1], all=OWN_CH[lang][1],
                  yrs=[BP[lang]['yrs'].format(n=n) for n in (1, 3, 5)], intl=TR[lang]['loc'])
        return (f'<section class="card tvcard ownchart" id="chart-live" data-lw="{esc(json.dumps(lw, ensure_ascii=False))}"><div class="charthead"><h2>{esc(OWN_CH[lang][0])} · {esc(a["tk"])}</h2></div>'
                f'<div class="oc"><p class="muted">…</p></div></section>')
    y0, m0 = map(int, st.split('-'))
    W, H, L, R, T, B = 720, 300, 8, 80, 12, 26
    uid = 'oc' + _re.sub(r'[^a-z0-9]', '', aid)
    rngs = [(n, n * 12) for n in (1, 3, 5, 10) if len(ps) > n * 12 - 1] + [(0, len(ps))]
    rngs = [r for i, r in enumerate(rngs) if r[1] not in [x[1] for x in rngs[:i]]]
    tabs, svgs = '', ''
    for i, (n, k) in enumerate(rngs):
        k = max(2, min(k, len(ps)))
        seg = ps[-k:]
        off = len(ps) - k
        lo, hi = min(seg), max(seg)
        pad = (hi - lo) * 0.08 or hi * 0.05 or 1
        lo, hi = max(0, lo - pad), hi + pad
        X = lambda j: L + (W - L - R) * j / (k - 1)
        Y = lambda v: T + (H - T - B) * (1 - (v - lo) / (hi - lo))
        pts = ' '.join(f'{X(j):.1f},{Y(v):.1f}' for j, v in enumerate(seg))
        up = seg[-1] >= seg[0]
        col = '#16a34a' if up else '#dc2626'
        grid = ''
        for g in range(5):
            v = lo + (hi - lo) * g / 4
            yy = Y(v)
            lv = f'${v:,.0f}' if v >= 100 else (f'${v:,.2f}' if v >= 1 else f'${v:.4g}')
            grid += f'<line x1="{L}" x2="{W - R}" y1="{yy:.1f}" y2="{yy:.1f}" class="g"/><text x="{W - R + 6}" y="{yy + 4:.1f}">{lv}</text>'
        step = max(1, round(k / 12 / 6)) * 12 if k > 24 else (3 if k > 6 else 1)
        for j in range(k):
            mi = m0 - 1 + off + j
            yy, mm = y0 + mi // 12, mi % 12 + 1
            if (k > 24 and mm == 1 and (yy % (step // 12) == 0)) or (k <= 24 and (mi % step == 0)):
                lab = str(yy) if k > 24 else f'{mm:02d}.{str(yy)[2:]}'
                if L + 18 < X(j) < W - R - 18:
                    grid += f'<text x="{X(j):.1f}" y="{H - 6}" text-anchor="middle">{lab}</text>'
        chg = (seg[-1] / seg[0] - 1) if seg[0] else 0
        lab = OWN_CH[lang][1] if n == 0 else BP[lang]['yrs'].format(n=n)
        tabs += (f'<input type="radio" name="{uid}" id="{uid}{i}"{" checked" if i == len(rngs) - 1 else ""}>'
                 f'<label for="{uid}{i}">{esc(lab)}</label>')
        svgs += (f'<div class="ocv"><div class="occhg {"up" if up else "dn"}">{pct(chg)}</div>'
                 f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(OWN_CH[lang][0])}">{grid}'
                 f'<polygon points="{X(0):.1f},{H - B} {pts} {X(k - 1):.1f},{H - B}" fill="{col}" opacity=".08"/>'
                 f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2" vector-effect="non-scaling-stroke" stroke-linejoin="round"/></svg></div>')
    xs = {'binance': 'binance', 'gate': 'gate', 'mexc': 'mexc', 'okx': 'okx'}.get(a.get('src') or ('binance' if a.get('binance') else ''))
    ysrc = f"x:{xs}:{a['tk']}" if a.get('cat') == 'crypto' and xs else (('cg:' + a['cgid']) if cg else (a.get('yahoo') or ''))
    lw = dict(y=ysrc, t=OWN_CH2[lang][0], avg=OWN_CH2[lang][1], all=OWN_CH[lang][1],
              yrs=[BP[lang]['yrs'].format(n=n) for n in (1, 3, 5)], intl=TR[lang]['loc'])
    return (f'<section class="card tvcard ownchart" id="chart-live" data-lw="{esc(json.dumps(lw, ensure_ascii=False))}"><div class="charthead"><h2>{esc(OWN_CH[lang][0])} · {esc(a["tk"])}</h2></div>'
            f'<div class="oc">{tabs}<div class="ocs">{svgs}</div></div></section>')


def emb_cfg(lang, aid=None):
    u = TR[lang]['ui']
    e = EMB[lang]
    return dict(a=aid or '', l=lang, t=dict(dlg=e['dlg'], help=e['help'], theme=e['theme'], light=e['light'], dark=e['dark'], auto=e['auto'],
                pick=e['pick'], anchor=e['anchor'], amount=u['amount'], freq=u['freq'], daily=u['daily'], weekly=u['weekly'],
                monthly=u['monthly'], since=u['since'], copy=u['copy'], copied=u['copied']))


def emb_block(lang, aid):
    e = EMB[lang]
    return (f'<details class="card emb section"><summary>{esc(e["btn"])} · {esc(e["dlg"])}</summary>'
            f'<div class="embuild" data-cfg="{esc(json.dumps(emb_cfg(lang, aid), ensure_ascii=False))}"></div></details>')


def widgets_page(lang, ver):
    e = EMB[lang]
    body = (f'<h1>{esc(e["h1"])}</h1><p class="lead">{esc(e["d"])}</p>'
            f'<section class="card section"><div class="embuild" data-cfg="{esc(json.dumps(emb_cfg(lang, "btc") | dict(pickable=1), ensure_ascii=False))}"></div></section>'
            f'<section class="card section"><h2>📈 {esc(EMB2[lang]["h"])}</h2><p class="muted">{esc(EMB2[lang]["d"])}</p>'
            f'<div class="embprice" data-cfg="{esc(json.dumps(dict(l=lang, pick=EMB2[lang]["pick"], anchor=EMB2[lang]["anchor"], theme=e["theme"], light=e["light"], dark=e["dark"], auto=e["auto"], copy=TR[lang]["ui"]["copy"], copied=TR[lang]["ui"]["copied"], help=e["help"]), ensure_ascii=False))}"></div></section>'
            f'<section class="card section"><h2>{esc(e["how"])}</h2><p>{esc(e["help"])}</p><p class="muted">{esc(e["why"])}</p></section>')
    return shell(lang, 'widgets', f'{e["h1"]} | {BRAND}', e['d'], body, {}, ver)


def ic_page(lang, ver):
    """Full investment calculator on /compound-interest/ (ported from invest.mytimebox.app, 20 languages)."""
    t, S, TTl, U = IC[lang], TR[lang], TT[lang], TR[lang]['ui']
    code, rate = hccy(lang)
    sym = CCY_SYM.get(code, code)
    c = CPI_LANG.get(lang, 'USA')
    cpi = CPI['c'].get(c) or CPI['c'].get('USA') or {}
    infl = round(cpi[max(cpi)], 1) if cpi else 3.0
    # (id, label, rate %, tax-free, icon, colour, small note)
    insts = []
    if lang == 'uk':
        insts += [('ovdp', t['bond'], 15.0, 1, '🏛️', '#f0b53a', 'ПДФО 0%'), ('dep', t['dep'], 13.7, 0, '🏦', '#4f8cff', 'ПДФО+ВЗ 23%')]
    else:
        insts += [('dep', t['dep'], 4.0, 0, '🏦', '#4f8cff', ''), ('bond', t['bond'], 4.0, 0, '🏛️', '#f0b53a', '')]
    for aid, ic, col in (('spy', '📈', '#16a34a'), ('qqq', '💻', '#8b5cf6'), ('gold', '🥇', '#d97706')):
        r = cagr(aid)
        if r:
            insts.append((aid, nm(A[aid], lang), round(r * 100, 1), 0, ic, col, 'Ø 10Y · USD'))
    insts += [('cash', t['cashi'], 0.0, 0, '💵', '#ef4444', ''), ('custom', t['custom'], 10.0, 0, '✏️', '#64748b', '')]
    sel = 'ovdp' if lang == 'uk' else 'spy'
    p0, pm, yrs = nice(1000 * rate), nice(100 * rate), 10
    tax = 23 if lang == 'uk' else 0
    iv = lambda v: int(v) if float(v).is_integer() else v
    num = lambda i, lab, v, extra='', unit=True: (f'<label class="f">{esc(lab)}<div class="inp"><input id="{i}" type="number" min="0" step="any" value="{iv(v)}"{extra}>'
                                                 + (f'<span class=muted>{esc(sym)}</span>' if unit else '') + '</div></label>')
    seg = lambda i, opts, v: f'<div class="seg full" id="{i}">' + ''.join(f'<button type="button" data-v="{k}"{" class=on" if k == v else ""}>{esc(l)}</button>' for k, l in opts) + '</div>'
    cards = ''.join(f'<button type="button" class="icard{" on" if k == sel else ""}" data-v="{k}" data-r="{r}" data-tf="{tf}" style="--c:{col}"><span class="ii idot"></span>'
                    f'<b>{esc(l)}</b><span class="ir">{r:g}%</span>{f"<small>{esc(nt)}</small>" if nt else ""}</button>' for k, l, r, tf, ic, col, nt in insts)
    opts = ''.join(f'<option value="{k}" data-r="{r}" data-tf="{tf}" data-c="{col}"{" selected" if k == sel else ""}>{esc(l)}</option>' for k, l, r, tf, ic, col, nt in insts)
    rows = lambda ks: ''.join(f'<div class="kv"><span>{esc(lab)}</span><b id="{i}">—</b></div>' for i, lab in ks)
    # owner 2026-12-21: same calculator and functions, clearer layout — basics first, extras folded, result on top of the right column, yearly table folded
    _ex = {'uk': ('Скільки і на скільки років', 'Дохідність', 'Додатково: відсотки, інфляція, податок', 'Ще розрахунки', 'Таблиця по роках', 'Обери, куди вкладаєш'),
           'ru': ('Сколько и на сколько лет', 'Доходность', 'Дополнительно: проценты, инфляция, налог', 'Ещё расчёты', 'Таблица по годам', 'Выбери, куда вкладываешь')}
    _ex2 = {'uk': 'Що ще можна порахувати', 'ru': 'Что ещё можно посчитать'}
    ex = _ex.get(lang, ('Amount and years', 'Return', 'More: compounding, inflation, tax', 'More calculations', 'Year-by-year table', 'Choose where you invest'))
    left = (f'<section class="card icl icl2"><select id="ici" hidden>{opts}</select>'
            f'<h3 class="icg">{esc(ex[0])}</h3>{num("icp", t["init"], p0)}{num("icm", t["month"], pm)}'
            f'<label class="f">{esc(t["years"])}: <b id="icyl">{yrs}</b><div class="icy2"><input type="range" id="icys" min="1" max="40" value="{yrs}"><div class="inp"><input id="icy" type="number" min="1" max="60" step="1" value="{yrs}"></div></div></label>'
            f'<h3 class="icg">{esc(ex[1])}</h3>{num("icr", t["rate"], dict((x[0], x[2]) for x in insts)[sel], " step=0.1", False)}'
            f'<div class="f">{esc(t["scen"])}{seg("ics", [("o", t["opt"]), ("r", t["real"]), ("p", t["pes"])], "r")}</div>'
            f'<details class="icmore"><summary>{esc(ex[2])}</summary>'
            f'<div class="f">{esc(t["comp"])}{seg("icc", [("m", t["cm"]), ("q", t["cq"]), ("h", t["ch"]), ("y", t["cy"])], "m" if lang != "uk" else "y")}</div>'
            f'<div class="icchk"><label class="chk"><input type="checkbox" id="icre" checked> {esc(t["reinv"])}</label>'
            f'<label class="chk"><input type="checkbox" id="icin" checked> {esc(t["infl"])}</label><div class="sub">{num("icir", t["infl_r"], infl, " step=0.1", False)}</div>'
            f'<label class="chk"><input type="checkbox" id="ictx"{" checked" if tax else ""}> {esc(t["tax"])}</label><div class="sub">{num("ictr", t["tax_r"], tax or 15, " step=0.5", False)}</div></div></details>'
            f'<button type="button" class="btn ghost full" id="icsh">{esc(t["share"])}</button></section>')
    right = (f'<section class="card icr2"><div class="icres"><div class="kv big"><span>{esc(t["final"])}</span><b id="icv">—</b></div>'
             f'<div class="icsum icsum2">{rows([("ic_p0", t["init"]), ("ic_contrib", t["contrib"]), ("ic_interest", t["interest"]), ("ic_taxes", t["taxes"]), ("ic_realv", t["realv"]), ("ic_cash", t["cash"])])}</div>'
             f'<p class="muted icnote2" id="ic_cashs"></p></div><hr>'
             f'<h3><span id="iccmph"></span></h3><div id="iccmp" class="iccmp"></div><hr>'
             f'<h3>{esc(t["tbl_h"])}</h3><div id="icchart" class="icchart"></div>'
             f'<div class="glg"><span><i class="tl"></i>{esc(t["total"])}</span><span><i class="cl"></i>{esc(t["contrib"])}</span></div><hr>'
             f'<div class="icdon"><div id="icdonut"></div><div class="glg col"><span><i class="b"></i>{esc(t["interest"])} <b id="icdi"></b></span><span><i class="a"></i>{esc(t["contrib"])} <b id="icdc"></b></span></div></div>'
             f'<details class="icmore"><summary>{esc(ex[4])}</summary><div class="tw"><table class="tbl ictab" id="ictable"></table></div></details></section>')
    extra3 = (f'<h2 class="icx3h">{esc(ex[3])}</h2><div class="icx3">'
              f'<div class="card icbox fire"><h3>{esc(t["fire_h"])}</h3>{num("icx", t["fire_exp"], nice(800 * rate))}'
              f'<div class="tri"><div><b id="icfn">—</b><span>{esc(t["fire_need"])}</span></div><div><b id="icfy">—</b><span>{esc(t["fire_yrs"])}</span></div></div></div>'
              f'<div class="card icbox inc"><h3>{esc(t["fire_inc"])}</h3><div class="tri3"><div><b id="icid">—</b><span>{esc(U["per_d"])}</span></div>'
              f'<div><b id="iciw">—</b><span>{esc(U["per_w"])}</span></div><div><b id="icfi">—</b><span>{esc(U["per_m"])}</span></div></div></div>'
              f'<div class="card icbox"><h3>{esc(t["rev_h"])}</h3>{num("icg", t["rev_goal"], nice(1e5 * rate))}<div class="kv"><span>{esc(t["rev_need"])}</span><b class="good" id="icgv">—</b></div></div></div>')
    body = (f'<div class="icpage icp2"><div class="ichero"><h1>{esc(t["h1"])}</h1><p class="lead">{esc(t["d"])}</p></div>'
            f'<p class="icpick">{esc(ex[5])}</p><div class="icards">{cards}</div><div class="icgrid2">{left}{right}</div>{track_cta(lang)}{extra3}'
            f'<p class="note">{esc(t["note"])}</p>'
            f'{calc_groups(lang, "compound-interest")}</div>')
    cfg = dict(ic=dict(code=code, yr=TTl['yr'], t={k: t[k] for k in ('cmp_h', 'cash_t', 'fire_never', 'year', 'contrib', 'interest', 'total', 'taxes')}))
    faq = {"@context": "https://schema.org", "@type": "WebApplication", "name": t['h1'], "applicationCategory": "FinanceApplication", "operatingSystem": "Any",
           "offers": {"@type": "Offer", "price": "0"}, "description": t['d']}
    return shell(lang, 'compound-interest', t['title'] + ' | ' + BRAND, t['d'], body, cfg, ver, [faq])


_EMO_HEAD = _re.compile(r'(<h[23][^>]*>|<span>)\s*(?:[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF][\uFE0F\u200D]?)+\s*')
_HCARD = _re.compile(r'<a class="card hcard" href="([^"]+)"><span>[^<]*</span><b>([^<]*)</b>(?:<small>[^<]*</small>)?</a>')


def _hcards_to_list(lang, html):
    """Emoji link cards → the tidy two-column list with one-line descriptions (owner 2026-12-21); links stay the same."""
    d = CALC_DESC.get(lang, {})
    key = lambda h: max((k for k in d if h.split('#')[0].rstrip('/').endswith('/' + k)), key=len, default=None)
    rows = ''.join(f'<a class="clrow" href="{h}"><b>{lb}</b>{f"<span>{esc(d[key(h)])}</span>" if key(h) else (f"<span>{sm}</span>" if sm else "")}<i>→</i></a>'
                   for h, lb, sm in _re.findall(r'<a class="card hcard" href="([^"]+)"><span>[^<]*</span><b>([^<]*)</b>(?:<small>([^<]*)</small>)?</a>', html))
    return f'<section class="section"><div class="clist">{rows}</div></section>' if rows else html


def _tidy_body(lang, body):
    """Page polish (owner 2026-12-21): emoji-card grids → tidy link list, no emoji in section headings. Links stay."""
    body = _re.sub(r'<section class="section">(<h2>[^<]*</h2>)?<div class="hgrid">.*?</div></section>',
                   lambda m: _hcards_to_list(lang, m.group(0)).replace('<section class="section">', '<section class="section">' + (m.group(1) or ''), 1), body, flags=_re.S)
    return _re.sub(r'(<h2[^>]*>(?:<a[^>]*>)?)\s*(?:[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF][\uFE0F\u200D]?)+\s*', r'\1', body)


def _calc_shell(t, cards, left, right, links, lang=None, cur=None):
    """Calculator pages v2 (owner 2026-12-21): no emoji in panel headings, related tools as the same tidy list as the invest calculator."""
    left, right = _EMO_HEAD.sub(r'\1', left), _EMO_HEAD.sub(r'\1', right)
    rows = ''
    if lang:
        d = CALC_DESC.get(lang, {})
        key = lambda h: max((k for k in d if h.split('#')[0].rstrip('/').endswith('/' + k)), key=len, default=None)
        rows = ''.join(f'<a class="clrow" href="{h}"><b>{lb}</b>{f"<span>{esc(d[key(h)])}</span>" if key(h) else ""}<i>→</i></a>' for h, lb in _HCARD.findall(links))
    # every old link stays reachable: the 3 groups + any extra link of this page that the groups don't have (e.g. «my OVDP» in the cabinet)
    grp0 = calc_groups(lang, cur) if lang else ''
    extra = ''.join(r for r in _re.findall(r'<a class="clrow" href="[^"]+">.*?</a>', rows) if _re.search(r'href="([^"]+)"', r).group(1) not in grp0) if lang else ''
    grp = calc_groups(lang, cur, extra=extra) if extra else grp0
    tail = (f'{track_cta(lang)}{grp}'
            if rows else f'<section class="section"><div class="hgrid">{links}</div></section>')
    return (f'<div class="icpage"><div class="ichero"><h1>{esc(t["h1"])}</h1><p class="lead">{esc(t["d"])}</p></div>'
            f'{cards}<div class="icgrid2">{left}{right}</div><p class="note">{esc(t["note"])}</p>{tail}</div>')


def _calc_links(lang, keys):
    lab = {'compound-interest': ('📈', IC[lang]['nav']), 'dividends': ('💸', DV[lang]['nav']), 'average-price': ('⚖️', AV[lang]['nav']),
           'ovdp': ('🏛️', OV.get(lang, OV['en'])['nav']), 'millionaire': ('🎯', TT[lang]['g_h1']), 'compare': ('⇅', TR[lang]['cmp_h1'])}
    return ''.join(f'<a class="card hcard" href="{url(lang, k)}"><span>{lab[k][0]}</span><b>{esc(lab[k][1])}</b></a>' for k in keys if has_page(lang, k))


def _app_ld(t):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": t['h1'], "applicationCategory": "FinanceApplication", "operatingSystem": "Any",
            "offers": {"@type": "Offer", "price": "0"}, "description": t['d']}


def _cnum(i, lab, v, sym='', extra=''):
    v = int(v) if float(v).is_integer() else v
    return (f'<label class="f">{esc(lab)}<div class="inp"><input id="{i}" type="number" min="0" step="any" value="{v}"{extra}>'
            + (f'<span class=muted>{esc(sym)}</span>' if sym else '') + '</div></label>')


DIV_SETS = [('schd', 3.3, 9.0, '#16a34a'), ('vym', 2.2, 6.0, '#4f8cff'), ('spy', 1.2, 6.0, '#8b5cf6'), ('ko', 2.9, 4.5, '#ef4444'), ('o', 5.5, 3.5, '#f0b53a')]


def dividends_page(lang, ver):
    t, U = DV[lang], TR[lang]['ui']
    code, rate = hccy(lang)
    sym = CCY_SYM.get(code, code)
    sets = []
    for aid, y, dg, col in DIV_SETS:
        if aid in A and (r := cagr(aid)):
            sets.append((aid, nm(A[aid], lang), y, dg, round(max(0.0, r * 100 - y), 1), col))
    sel = sets[0] if sets else ('custom', '', 3.0, 5.0, 5.0, '#16a34a')
    cards = '<div class="icards">' + ''.join(
        f'<button type="button" class="icard{" on" if s is sel else ""}" data-y="{s[2]}" data-dg="{s[3]}" data-pg="{s[4]}" style="--c:{s[5]}"><span class="ii">{icon(A[s[0]])}</span>'
        f'<b>{esc(A[s[0]]["tk"])}</b><span class="ir">{s[2]:g}%</span><small title="{esc(s[1])}">{esc(s[1])}</small></button>' for s in sets) + '</div>'   # owner 2026-12-21: ticker first, name one line
    cards += f'<p class="muted icnote2" style="margin:-10px 0 16px">{esc(t["pre"])}: {esc(t["pre_note"])}</p>'
    left = (f'<section class="card icl"><h2>⚙️ {esc(t["nav"])}</h2>'
            f'{_cnum("dvp", t["init"], nice(1000 * rate), sym)}{_cnum("dvm", t["month"], nice(100 * rate), sym)}'
            f'<label class="f">{esc(t["yrs"])}: <b id="dvyl">20</b><div class="icy2"><input type="range" id="dvys" min="1" max="40" value="20"><div class="inp"><input id="dvy" type="number" min="1" max="60" step="1" value="20"></div></div></label>'
            f'{_cnum("dvr", t["yld"], sel[2], "", " step=0.1")}{_cnum("dvg", t["dg"], sel[3], "", " step=0.1")}{_cnum("dvq", t["pg"], sel[4], "", " step=0.1")}'
            f'<div class="icchk"><label class="chk"><input type="checkbox" id="dvre" checked> {esc(t["reinv"])}</label>{_cnum("dvt", t["tax"], 15, "", " step=0.5")}</div>'
            f'<div class="icsum"><div class="kv"><span>{esc(t["contrib"])}</span><b id="dv_c">—</b></div><div class="kv"><span>{esc(t["divs"])}</span><b class="good" id="dv_d">—</b></div>'
            f'<div class="kv big"><span>💰 {esc(t["final"])}</span><b id="dv_v">—</b></div></div>'
            f'<div class="icbox inc"><h3>📈 {esc(t["inc_m"])}</h3><div class="tri3"><div><b id="dv_m">—</b><span>{esc(U["per_m"])}</span></div>'
            f'<div><b id="dv_y">—</b><span>{esc(t["inc_y"])}</span></div><div><b id="dv_o">—</b><span>{esc(t["yoc"])}</span></div></div></div></section>')
    right = (f'<section class="card icr2"><h3>{esc(t["chart"])}</h3><div id="dvchart" class="icchart"></div><hr>'
             f'<div class="tw"><table class="tbl ictab" id="dvtable"></table></div></section>')
    body = _calc_shell(t, cards, left, right, _calc_links(lang, ['compound-interest', 'average-price', 'ovdp', 'millionaire']), lang, 'dividends')
    cfg = dict(dv=dict(code=code, t={k: t[k] for k in ('year', 'val', 'contrib', 'divy')}))
    return shell(lang, 'dividends', t['title'] + ' | ' + BRAND, t['d'], body, cfg, ver, [_app_ld(t)])


AVG_ASSETS = ['btc', 'eth', 'sol', 'bnb', 'xrp', 'doge', 'ton', 'spy', 'qqq', 'aapl', 'nvda', 'tsla', 'msft', 'amzn', 'gold', 'silver']


def avgprice_page(lang, ver):
    t = AV[lang]
    opts = f'<option value="">{esc(t["pick"])}</option>' + ''.join(f'<option value="{a}">{esc(nm(A[a], lang))} ({esc(A[a]["tk"])})</option>' for a in AVG_ASSETS if a in A)
    seg = (f'<div class="seg full" id="avmode"><button type="button" data-v="s" class=on>{esc(t["m_sum"])}</button><button type="button" data-v="q">{esc(t["m_qty"])}</button></div>')
    left = (f'<section class="card icl"><h2>🧾 {esc(t["buy"])}</h2><div class="f">{esc(t["mode"])}{seg}</div>'
            f'<div class="tw"><table class="tbl avt"><thead><tr><th>#</th><th>{esc(t["price"])}</th><th id="avh2">{esc(t["sum"])}</th><th></th></tr></thead><tbody id="avrows"></tbody></table></div>'
            f'<div class="avbtns"><button type="button" class="btn ghost" id="avadd">{esc(t["add"])}</button><button type="button" class="btn ghost" id="avclr">{esc(t["reset"])}</button></div>'
            f'<hr><label class="f">{esc(t["asset"])}<div class="inp"><select id="avasset">{opts}</select></div></label>{_cnum("avcur", t["cur"], 0)}</section>')
    right = (f'<section class="card icr2"><div class="icsum"><div class="kv big"><span>⚖️ {esc(t["avg"])}</span><b id="av_a">—</b></div>'
             f'<div class="kv"><span>{esc(t["tqty"])}</span><b id="av_q">—</b></div><div class="kv"><span>{esc(t["cost"])}</span><b id="av_c">—</b></div>'
             f'<div class="kv"><span>{esc(t["pl"])}</span><b id="av_p">—</b></div></div>'
             f'<div class="icbox"><h3>🔻 {esc(t["tgt_h"])}</h3>{_cnum("avtg", t["tgt"], 0)}{_cnum("avbp", t["buy_at"], 0)}'
             f'<div class="kv"><span>{esc(t["need"])}</span><b class="good" id="av_n">—</b></div><p class="muted icnote2" id="av_nq"></p></div></section>')
    body = _calc_shell(t, '', left, right, _calc_links(lang, ['compound-interest', 'dividends', 'compare', 'millionaire']), lang, 'average-price')
    cfg = dict(av=dict(t={k: t[k] for k in ('del', 'need_qty', 'imp', 'price', 'sum', 'qty')}))
    return shell(lang, 'average-price', t['title'] + ' | ' + BRAND, t['d'], body, cfg, ver, [_app_ld(t)])


# (currency, bond %, deposit %)
OVDP_CCY = [('UAH', 14.9, 13.7, '₴', '#f0b53a'), ('USD', 3.7, 0.8, '$', '#16a34a'), ('EUR', 3.2, 0.3, '€', '#4f8cff')]


OV2 = {'uk': ('Параметри', 'Ставки на {dt}: ОВДП у гривні {b}% (Мінфін), середній депозит на 12 місяців {d}% (індекс UIRD). Валютні ОВДП і депозити: середні ставки банків.'),
       'ru': ('Параметры', 'Ставки на {dt}: ОВГЗ в гривне {b}% (Минфин), средний депозит на 12 месяцев {d}% (индекс UIRD). Валютные ОВГЗ и депозиты: средние ставки банков.'),
       'en': ('Settings', 'Rates as of {dt}: UAH war bonds {b}% (Minfin), average 12-month deposit {d}% (UIRD index). FX bonds and deposits: average bank rates.')}


def _ovdp_ccy():
    """OVDP cards from data/deposits/ua.json (refreshed weekly) when it is there, the fixed rates otherwise."""
    D = DEPO.get('ua') or {}
    o = D.get('ovdp') or {}
    out = []
    for c, b, d, s_, col in OVDP_CCY:
        if c == 'UAH':
            b, d = o.get('uah') or b, D.get('uird12') or d
        elif c == 'USD':
            b = o.get('usd') or b
        out.append((c, b, d, s_, col))
    return out


def ovdp_page(lang, ver):
    t = OV[lang]
    O2 = OV2.get(lang, OV2['en'])
    pc = lambda v: f'{v:g}'.replace('.', ',') if lang in ('uk', 'ru') else f'{v:g}'
    CC = _ovdp_ccy()
    D = DEPO.get('ua') or {}
    cards = '<div class="icards">' + ''.join(
        f'<button type="button" class="icard{" on" if i == 0 else ""}" data-c="{c}" data-b="{b}" data-d="{d}" data-s="{s}" style="--c:{col}"><span class="ii">{s}</span>'
        f'<b>{t["b"]} {c}</b><span class="ir">{pc(b)}%</span><small>{esc(t["dp"])} {pc(d)}%</small></button>' for i, (c, b, d, s, col) in enumerate(CC)) + '</div>'
    terms = ''.join(f'<button type="button" data-v="{m}"{" class=on" if m == 12 else ""}>{m} {esc(t["m"])}</button>' for m in (6, 12, 24, 36))
    srcn = O2[1].format(b=pc(CC[0][1]), d=pc(CC[0][2]), dt='.'.join(reversed(str(D['asof']).split('-')))) if D.get('asof') else t['src']
    left = (f'<section class="card icl"><h2>{esc(O2[0])}</h2>{_cnum("ova", t["amt"], 100000, "₴")}'
            f'<div class="f">{esc(t["term"])}<div class="seg full" id="ovt">{terms}</div></div>'
            f'{_cnum("ovb", t["yld"], CC[0][1], "", " step=0.01")}{_cnum("ovd", t["dep"], CC[0][2], "", " step=0.01")}'
            f'<p class="muted icnote2">{esc(t["tax"])}: 23%</p><div id="ovdevw">{_cnum("ovv", t["dev"], 8, "", " step=0.5")}</div></section>')
    right = (f'<section class="card icr2"><div class="icsum"><div class="kv big"><span>🏛️ {esc(t["res_b"])}</span><b id="ov_b">—</b></div>'
             f'<div class="kv"><span>🏦 {esc(t["res_d"])} ({esc(t["net"])})</span><b id="ov_d">—</b></div>'
             f'<div class="kv"><span>{esc(t["diff"])}</span><b class="good" id="ov_x">—</b></div>'
             f'<div class="kv"><span>{esc(t["per_m"])}</span><b id="ov_m">—</b></div></div>'
             f'<div class="iccmp" id="ovbars"></div><div class="icbox" id="ovusd" style="margin-top:14px"><h3>💵 {esc(t["in_usd"])}</h3><div class="kv"><span>UAH → USD</span><b id="ov_u">—</b></div></div>'
             f'<p class="muted icnote2">{esc(srcn)}</p></section>')
    lk = _calc_links(lang, ['compound-interest', 'dividends', 'average-price'])
    if lang in UA_LANGS:
        lk = (f'<a class="card hcard" href="{url(lang, "deposits-ukraine")}"><span>💰</span><b>{esc(DEP[lang]["nav"])}</b></a>'
              f'<a class="card hcard" href="{url(lang, "bonuses")}"><span>🎁</span><b>{esc(BON[lang]["nav"])}</b></a>'
              f'<a class="card hcard" href="{url(lang, "ovdp/brokers")}"><span>🏦</span><b>{esc(OBT[lang]["nav"])}</b></a>'
              f'<a class="card hcard" href="{url(lang, "me")}#bonds"><span>🏛️</span><b>{esc(OBT[lang]["port"])}</b></a>' + lk)
    elif lang in OVP:
        lk = f'<a class="card hcard" href="{url(lang, "me")}#bonds"><span>🏛️</span><b>{esc(OVP[lang]["h"])}</b></a>' + lk
    body = _calc_shell(t, cards, left, right, lk, lang, 'ovdp')
    cfg = dict(ov=dict(b=t['b'], dp=t['dp']))
    return shell(lang, 'ovdp', t['title'] + ' | ' + BRAND, t['d'], body, cfg, ver, [_app_ld(t)])


# ---------------- Ukraine: OVDP brokers + how to buy stocks ----------------
def _ua_faq(lang, qa):
    return {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": TR[lang]['loc'],
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}


def _ua_faq_html(qa):
    return '<section class="section"><h2>FAQ</h2>' + ''.join(f'<details class="card faqi"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in qa) + '</section>'


def _ua_src(lang, title, items):
    return (f'<section class="section"><h2>{esc(title)}</h2><ul class="srcl">' + ''.join(f'<li><a href="{esc(u)}" target="_blank" rel="nofollow noopener">{esc(n)}</a></li>' for n, u in items)
            + f'</ul><p class="muted" style="font-size:13px">{esc(UA_ASOF[lang])}</p></section>')


def _ccy_badges(c):
    return ' '.join(f'<span class="ccyb">{x}</span>' for x in c.split())


def _ob_rank():
    return sorted(OB, key=lambda b: -b['score'])


def inzhur_card(lang, src):
    h, d, b = INZ[lang][:3]
    how = INZ[lang][3] if len(INZ[lang]) > 3 else ''   # owner 2026-11-25: link to the step-by-step article about the gift certificates
    return (f'<section class="section card inz"><h2><img class="bkic" src="/assets/banks/inzhur.png" alt="" width="28" height="28" loading="lazy">{esc(_noemo(h))}</h2><p>{esc(d)}</p>'
            f'<a class="btn ghost" href="/go/inzhur?from={src}&l={lang}" target="_blank" rel="sponsored noopener">{esc(b)} ↗</a>'
            + (f' <a class="btn ghost" href="{url(lang, "blog")}inzhur-gift-certificates/">{esc(how)} →</a>' if how else '') + '</section>')


DEPO = {}
try:
    BONUS = json.load(open(os.path.join(ROOT, 'data', 'bonuses.json'), encoding='utf-8'))
except (OSError, ValueError):
    BONUS = {}


def _tax_rate(r, lang):
    p = f'{r["rate"] * 100:.3f}'.rstrip('0').rstrip('.')
    return ('14–45%' if r.get('rate_user') else p + '%')


def _tax_free(r, t):
    return f'{r["hold_free_m"]} {t["months"]}' if r.get('hold_free_m') else t['never']


def taxes_hub(lang, ver):
    """/taxes/ — crypto + stock taxes by country (owner 2026-11-27). Data: data/taxes.json, strings: scripts/i18n_tax.py."""
    t = TAX[lang]
    L = lambda d: (d or {}).get(lang) or (d or {}).get('en') or ''
    rows = ''.join(f'<tr><td class="l"><a href="{url(lang, "taxes/" + cc)}">{c["flag"]} {esc(L(c["name"]))}</a></td>'
                   f'<td class="num">{_tax_rate(c["crypto"], lang)}</td><td class="num">{_tax_rate(c["stock"], lang)}</td>'
                   f'<td class="num">{_tax_free(c["crypto"], t)}</td><td><a href="{url(lang, "taxes/" + cc)}">{esc(t["open"])} →</a></td></tr>'
                   for cc, c in sorted(TAXD.items(), key=lambda kv: (kv[0] != {'uk': 'ua', 'ru': 'ua', 'pl': 'pl', 'de': 'de', 'es': 'es', 'en': 'us'}.get(lang), L(kv[1]['name']))) if lang in c['langs'])   # the visitor's country first
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / {esc(t["h1"])}</nav><h1>{esc(t["h1"])}</h1><p class="lead">{esc(t["hub_lead"])}</p>'
            f'<section class="section"><div class="tw"><table class="mt taxhub"><thead><tr><th class="l">{esc(t["country"])}</th><th class="num">{esc(t["crypto"])}</th><th class="num">{esc(t["stock"])}</th>'
            f'<th class="num">{esc(t["free"])}</th><th></th></tr></thead><tbody>{rows}</tbody></table></div></section><p class="muted">{esc(t["note"])}</p>'
            f'{nl_block(lang, "taxes")}{track_cta(lang)}{calc_groups(lang, "taxes")}')
    return shell(lang, 'taxes', t['hub_t'].format(y=UPDATED[:4]) + ' | ' + BRAND, t['hub_d'], body, {}, ver)


def taxes_page(lang, cc, ver):
    """/taxes/<cc>/ — rules + calculator (app.js «tax calculator» reads data-r)."""
    t, c = TAX[lang], TAXD[cc]
    L = lambda d: (d or {}).get(lang) or (d or {}).get('en') or ''
    nm = L(c['name'])
    st = f'<p class="taxst"><b>{esc({"uk": "Важливо", "ru": "Важно"}.get(lang, "Important"))}.</b> {esc(L(c["status"]))}</p>' if c.get('status') else ''
    R = {k: {x: c[k].get(x) for x in ('rate', 'rate_user', 'hold_free_m', 'allow', 'allow_kind')} for k in ('crypto', 'stock')}
    S = {k: t[k] for k in ('profit', 'tax', 'net', 'loss', 'freeby', 'under', 'deduct')}
    calc = (f'<section class="section card taxcalc" id="taxcalc" data-r="{esc(json.dumps(R))}" data-s="{esc(json.dumps(S, ensure_ascii=False))}" data-cur="{esc(c["cur"])}">'
            f'<h2>{esc(t["calc"])}</h2><div class="tcg"><label>{esc(t["kind"])}<select id="tck"><option value="crypto">{esc(t["crypto"])}</option><option value="stock">{esc(t["stock"])}</option></select></label>'
            f'<label>{esc(t["buy"])}, {esc(c["cur"])}<input id="tcb" type="number" min="0" step="any" value="1000" inputmode="decimal"></label>'
            f'<label>{esc(t["sell"])}, {esc(c["cur"])}<input id="tcs" type="number" min="0" step="any" value="1500" inputmode="decimal"></label>'
            f'<label>{esc(t["held"])}<input id="tcm" type="number" min="0" step="1" value="6" inputmode="numeric"></label>'
            f'<label id="tcrw" hidden>{esc(t["rate"])}<input id="tcr" type="number" min="0" max="60" step="0.5" inputmode="decimal"></label></div>'
            f'<div class="tco" id="tco" aria-live="polite"></div></section>')
    def block(k):
        r = c[k]
        return (f'<section class="section card"><h2>{esc(t[k])}: {_tax_rate(r, lang)}</h2>'
                f'<ul>{"".join(f"<li>{esc(p)}</li>" for p in L(r.get("points")) or [])}</ul></section>')
    src = ''.join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(x)}</a></li>' for x, u in c.get('src', []))
    others = ' · '.join(f'<a href="{url(lang, "taxes/" + k)}">{v["flag"]} {esc(L(v["name"]))}</a>' for k, v in TAXD.items() if k != cc and lang in v['langs'])
    dmy = '.'.join(reversed(c['checked'].split('-')))
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / <a href="{url(lang, "taxes")}">{esc(t["h1"])}</a> / {esc(nm)}</nav>'
            f'<h1>{c["flag"]} {esc(t["h"].format(c=nm))}</h1><p class="lead">{esc(t["lead"].format(c=nm))}</p>{st}{calc}<div class="taxgrid">{block("crypto")}{block("stock")}</div>'
            f'<section class="section card"><h2>{esc(t["deadline"])}</h2><p>{esc(L(c.get("deadline")))}</p></section>'
            f'<details class="section srcs"><summary>{esc(t["src"])} <span class="muted">({len(c.get("src", []))})</span></summary><ul class="srcl">{src}</ul></details><p class="muted" style="font-size:13px">{esc(t["checked"])}: {dmy}</p>'
            + (f'<p>{esc(t["other"])}: {others}</p>' if others else '') + f'<p class="muted">{esc(t["note"])}</p>{nl_block(lang, "taxes")}{track_cta(lang)}{calc_groups(lang, "taxes")}')
    css = ('<style>.taxst{border:1px solid #f5a52466;background:#f5a5240f;border-radius:12px;padding:10px 14px}.tcg{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}'
           '.tcg label{display:flex;flex-direction:column;gap:6px;font-size:14px;color:var(--muted)}.tcg input,.tcg select{font:inherit;font-size:16px;padding:10px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--text)}'
           '.tco{margin-top:16px;display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px}.tco div{border:1px solid var(--line);border-radius:12px;padding:10px 12px}.tco small{display:block;color:var(--muted)}'
           '.tco b{font-size:20px}.tco .tcn{grid-column:1/-1;border:0;padding:0;color:var(--muted);font-size:14px}</style>')
    title = t['t'].format(c=nm, y=UPDATED[:4]) + ' | ' + BRAND
    return shell(lang, 'taxes/' + cc, title, t['d'].format(c=nm, cr=_tax_rate(c['crypto'], lang), st=_tax_rate(c['stock'], lang)), css + body, {}, ver)


BON3 = {'uk': ('Країна', 'Біржі', 'Умови й виведення', 'Обрати країну', 'Як отримати бонус', 'На що зважати'),
        'ru': ('Страна', 'Биржи', 'Условия и вывод', 'Выбрать страну', 'Как получить бонус', 'На что обратить внимание'),
        'en': ('Country', 'Exchanges', 'Terms and withdrawal', 'Choose a country', 'How to get a bonus', 'Watch out for')}
LANG_CC = {'uk': 'ua', 'ru': 'ua', 'en': 'us'}


def bonuses_page(lang, ver):
    """/bonuses/ v2 (owner 2026-12-22 polish): one country at a time (segmented «country | exchanges» + country picker),
    offers as compact cards in a grid (logo, what you get, friend line, folded terms, one button). Data: data/bonuses.json."""
    t, C = BON[lang], BONUS['countries']
    T3 = BON3.get(lang, BON3['en'])
    home = LANG_CC.get(lang, 'world')
    order = sorted(C, key=lambda c: (c != home, c == 'world', -(len(C[c]['items']))))   # the visitor's country first, «worldwide» last
    n = sum(len(C[c]['items']) for c in order)
    asof = BONUS.get('asof', UPDATED)
    dmy = '.'.join(reversed(asof.split('-')))
    def L(d):
        return d.get(lang) or d.get('en') or next(iter(d.values()))
    def logo(it):
        if it.get('id') == 'inzhur':
            return '<img class="bkic bnl" src="/assets/banks/inzhur.png" alt="" width="40" height="40" loading="lazy">'
        f = BANK_LOGO.get(it['name'])
        if f:
            return f'<img class="bkic bnl" src="/assets/banks/{f}" alt="" width="40" height="40" loading="lazy">'
        return f'<span class="bav bnl" style="background:{esc(it.get("c") or "#3a4150")}">{esc(it.get("a") or it["name"][0])}</span>'
    def item(c, it):
        go = (f'<a class="btn" href="/go/{it["go"]}?from=bonuses-{c}&l={lang}" target="_blank" rel="sponsored noopener">{esc(t["go"])}</a>' if it.get('go')
              else f'<a class="btn" href="{esc(it["url"])}" target="_blank" rel="noopener">{esc(t["go"])}</a>')
        more = f'<a class="bnmore" href="{url(lang, "blog")}{it["more"]}/">{esc(t["more"])}</a>' if it.get('more') and lang in UA_LANGS else ''
        till = '.'.join(reversed(it['until'].split('-'))) if it.get('until') else t['nolimit']
        src = ' · '.join(f'<a href="{esc(u)}" target="_blank" rel="noopener">{esc(ti)}</a>' for ti, u in it.get('src', []))
        rows = ''.join(f'<div><small>{esc(t[k])}</small><p>{esc(L(it[k]))}</p></div>' for k in ('need', 'cash'))
        return (f'<article class="card bn" id="{c}-{it["id"]}"><div class="bnh">{logo(it)}<div><h3>{esc(it["name"])}</h3>'
                f'<small class="muted">{esc(t["until"])}: {esc(till)}</small></div></div>'
                f'<p class="bnyou">{esc(L(it["you"]))}</p><p class="bnfr"><small>{esc(t["friend"])}</small>{esc(L(it["friend"]))}</p>'
                f'<details class="bnd"><summary>{esc(T3[2])}</summary>{rows}<p class="bnsrc">{esc(t["checked"])}: {".".join(reversed(it["checked"].split("-")))} · {src}</p></details>'
                f'<div class="bnb">{go}{more}</div></article>')
    secs = ''.join(f'<section class="section bns" id="bc-{c}" data-c="{c}"><h2>{C[c]["flag"]} {esc(L(C[c]["name"]))}</h2><div class="bng">'
                   + ''.join(item(c, it) for it in sorted(C[c]['items'], key=lambda it: -(it.get('v') or 0))) + '</div></section>' for c in order)
    tx = BONX.get(lang, BONX['en'])
    def xcard(x):
        big = (f'<p class="bnyou big">{esc(tx["upto"])} {_thn(_num(x["max"], 0), lang)} USDT</p>' if x.get('max') else '')
        src = ' · '.join(f'<a href="{esc(u)}" target="_blank" rel="noopener">{esc(ti)}</a>' for ti, u in x.get('src', []))
        lg = f'<img class="bnl" src="{x["logo"]}" alt="" width="40" height="40" loading="lazy">' if x.get('logo') else f'<span class="bav bnl">{esc(x["name"][0])}</span>'
        return (f'<article class="card bn{" hot" if x.get("hot") else ""}"><div class="bnh">{lg}<div><h3>{esc(x["name"])}</h3>'
                + (f'<small class="bnrec">{esc(tx["rec"])}</small>' if x.get('hot') else '') + f'</div></div>{big}<p class="bnfr">{esc(L(x["line"]))}</p>'
                + (f'<details class="bnd"><summary>{esc(t["src"])}</summary><p class="bnsrc">{src}</p></details>' if src else '')
                + f'<div class="bnb"><a class="btn" href="/go/{x["go"]}?from=bonuses-x&l={lang}" target="_blank" rel="sponsored noopener">{esc(t["go"])}</a></div></article>')
    xs = BONUS.get('exchanges', [])
    if xs:
        secs += (f'<section class="section bns" id="bc-x" data-c="x"><h2>{esc(tx["ex"])}</h2><p class="muted bnnote">{esc(tx["note"])}</p><div class="bng">'
                 + ''.join(xcard(x) for x in sorted(xs, key=lambda x: (not x.get('hot'), -(x.get('max') or 0)))) + '</div></section>')
        n += len(xs)
    opts = ''.join(f'<option value="{c}"{" selected" if c == order[0] else ""}>{C[c]["flag"]} {esc(L(C[c]["name"]))} ({len(C[c]["items"])})</option>' for c in order)
    tools = (f'<div class="bntools" hidden><div class="seg" id="bnseg"><button type="button" class="on" data-k="c">{esc(T3[0])}</button>'
             + (f'<button type="button" data-k="x">{esc(T3[1])} <small>{len(xs)}</small></button>' if xs else '') + '</div>'
             f'<label class="bnsel"><span class="sr">{esc(T3[3])}</span><select id="bnsel" aria-label="{esc(T3[3])}">{opts}</select></label></div>')
    how = f'<div class="card bnin"><h2>{esc(T3[4])}</h2><ol>' + ''.join(f'<li>{esc(x)}</li>' for x in t['how']) + '</ol></div>'
    warn = (f'<div class="card bnin"><h2>{esc(T3[5])}</h2><ul>' + ''.join(f'<li>{esc(x)}</li>' for x in t['warn']) + '</ul>'
            f'<p><a href="https://t.me/WhatIfStack" target="_blank" rel="noopener">{esc(t["suggest"])}</a></p></div>')
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / {esc(t["nav"])}</nav><h1>{esc(t["h1"].format(n=n))}</h1>'
            f'<p class="lead">{esc(t["lead"])}</p><p class="muted bnupd">{esc(t["upd"])}: {dmy}</p>{tools}{secs}<section class="section bninfo">{how}{warn}</section>')
    return shell(lang, 'bonuses', t['title'].format(y=asof[:4], n=n) + ' | ' + BRAND, t['d'].format(d=dmy), body, {}, ver)
for _c in ('ua',):
    _f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'deposits', _c + '.json')
    if os.path.exists(_f):
        DEPO[_c] = json.load(open(_f, encoding='utf-8'))


BANK_LOGO = json.load(open(os.path.join(ROOT, 'data', 'bank_logos.json'), encoding='utf-8')) if os.path.exists(os.path.join(ROOT, 'data', 'bank_logos.json')) else {}
DEP2 = {'uk': dict(best_uah='Найвища ставка в гривні', best_usd='Найвища ставка в доларі', nbu='Облікова ставка НБУ', since='з', all='Показати всі банки', less='Згорнути',
                   rate='Ставка, % річних', net='Чистими після податку', bank='Банк', ovdp='ОВДП у гривні', ovdp_n='без податку'),
        'ru': dict(best_uah='Максимальная ставка в гривне', best_usd='Максимальная ставка в долларе', nbu='Учётная ставка НБУ', since='с', all='Показать все банки', less='Свернуть',
                   rate='Ставка, % годовых', net='Чистыми после налога', bank='Банк', ovdp='ОВДП в гривне', ovdp_n='без налога')}


def bank_ic(name):
    f = BANK_LOGO.get(name)
    if f:
        return f'<img class="bkic" src="/assets/banks/{f}" alt="" width="28" height="28" loading="lazy">'
    h = int(hashlib.md5(name.encode()).hexdigest()[:6], 16)
    return f'<span class="bkic bki" style="background:hsl({h % 360} 45% 38%)">{esc(name.strip()[:1].upper())}</span>'


def deposits_page(lang, ver):
    """/deposits-ukraine/ (uk, ru): bank deposit rates table + after-tax calculator + deposit vs OVDP (owner 2026-11-20; template for other countries)."""
    D, t = DEPO['ua'], DEP[lang]
    B = [b for b in D['banks'] if b['uah'][0]]
    n = len(D['banks'])
    mx = max(b['uah'][0] for b in B)
    mu = max((b['usd'][0] or 0) for b in D['banks'])
    y, mo = int(D['asof'][:4]), int(D['asof'][5:7])
    fmt = lambda v: (f'{v:.2f}'.rstrip('0').rstrip('.') if v is not None else '—').replace('.', ',')
    net = fmt(round(mx * (1 - D['tax'] / 100), 2))
    top = ', '.join(b['n'] for b in sorted(B, key=lambda b: -b['uah'][0])[:3])
    F = dict(m=f'{DEP_M[lang][mo - 1]} {y}', n=n, mx=fmt(mx), mu=fmt(mu), avg=fmt(D['uird12']), nbu=fmt(D['nbu']), net=net, ovdp=fmt(D['ovdp']['uah']), top=top, p=D['period'])
    tf = lambda x: x.format(**F)
    kt = '<blockquote class="kt"><b>' + esc(t['kt']) + '</b><ul>' + ''.join(f'<li>{esc(tf(x))}</li>' for x in t['kts']) + '</ul></blockquote>'
    def table(key, cap):
        rows = sorted([b for b in D['banks'] if b[key][0] is not None or any(b[key])], key=lambda b: -(b[key][0] or 0))
        th = ''.join(f'<th class="{"l" if i == 0 else ""}">{esc(h)}</th>' for i, h in enumerate(t['th']))
        tb = ''.join(f'<tr><td class="l"><b>{esc(b["n"])}</b>{"*" if b["cond"] else ""}</td>' + ''.join(f'<td class="num{" best" if j == 0 and v is not None and v >= (mx if key == "uah" else mu) else ""}" data-u="{v if v is not None else -1}">{fmt(v)}</td>' for j, v in enumerate(b[key])) + '</tr>' for b in rows)
        return f'<section class="section"><h2>{esc(cap)}</h2><div class="tw"><table class="mt deptab"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div><p class="muted" style="font-size:13px">{esc(t["cond"])}</p></section>'
    t2 = DEP2.get(lang, DEP2['uk'])
    def best(key):
        bb = max(D['banks'], key=lambda b: b[key][0] or 0)
        return bb, bb[key][0]
    bu, vu = best('uah'); bd, vd = best('usd')
    stats = ('<div class="depstats">'
             f'<div class="card dps"><small>{esc(t2["best_uah"])}</small><b>{fmt(vu)}%</b><span>{bank_ic(bu["n"])}{esc(bu["n"])} · 12 {esc(t["m"])}</span></div>'
             f'<div class="card dps"><small>{esc(t2["best_usd"])}</small><b>{fmt(vd)}%</b><span>{bank_ic(bd["n"])}{esc(bd["n"])} · 12 {esc(t["m"])}</span></div>'
             f'<div class="card dps"><small>{esc(t2["ovdp"])}</small><b>{fmt(D["ovdp"]["uah"])}%</b><span>{esc(t2["ovdp_n"])}</span></div>'
             f'<div class="card dps"><small>{esc(t2["nbu"])}</small><b>{fmt(D["nbu"])}%</b><span>{esc(t2["since"])} {esc(".".join(reversed(str(D.get("nbu_from", "")).split("-"))))}</span></div></div>')
    rows_ = []
    for b in D['banks']:
        u_, d_ = [x if x is not None else -1 for x in b['uah']], [x if x is not None else -1 for x in b['usd']]
        rows_.append(f'<tr data-uah="{",".join(map(str, u_))}" data-usd="{",".join(map(str, d_))}"><td class="n"></td><td class="l"><span class="bkn">{bank_ic(b["n"])}<b>{esc(b["n"])}</b>{"<sup>*</sup>" if b["cond"] else ""}</span></td>'
                     f'<td class="num r"></td><td class="num nt hide-sm"></td></tr>')
    terms_t = ''.join(f'<button type="button" data-t="{i}"{" class=on" if k == 12 else ""}>{k} {esc(t["m"])}</button>' for i, k in ((3, 3), (2, 6), (0, 12)))
    rates = (f'<section class="section deprates" id="deprates" data-tax="{D["tax"]}" data-all="{esc(t2["all"])}" data-less="{esc(t2["less"])}">'
             f'<div class="dptool"><div class="seg" id="drc"><button type="button" class="on" data-c="uah">₴ UAH</button><button type="button" data-c="usd">$ USD</button></div>'
             f'<div class="seg" id="drt">{terms_t}</div></div>'
             f'<div class="tw"><table class="mt deptab2"><thead><tr><th class="n">#</th><th class="l">{esc(t2["bank"])}</th><th>{esc(t2["rate"])}</th><th class="hide-sm">{esc(t2["net"])}</th></tr></thead><tbody>{"".join(rows_)}</tbody></table></div>'
             f'<button type="button" class="btn ghost dpmore" id="dpmore">{esc(t2["all"])}</button><p class="muted" style="font-size:13px">{esc(t["cond"])}</p></section>')
    opts = ''.join(f'<option value="{b["n"]}">{esc(b["n"])}</option>' for b in sorted(B, key=lambda b: -b['uah'][0]))
    terms = ''.join(f'<button type="button" data-v="{k}"{" class=on" if k == 12 else ""}>{k} {esc(t["m"])}</button>' for k in (3, 6, 9, 12))
    left = (f'<section class="card icl"><h2>🧮 {esc(t["calc"])}</h2>{_cnum("dpa", t["amt"], 100000, "")}'
            f'<div class="f">{esc(t["ccy"])}<div class="seg full" id="dpc"><button type="button" class="on" data-v="uah">₴ UAH</button><button type="button" data-v="usd">$ USD</button></div></div>'
            f'<div class="f">{esc(t["term"])}<div class="seg full" id="dpt">{terms}</div></div>'
            f'<label class="f">{esc(t["bank"])}<div class="inp"><select id="dpb">{opts}<option value="">{esc(t["own"])}</option></select></div></label>'
            f'{_cnum("dpr", t["rate"], mx, "%", " step=0.01")}{_cnum("dpi", t["infl"], D["infl"], "%", " step=0.1")}</section>')
    right = (f'<section class="card icr2"><div class="icsum"><div class="kv big"><span>💰 {esc(t["r_net"])}</span><b class="good" id="dp_n">—</b></div>'
             f'<div class="kv"><span>{esc(t["r_gross"])}</span><b id="dp_g">—</b></div><div class="kv"><span>{esc(t["r_tax"])}</span><b class="bad" id="dp_t">—</b></div>'
             f'<div class="kv"><span>{esc(t["r_end"])}</span><b id="dp_e">—</b></div><div class="kv"><span>{esc(t["r_eff"])}</span><b id="dp_r">—</b></div>'
             f'<div class="kv"><span>🏛️ {esc(t["r_ovdp"])}</span><b id="dp_o">—</b></div><div class="kv"><span>{esc(t["r_real"])}</span><b id="dp_x">—</b></div></div>'
             f'<div class="icbox" style="margin-top:14px"><h3>📊 {esc(t["hist_h"])}</h3><div id="dp_h"></div><p class="muted icnote2">{esc(t["hist_n"])}</p></div></section>')
    lk = [(url(lang, 'ovdp'), '🧮', t['links'][0]), (url(lang, 'ovdp/brokers'), '🏦', t['links'][1]), (url(lang, 'me') + '#bonds', '🏛️', t['links'][2]), (url(lang, 'compare'), '⚖️', t['links'][3])]
    links = '<section class="section"><div class="hgrid">' + ''.join(f'<a class="card hcard" href="{u_}"><span>{ic}</span><b>{esc(x)}</b></a>' for u_, ic, x in lk) + '</div></section>'
    vs = f'<details class="section card dpd"><summary><h2>{esc(t["vs_h"])}</h2></summary>' + ''.join(f'<p>{esc(x)}</p>' for x in t['vs']) + '</details>'
    g = f'<details class="section card dpd"><summary><h2>{esc(t["g_h"])}</h2></summary><p>{esc(t["g"])}</p></details>'
    faq = [(tf(q_), tf(a_)) for q_, a_ in t['faq']]
    src = (f'<details class="section srcs"><summary>{esc(t["src"])} <span class="muted">({len(D["src"])})</span></summary><ul class="srcl">' + ''.join(f'<li><a href="{esc(u_)}" target="_blank" rel="nofollow noopener">{esc(n_)}</a></li>' for n_, u_ in D['src'])
           + f'</ul></details><p class="muted" style="font-size:13px">{esc(tf(t["asof"]))}</p>')
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / {esc(t["nav"])}</nav><h1>{esc(tf(t["h1"]))}</h1><p class="lead">{esc(tf(t["lead"]))}</p>{stats}'
            + rates + f'{kt}<div class="icgrid2 depcalc">{left}{right}</div>' + vs + g + inzhur_card(lang, 'deposits') + links + _ua_faq_html(faq) + src)
    cfg = dict(dep=dict(banks={b['n']: [b['uah'], b['usd']] for b in D['banks']}, tax=D['tax'], ovdp=D['ovdp'], code='UAH'))
    ti = tf(t['title']).replace(F['m'], f'{DEP_MT[lang][mo - 1]} {y}')
    return shell(lang, 'deposits-ukraine', ti + ' | ' + BRAND, tf(t['d']), body, cfg, ver, [_ua_faq(lang, faq)])


def ovdp_brokers_page(lang, ver):
    t = OBT[lang]
    n = len(OB)
    rows = ''
    for k, b in enumerate(_ob_rank(), 1):
        L = b[lang]
        rows += (f'<tr><td class="l n">{k}</td><td class="l"><a class="obn obn2" href="{url(lang, "ovdp/brokers/" + b["id"])}">{bank_ic(b["name"])}<span><b>{esc(b["name"])}</b><small>{esc(t["kinds"][b["kind"]])} · {esc(L["short"])}</small></span></a></td>'
                 f'<td class="l obfee">{esc(L["fee"])}</td><td>{_ccy_badges(b["ccy"])}</td><td class="num hide-sm">{"≈" + str(b["issues"]) if b["issues"] else "—"}</td>'
                 f'<td class="num"><span class="obsc {"hi" if b["score"] >= 8.5 else "md" if b["score"] >= 7.5 else "lo"}">{b["score"]:.1f}</span></td><td class="hide-sm"><a class="calc" href="{url(lang, "ovdp/brokers/" + b["id"])}">{esc(t["more"])} →</a></td></tr>')
    th = ''.join(f'<th class="{c}">{esc(h)}</th>' for h, c in zip(t['th'], ['l n', 'l', 'l', '', 'hide-sm', '', 'hide-sm']))
    kt = '<blockquote class="kt"><b>' + esc(t['kt']) + '</b><ul>' + ''.join(f'<li>{esc(x)}</li>' for x in t['kts']) + '</ul></blockquote>'
    port = (f'<section class="section obport"><div class="hgrid"><a class="card hcard" href="{url(lang, "ovdp")}"><span>🧮</span><b>{esc(t["calc"])}</b></a>'
            f'<a class="card hcard" href="{url(lang, "deposits-ukraine")}"><span>💰</span><b>{esc(DEP[lang]["nav"])}</b></a>'
            f'<a class="card hcard" href="{url(lang, "me")}#bonds"><span>🏛️</span><b>{esc(t["port"])}</b><small>{esc(t["port_d"])}</small></a>'
            f'<a class="card hcard" href="{url(lang, "buy-stocks-ukraine")}"><span>🇺🇦</span><b>{esc(BUYG[lang]["nav"])}</b></a>'
            f'<a class="card hcard" href="{url(lang, "bonuses")}"><span>🎁</span><b>{esc(BON[lang]["nav"])}</b></a></div></section>')
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / <a href="{url(lang, "ovdp")}">{esc(OV[lang]["nav"])}</a> / {esc(t["nav"])}</nav>'
            f'<h1>{esc(t["h1"].format(n=n))}</h1><p class="lead">{esc(t["lead"])}</p>{kt}'
            f'<section class="section"><div class="tw"><table class="mt obt"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div></section>'
            f'<section class="section card"><h2>{esc(t["how"])}</h2><p>{esc(t["howt"])}</p></section>{track_cta(lang)}{_hcards_to_list(lang, port)}{inzhur_card(lang, "ovdp-brokers")}'
            f'{_ua_faq_html(t["faq"])}{_ua_src(lang, t["src"], UA_SRC)}')
    il = {"@context": "https://schema.org", "@type": "ItemList", "name": t['h1'].format(n=n),
          "itemListElement": [{"@type": "ListItem", "position": k, "name": b['name'], "url": SITE + url(lang, 'ovdp/brokers/' + b['id'])} for k, b in enumerate(_ob_rank(), 1)]}
    return shell(lang, 'ovdp/brokers', t['title'].format(n=n) + ' | ' + BRAND, t['d'], body, {'_sec': 'ovdp'}, ver, [il, _ua_faq(lang, t['faq'])])


def ovdp_broker_page(lang, b, ver):
    t, L = OBT[lang], b[lang]
    nm_ = b['name']
    rank = [x['id'] for x in _ob_rank()].index(b['id']) + 1
    tiles = [(t['tiles'][0], L['fee']), (t['tiles'][1], ' '.join(b['ccy'].split())), (t['tiles'][2], f'≈{b["issues"]}' if b['issues'] else '—'),
             (t['tiles'][3], t['kinds'][b['kind']]), (t['tiles'][4], f'{b["score"]:.1f} / 10 · #{rank}')]
    tl = '<div class="ktiles obtiles">' + ''.join(f'<div class="ks"><span>{esc(k)}</span><b title="{esc(v)}">{esc(v)}</b></div>' for k, v in tiles) + '</div>'
    steps = t['st_' + b['kind']]
    st = '<ol class="obsteps">' + ''.join(f'<li>{esc(x.format(name=nm_))}</li>' for x in steps) + '</ol>'
    li = lambda xs, c: f'<ul class="{c}">' + ''.join(f'<li>{esc(x)}</li>' for x in xs) + '</ul>'
    others = [x for x in _ob_rank() if x['id'] != b['id']][:5]
    vs = ''.join(f'<tr><td class="l"><a class="obn obn2" href="{url(lang, "ovdp/brokers/" + x["id"])}">{bank_ic(x["name"])}<b>{esc(x["name"])}</b></a></td><td class="l">{esc(x[lang]["fee"])}</td><td>{_ccy_badges(x["ccy"])}</td><td class="num"><span class="obsc {"hi" if x["score"] >= 8.5 else "md" if x["score"] >= 7.5 else "lo"}">{x["score"]:.1f}</span></td></tr>' for x in others)
    faq = [(t['b_h1'].format(name=nm_) + '?', ' '.join(s.format(name=nm_) for s in steps)), (t['tiles'][0] + ' — ' + nm_ + '?', L['fee'] + '. ' + L['short'])]
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / <a href="{url(lang, "ovdp/brokers")}">{esc(t["nav"])}</a> / {esc(nm_)}</nav>'
            f'<h1>{esc(t["b_h1"].format(name=nm_))}</h1><p class="lead">{esc(L["short"].rstrip(".") + ".")} {esc(L["who"])}</p>{tl}'
            f'<section class="section card"><h2>{esc(t["steps"])}</h2>{st}<div class="obcta"><a class="btn" href="{url(lang, "me")}?bb={b["id"]}#bonds">🏛️ {esc(t["port"])}</a>'
            + (f'<a class="btn ghost" href="/go/{OB_GO[b["id"]][0]}?from=ovdp-{b["id"]}&l={lang}" target="_blank" rel="sponsored noopener">{esc(OB_GO[b["id"]][1][lang])} ↗</a>' if b['id'] in OB_GO else f'<a class="btn ghost" href="{esc(b["site"])}" target="_blank" rel="nofollow noopener">{esc(t["site"].format(name=nm_))} ↗</a>') + '</div></section>'
            f'<section class="section"><div class="obpc"><div class="card"><h2>👍 {esc(t["pros"])}</h2>{li(L["pros"], "good")}</div><div class="card"><h2>⚠️ {esc(t["cons"])}</h2>{li(L["cons"], "")}</div></div>'
            f'<div class="card" style="margin-top:12px"><h2>{esc(t["who"])}</h2><p>{esc(L["who"])}</p></div></section>'
            f'<section class="section"><h2>{esc(t["vs"])}</h2><div class="tw"><table class="mt obt"><tbody>{vs}</tbody></table></div><p><a class="calc" href="{url(lang, "ovdp/brokers")}">{esc(t["all"])} →</a></p></section>'
            f'<section class="section"><div class="hgrid"><a class="card hcard" href="{url(lang, "ovdp")}"><span>🧮</span><b>{esc(t["calc"])}</b></a><a class="card hcard" href="{url(lang, "buy-stocks-ukraine")}"><span>🇺🇦</span><b>{esc(BUYG[lang]["nav"])}</b></a></div></section>'
            f'{_ua_faq_html(faq)}{_ua_src(lang, t["src"], UA_SRC)}')
    body = _tidy_body(lang, body).replace('<h1>', f'<h1 class="obh1">{bank_ic(b["name"])}', 1)
    return shell(lang, 'ovdp/brokers/' + b['id'], t['b_title'].format(name=nm_) + ' | ' + BRAND, t['b_d'].format(name=nm_, fee=L['fee'], ccy=', '.join(b['ccy'].split())),
                 body, {'_sec': 'ovdp'}, ver, [_ua_faq(lang, faq)])


def _dca_month(aid, months, amt):
    P = A[aid]
    s0, e = ym2i(P['start']), ym2i(P['end'])
    st = max(END_I - months, s0)
    units = inv = 0.0
    for i in range(st, e + 1):
        units += amt / P['p'][i - s0]
        inv += amt
    return inv, units * P['p'][e - s0], st


def buyg_page(lang, ver):
    t = BUYG[lang]
    li = lambda xs: '<ul>' + ''.join(f'<li>{esc(x)}</li>' for x in xs) + '</ul>'
    kt = '<blockquote class="kt"><b>' + esc(t['kt']) + '</b><ul>' + ''.join(f'<li>{esc(x)}</li>' for x in t['kts']) + '</ul></blockquote>'
    live = ''
    for aid in ('spy', 'qqq', 'aapl', 'nvda'):
        if aid not in A or len(A[aid]['p']) < 61:
            continue
        inv, val, st = _dca_month(aid, 60, 100)
        y, m = divmod(st, 12)
        live += (f'<a class="card obl" href="{aurl(lang, aid)}">{icon(A[aid])}<span><b>{esc(nm(A[aid], lang))}</b><small>{esc(t["live_t"].format(since=mlabel(f"{y}-{m + 1:02d}", lang), amt="$100", name=A[aid]["tk"], val=money(val, "USD"), inv=money(inv, "USD")))}</small></span>'
                 f'<em class="{cls(val / inv - 1)}">{pct(val / inv - 1)}</em></a>')
    brows = ''.join(f'<tr><td class="l"><b>{esc(k)}</b></td><td class="l">{esc(f)}</td><td class="l">{esc(i)}</td></tr>' for k, f, i in t['brows'])
    btab = (f'<div class="tw"><table class="mt bgt"><thead><tr>' + ''.join(f'<th class="l">{esc(h)}</th>' for h in t['bth']) + f'</tr></thead><tbody>{brows}</tbody></table></div>'
            f'<div class="obcta"><a class="btn" href="/go/freedom24?from=ua-guide&l={lang}" target="_blank" rel="sponsored noopener">{esc(t["cta_f"])} ↗</a>'
            f'<a class="btn ghost" href="https://www.interactivebrokers.com" target="_blank" rel="nofollow noopener">{esc(t["cta_i"])} ↗</a></div>'
            f'<p class="muted" style="font-size:12px">Freedom24 — {esc(t["aff"])}.</p>')
    links = ''.join(f'<a class="card hcard" href="{url(lang, k)}"><span>{ic}</span><b>{esc(t["ln"][k])}</b></a>' for k, ic in t['links'] if k in t['ln'] and has_page(lang, k))
    body = (f'<article class="art guide"><nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / {esc(t["nav"])}</nav><h1>{esc(t["h1"])}</h1>'
            f'<p class="lead">{esc(t["lead"])}</p>{kt}'
            + (f'<section class="section"><h2>📈 {esc(t["live"])}</h2><div class="obgrid">{live}</div></section>' if live else '')
            + f'<div class="artbody"><h2>{esc(t["s1"])}</h2><p>{esc(t["s1p"])}</p>{btab}'
            f'<h2>{esc(t["s2"])}</h2>{li(t["s2l"])}<h2>{esc(t["s3"])}</h2><p>{esc(t["s3p"])}</p>'
            f'<h2>{esc(t["s4"])}</h2><p>{esc(t["s4p"])}</p><p><a class="calc" href="{url(lang, "compare")}">{esc(t["s4l"])} →</a></p>'
            f'<h2>{esc(t["s5"])}</h2>{li(t["s5l"])}<h2>{esc(t["err"])}</h2>{li(t["errl"])}</div>'
            f'{inzhur_card(lang, "ua-guide")}<section class="section"><h2>{esc(t["next_"])}</h2><div class="hgrid">{links}</div></section>'
            f'{_ua_faq_html(t["faq"])}{_ua_src(lang, t["src"], BUYG_SRC)}<p class="note">{esc(t["note"])}</p></article>')
    art = {"@context": "https://schema.org", "@type": "Article", "headline": t['h1'], "description": t['d'], "inLanguage": TR[lang]['loc'], "dateModified": UPDATED[:10],
           "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}}
    body = _tidy_body(lang, body)
    return shell(lang, 'buy-stocks-ukraine', t['title'] + ' | ' + BRAND, t['d'], body, {}, ver, [art, _ua_faq(lang, t['faq'])])


# search aliases: local names / transliterations people type (uk, ru, pl, de...)
ALIAS = {
    'btc': 'біткоїн біткоін біткойн биткоин биткойн бітка битка bitcoin', 'eth': 'ефір ефіріум етеріум эфир эфириум эфириум ether',
    'sol': 'солана', 'xrp': 'ріпл рипл', 'doge': 'доге дог догекоїн догикоин', 'ada': 'кардано', 'bnb': 'бнб бінанс бинанс',
    'trx': 'трон', 'ton': 'тон', 'ltc': 'лайткоїн лайткоин', 'dot': 'полкадот', 'link': 'чейнлінк чейнлинк', 'avax': 'аваланч',
    'usdt': 'тезер тетер', 'shib': 'шиба', 'pepe': 'пепе',
    'aapl': 'епл еппл епл апл эпл эппл айфон', 'msft': 'майкрософт мікрософт', 'nvda': 'нвідіа нвидиа нвідія нвидия', 'tsla': 'тесла',
    'amzn': 'амазон', 'googl': 'гугл google alphabet', 'goog': 'гугл google', 'meta': 'мета фейсбук facebook', 'nflx': 'нетфлікс нетфликс',
    'amd': 'амд', 'intc': 'інтел интел', 'tsm': 'тсмс', 'pltr': 'палантир', 'ko': 'кока-кола кока кола', 'pep': 'пепсі пепси',
    'spy': 'с&п sp500 с&п500 снп s&p500 сп500', 'qqq': 'насдак nasdaq', 'vt': 'весь світ world',
    'gold': 'золото gold злото xau', 'silver': 'срібло серебро silver srebro', 'platinum': 'платина', 'copper': 'мідь медь',
    'wti': 'нафта нефть oil ропа', 'brent': 'брент нафта нефть', 'natgas': 'газ gas', 'wheat': 'пшениця пшеница', 'coffee': 'кава кофе',
}


def calc_block(lang):
    u = TR[lang]['ui']
    return f"""<div id="calc">
<div class="card">
  <div class="seg modeseg" id="mode"><button data-v="dca" class="on">{u['x_mode_dca']}</button><button data-v="lump">{u['x_mode_lump']}</button></div>
  <div class="controls">
    <div><label class="f">{u['amount']}</label><div class="inp"><span>$</span><input id="amt" type="number" min="1" step="1" value="{AMOUNT}" aria-label="{u['amount']}"></div></div>
    <div id="freqbox"><label class="f">{u['freq']}</label><div class="seg" id="freq"><button data-v="d" class="on">{u['daily']}</button><button data-v="w">{u['weekly']}</button><button data-v="m">{u['monthly']}</button></div></div>
    <div><label class="f">{u['since']}</label><div class="inp"><select id="since" aria-label="{u['since']}"></select></div></div>
  </div>
  <label class="f">{u['onchart']}</label>
  <div class="chips" id="chips"></div>
  <div class="picker" id="picker"><div class="filter">{SEARCH_ICON}<input id="pq" type="search" autocomplete="off"></div><div class="pool" id="pool"></div></div>
</div>
<div class="hero" id="hero"></div>
<div class="card chartcard" id="chartcard"><div class="charthead"><h2>{u['chartTitle']}</h2><button class="toggle" id="logBtn">{u['log']}</button></div><div id="chart"></div><div class="tip" id="tip"></div></div>
<div class="card section"><div style="overflow-x:auto"><table class="rt" id="rt"></table></div>
<div class="share"><p id="shareText"></p><button class="btn ghost" id="copyBtn">{u['copy']}</button></div></div>
</div>"""


def mkt_of(aid):
    """(market cap USD, 24h volume USD, 7-day change, 7-day sparkline) for the market columns of the tables."""
    a = A[aid]
    if a['cat'] == 'crypto':
        mc, vol = a.get('mcap'), a.get('vol')
    else:
        mc, vol = (lc_universe().get(aid) or {}).get('mcap') if a['cat'] == 'stock' else None, None
    return mc, vol, a.get('c7'), a.get('s7')


def row_html_dca(aid, lang, n):
    a, m = A[aid], METRICS[aid]
    href = aurl(lang, aid)
    return (f'<tr><td class="l n hide-sm">{n}</td><td class="l"><a class="asset" href="{href}">{icon(a)}<span><span class="nm">{esc(nm(a, lang))}</span>'
            f'<span class="tk">{esc(a["tk"])}{'<i class="enb" title="English">EN</i>' if lang != 'en' and not has_page(lang, aid) else ''}</span></span></a></td><td class="hide-sm"></td><td class="num" data-p="{aid}">{price(m["price"])}</td>'
            f'<td class="num {cls(m["chg"])}" data-c="{aid}">{pct(m["chg"])}</td>{to_rec_td(aid, ' hide-sm')}'
            f'<td class="num hide-sm {cls(m["r3"])}">{pct(m["r3"])}</td><td><span class="pill {cls(m["r5"])}">{pct(m["r5"])}</span></td>'
            f'<td class="hide-sm">{spark(m["spark"], 150, 44)}</td><td class="hide-sm"><a class="calc" href="{href}">→</a></td></tr>')


def row_html(aid, lang, n):
    a, m = A[aid], METRICS[aid]
    href = aurl(lang, aid)
    mc, vol, c7, s7 = mkt_of(aid)
    return (f'<tr><td class="l n hide-sm">{n}</td><td class="l"><a class="asset" href="{href}">{icon(a)}<span><span class="nm">{esc(nm(a, lang))}</span>'
            f'<span class="tk">{esc(a["tk"])}{'<i class="enb" title="English">EN</i>' if lang != 'en' and not has_page(lang, aid) else ''}</span></span></a></td><td class="hide-sm"></td><td class="num" data-p="{aid}">{price(m["price"])}</td>'
            f'<td class="num {cls(m["chg"])}" data-c="{aid}">{pct(m["chg"])}</td><td class="num hide-sm {cls(c7)}">{pct(c7) if c7 is not None else "—"}</td>{to_rec_td(aid, ' hide-sm')}'
            f'<td class="num hide-sm">{fbig(mc) if mc else "—"}</td><td class="num hide-md">{fbig(vol) if vol else "—"}</td>'
            f'<td class="hide-sm">{spark(s7 or m["spark"], 150, 44)}</td><td class="hide-sm"><a class="calc" href="{href}">→</a></td></tr>')


def table_block(lang, ids, title=None, interactive=True, start=0, dca=False):
    u, k = TR[lang]['ui'], MKT[lang]
    rc = f'<span title="{esc(ATHC[lang][1])}">{esc(ATHC[lang][0])}</span>'   # owner 2026-12-03: «to the record» instead of «DCA 1 year»
    if dca:   # the home table keeps its approved DCA columns
        head = ['#', u['name'], '', u['price'], u['chg'], rc, u['d3'], u['d5'], u['spark'], '']
        hc = ['l n hide-sm', 'l', 'hide-sm', '', '', 'hide-sm', 'hide-sm', '', 'hide-sm', 'hide-sm']
        row_html = row_html_dca
    else:
        head = ['#', u['name'], '', u['price'], u['chg'], k['d7'], rc, k['mcap'], k['vol'], k['k7'], '']
        hc = ['l n hide-sm', 'l', 'hide-sm', '', '', 'hide-sm', 'hide-sm', 'hide-sm', 'hide-md', 'hide-sm', 'hide-sm']
        row_html = globals()['row_html']
    th = ''.join(f'<th class="{c}">{h}</th>' for h, c in zip(head, hc))
    rows = ''.join(row_html(aid, lang, start + k + 1) for k, aid in enumerate(ids))
    ttl = f'<h2>{title}</h2>' if title else ''
    if interactive == 'top':
        rows = ''.join(row_html(aid, lang, k + 1) for k, aid in enumerate(ids[:10]))
        rows2 = ''.join(row_html(aid, lang, k + 11) for k, aid in enumerate(ids[10:]))
        top = f'<div class="tw"><table class="mt"><thead id="mthead"><tr>{th}</tr></thead><tbody id="mt">{rows}</tbody></table><div id="mttop"></div></div>'
        rest = (f'<section class="section" id="rank2"><h2>{title}</h2><div class="tw"><table class="mt"><thead id="mthead2"><tr>{th}</tr></thead>'
                f'<tbody id="mt2">{rows2}</tbody></table><div id="mtmore"></div></div></section>')
        return top, rest
    if interactive:
        return f'{ttl}<div class="tw"><table class="mt"><thead id="mthead"><tr>{th}</tr></thead><tbody id="mt">{rows}</tbody></table><div id="mtmore"></div></div>'
    return f'{ttl}<div class="tw"><table class="mt"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>'


def best_by(key, ids):
    return sorted([i for i in ids if METRICS[i][key] is not None], key=lambda i: -METRICS[i][key])


def hl_card(lang, aid, label, key, sub):
    m = METRICS[aid]
    sub_ = sub if label == nm(A[aid], lang) else f'{esc(nm(A[aid], lang))} · {sub}'   # no name twice (owner 2026-11-28: coin avatars on the movers cards)
    ch = m.get('chg')   # owner 2026-12-02: richer cards — big icon, live price, 24h chip, bigger chart
    return (f'<a class="card hlc2" href="{aurl(lang, aid)}" data-hk="{key}" data-aid="{aid}"><div class="k">{icon(A[aid], True)}<span class="kn"><b>{esc(label)}</b><small>{esc(A[aid]["tk"])}</small></span></div>'
            f'<div class="hlrow"><div class="v {cls(m[key])}">{pct(m[key])}</div><div class="hlpr"><span data-p="{aid}">{price(m["price"]) if m.get("price") else ""}</span>'
            + (f'<em class="{cls(ch)}">24h {pct(ch)}</em>' if ch is not None and key != 'chg' else '') + f'</div></div>'
            f'<div class="s">{sub_}</div><div class="hlsp">{spark(m["spark"], 240, 56)}</div></a>')


TEN = '<em>$10</em>'


def big_usd(v):
    if v is None:
        return '—'
    w = NUMFMT[CUR_FMT[0]][3]
    if v >= 1e12:
        return _money(_num(v / 1e12, 2) + NBSP + w[3])
    if v >= 1e9:
        return _money(_num(v / 1e9, 1) + NBSP + w[2])
    return _money(_num(v / 1e6, 1) + NBSP + w[1])   # small caps: «28,4 млн $», not «0,0 млрд $»


def mini_row(lang, aid, val_html):
    a = A[aid]
    return (f'<a class="mrow" href="{aurl(lang, aid)}">{icon(a)}<span class="mn"><b>{esc(a["tk"])}</b><span>{esc(nm(a, lang))}</span></span>'
            f'<span class="mp" data-p="{aid}">{price(METRICS[aid]["price"])}</span>{val_html}</a>')


def fng_gauge(v):
    import math
    if v is None:
        return ''
    ang = math.pi * (1 - v / 100)
    x, y = 100 + 78 * math.cos(ang), 100 - 78 * math.sin(ang)
    segs = ''
    cols = ['#e5484d', '#f59e0b', '#eab308', '#84cc16', '#14a44d']
    for k in range(5):
        a0, a1 = math.pi * (1 - k / 5), math.pi * (1 - (k + 1) / 5)
        x0, y0, x1, y1 = 100 + 78 * math.cos(a0), 100 - 78 * math.sin(a0), 100 + 78 * math.cos(a1), 100 - 78 * math.sin(a1)
        segs += f'<path d="M{x0:.1f} {y0:.1f} A78 78 0 0 1 {x1:.1f} {y1:.1f}" stroke="{cols[k]}" stroke-width="14" fill="none" stroke-linecap="butt"/>'
    return (f'<svg viewBox="0 0 200 110" width="180" height="99" id="fngsvg">{segs}'
            f'<circle id="fngdot" cx="{x:.1f}" cy="{y:.1f}" r="8" fill="#fff" stroke="#161a23" stroke-width="3"/></svg>')


def fng_label(lang, v):
    labs = TR[lang]['w']['fng_l'].split('|')
    return labs[0 if v < 25 else 1 if v < 45 else 2 if v < 56 else 3 if v < 76 else 4]


def brief_block(lang):
    """«Market in 60 seconds»: a short daily summary built from our own data (no third-party text)."""
    b, S, w = BR[lang], TR[lang], TR[lang]['w']
    ch = lambda i: METRICS[i]['chg'] if i in A and METRICS.get(i) and METRICS[i]['chg'] is not None else None
    def chip(i, label=None):
        if ch(i) is None: return ''
        return (f'<a class="bchip" href="{aurl(lang, i)}">{icon(A[i])}<span class="bn">{esc(label or nm(A[i], lang))}</span>'
                f'<b data-p="{i}">{price(METRICS[i]["price"])}</b><span class="{cls(ch(i))}" data-c="{i}">{pct(ch(i))}</span></a>')
    c, st = ch('btc'), ch('spy')
    if c is None or st is None: return ''
    verdict = b['up'] if c > 0 and st > 0 else b['dn'] if c < 0 and st < 0 else b['mix']
    pool = [i for i in ORDERED if ch(i) is not None and ORD[i] < 150 and A[i]['cat'] in ('crypto', 'stock') and (A[i]['cat'] != 'crypto' or (A[i].get('mcap') or 0) >= 5e9)]
    mv = max(pool, key=lambda i: abs(ch(i))) if pool else None
    why = ''
    if mv:
        fresh = [(k, m) for k, m in hot_items(lang, mv) if m.get('date', '')[:10] >= (date.fromisoformat(UPDATED[:10]) - timedelta(days=3)).isoformat()]
        if fresh:
            k, m = fresh[0]
            why = f'<a class="bwhy" href="{url(lang, "news/" + k)}">{esc(b["why"])}: {esc(m.get("title", ""))} →</a>'
    fv = (G.get('fng') or [None])[0]; fy = (G.get('fng') or [None, None])[1] if len(G.get('fng') or []) > 1 else None
    fng = (f'<div class="bfng"><a href="{url(lang, "fear-and-greed")}">{esc(w["fng"])}</a>: <b>{fv}</b> <span>{esc(fng_label(lang, fv))}</span>'
           + (f' <span class="muted">· {esc(w["yday"].lower())} {fy}</span>' if fy is not None else '') + '</div>') if fv is not None else ''
    nums = ''.join(f'<a href="{aurl(lang, i)}">{esc(nm(A[i], lang))} <b class="{cls(ch(i))}" data-c="{i}">{pct(ch(i))}</b></a>' for i in ('btc', 'eth', 'spy', 'qqq', 'gold') if ch(i) is not None)
    mvh = (f'<div class="bmove"><span class="muted">{esc(b["move"])}</span>{chip(mv)}{why}</div>') if mv else ''
    tgl = next((u for n, u in SOCIAL if 't.me' in u), 'https://t.me/WhatIfStack')
    return (f'<details class="section brief card" id="brief"><summary><span class="bh"><b>⏱ {esc(b["h"])}</b><span class="muted">{esc(b["upd"])} {esc(UPDATED[:10])}</span></span>'
            f'<span class="bv">{esc(verdict)}</span></summary><div class="bbody"><p class="bnums">{nums}</p>'
            f'{mvh}{fng}<a class="btn btg" href="{tgl}" target="_blank" rel="noopener">✈ {esc(b["tg"])}</a><p class="bsrc muted">{esc(b["src"])}</p></div></details>')


def my_block(lang):
    """Personal home: filled in the browser from the visitor's watchlist and portfolio (stays empty and hidden for everyone else)."""
    cfg = dict(MY[lang], wlu=url(lang, 'watchlist'), hide=PF2[lang]['hide'], me=url(lang, 'me'), nf=f'/assets/nf/{lang}.json', code=hccy(lang)[0], rate=hccy(lang)[1])
    return f'<section class="section myh" id="myh" hidden data-cfg="{esc(json.dumps(cfg, ensure_ascii=False))}"></section>'


SPARK_SVG = ('<svg class="uic" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
             'stroke-linejoin="round" aria-hidden="true"><path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/></svg>')


# Ready-made scenarios on /scenarios/ (computed in the browser on real monthly closes, no AI needed to show them)
SCN_LIB = [
    (0, dict(assets=['btc'], strategy='dip', amount=100, dip=20, start='2018-01')),
    (0, dict(assets=['eth'], strategy='lump', amount=1000, start='2021-11')),
    (0, dict(assets=['btc', 'eth', 'sol'], strategy='dca', amount=10, freq='day', years=3)),
    (1, dict(assets=['nvda', 'spy'], strategy='dca', amount=10, freq='day', years=5)),
    (1, dict(assets=['aapl', 'msft', 'goog'], strategy='dca', amount=10, freq='day', years=10)),
    (1, dict(assets=['tsla'], strategy='lump', amount=1000, start='2021-11')),
    (2, dict(assets=['gold', 'spy'], strategy='dca', amount=10, freq='day', years=10)),
    (2, dict(assets=['gold', 'silver'], strategy='dca', amount=50, freq='week', years=10)),
    (3, dict(assets=['btc', 'gold'], strategy='dca', amount=10, freq='day', years=5)),
    (3, dict(assets=['spy'], strategy='dip', amount=500, dip=10, start='2008-01')),
]


def scn_block(lang, page=False):
    """AI «what if» scenario box (owner 2026-12-12). On the home page it sends the question to /scenarios/ (owner: the answer opens there,
    not under the hero); on /scenarios/ it computes: question → AI parameters → app.js on real monthly closes → AI explains."""
    t = SCN.get(lang) or SCN['en']
    cfg = json.dumps(t, ensure_ascii=False).replace("'", '&#39;')
    chips = ''.join(f'<button type="button" class="aich">{esc(x)}</button>' for x in t['ex'])
    go = '' if page else f' data-go="{url(lang, "scenarios")}"'
    head = '' if page else f'<div class="aih">{SPARK_SVG}<b>{esc(t["h"])}</b></div><p class="aisub">{esc(t["sub"])}</p>'
    return (f'<div class="aisc{" aipage" if page else ""}" id="aisc"{go} data-s=\'{cfg}\'>{head}'
            f'<form class="aif" id="aif"><div class="inp"><input id="aiq" type="text" maxlength="300" autocomplete="off" placeholder="{esc(t["ph"])}" aria-label="{esc(t["h"])}"></div>'
            f'<button class="btn" type="submit">{esc(t["go"])}</button></form><div class="aiex">{chips}</div></div>')


def scenarios_page(lang, ver):
    t = SCN.get(lang) or SCN['en']
    lib = [dict(c=c, **{k: v for k, v in p.items()}) for c, p in SCN_LIB if all(a in A for a in p['assets'])]
    libj = json.dumps(lib, separators=(',', ':'))
    cats = ''.join(f'<section class="section ailibc" data-c="{i}"><h2>{esc(n)}</h2><div class="ailib"></div></section>' for i, n in enumerate(t['cat']))
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / {esc(t["h"])}</nav>'
            f'<div class="aihero"><h1>{SPARK_SVG}{esc(t["h"])}</h1><p class="lead">{esc(t["sub"])}</p>{scn_block(lang, page=True)}</div>'
            f'<section class="section aires" id="aires" hidden></section>'
            f'<h2 class="ailibh">{esc(t["lib"])}</h2>{cats}<script type="application/json" id="ailibd">{libj}</script>'
            f'<p class="muted small">{esc(t["asm"])} {esc(t["disc"])}</p>')
    # new page type: starts noindex (LESSONS LEARNED rule 1) — opens to Google once the library has written content
    return noidx(shell(lang, 'scenarios', f'{t["h"]} — {t["sub"]}', t['sub'], body, {}, ver))

def home(lang, ver):
    S, w = TR[lang], TR[lang]['w']
    ids = ORDERED
    n = len(A)
    hm = HM[lang]
    title, desc = f"{BRAND} — {hm['title']}", hm['desc'].format(n=n)   # brand first (owner 2026-11-28: «whatifstack» search must find the home page)
    # --- hero with quick calculator
    qopts = ''.join(f'<option value="{aid}"{" selected" if aid == "btc" else ""}>{esc(nm(A[aid], lang))} ({esc(A[aid]["tk"])})</option>' for aid in ids[:120])
    yrs = ''.join(f'<button data-y="{y}" class="{"on" if y == 5 else ""}">{y}</button>' for y in (1, 3, 5, 10))
    b5 = simulate('btc', END_I - 60) if 'btc' in A else None
    cta_ref = f'<a class="btn" id="ctaBuy" href="{url(lang, "exchanges")}">{w["cta"]}</a>'
    fv0 = (G.get('fng') or [None])[0]
    def ptile(i):
        mm = METRICS[i]
        tk = f'<small class="pttk">{esc(A[i]["tk"])}</small>' if A[i]['cat'] in ('etf', 'stock') else ''
        return (f'<a class="pt" href="{aurl(lang, i)}"><span class="ptn">{icon(A[i])}<b>{esc(nm(A[i], lang).replace(" ETF", ""))}</b>{tk}</span>'
                f'<span class="ptp" data-p="{i}">{price(mm["price"])}</span><span class="ptc {cls(mm["chg"])}" data-c="{i}">{pct(mm["chg"])}</span>'
                f'{spark(mm["spark"], 120, 30, smooth=True)}</a>')
    pulse = ''.join(ptile(i) for i in ('btc', 'eth', 'spy', 'gold') if i in A)
    if fv0 is not None:
        pulse += (f'<a class="pt ptf" href="{url(lang, "fear-and-greed")}"><span class="ptn"><b>{w["fng"]}</b></span><span class="ptp"><span data-fng>{fv0}</span><small>/100</small></span>'
                  f'<span class="ptc" data-fngl="{esc(TR[lang]['w']['fng_l'])}">{fng_label(lang, fv0)}</span><span class="fbar"><i data-fngi style="left:{fv0}%"></i></span></a>')
    tools = [('compare', '⇅', S['nav_cmp']), ('compound-interest', '📈', IC[lang]['nav']), ('dividends', '💸', DV[lang]['nav']),
             ('portfolios', '🧺', BP[lang]['nav']), ('exchanges', '🏦', EX[lang]['nav'])]
    tchips = ''.join(f'<a class="tch" href="{url(lang, k)}"><span>{ic}</span>{esc(lb)}</a>' for k, ic, lb in tools)
    hero = (f'<section class="herox hx2"><div class="hx"><h1>{esc(hm["h1"])}</h1><p class="lead">{esc(hm["lead"])}</p>'
            f'<div class="pulse">{pulse}</div>{country_chips(lang, limit=8)}</div>'
            f'<div class="card qcalc" id="qcalc"><div class="qt qth">{S["home_h1"].format(ten=TEN)}</div>'
            f'<div class="qrow"><label class="f">{w["q_asset"]}<div class="inp"><select id="qa">{qopts}</select></div></label>'
            f'<label class="f">{S["ui"]["amount"]}<div class="inp"><span>$</span><input id="qm" type="number" min="1" value="{AMOUNT}"></div></label></div>'
            f'<label class="f">{w["q_years"]}</label><div class="seg" id="qy">{yrs}</div>'
            f'<div class="qres"><div class="k">{w["q_have"]}</div><div class="v" id="qv">{usd(b5["val"]) if b5 else "—"}</div>'
            f'<div class="s" id="qs">{pct(b5["roi"]) if b5 else ""} · {w["q_inv"]} {usd(b5["inv"]) if b5 else ""}</div><div id="qsp"></div></div>'
            f'<a class="calc" id="qmore" href="{aurl(lang, "btc")}">{w["q_more"]}</a></div></section>')
    # --- market widgets
    fv = (G.get('fng') or [None])[0]
    fhist = G.get('fng') or []
    def fh(k, lab):
        return f'<div class="fh"><span>{lab}</span><b>{fhist[k]}</b></div>' if len(fhist) > k else ''
    dom = G.get('btc_dom'); edom = G.get('eth_dom')
    w_mcap = (f'<div class="card wd"><div class="wt">{w["mcap"]}</div><div class="wv" id="gmcap">{big_usd(G.get("mcap"))}</div>'
              f'<div class="ws"><span class="{cls((G.get("mcap_chg") or 0) / 100)}" id="gmchg">{pct((G.get("mcap_chg") or 0) / 100) if G.get("mcap_chg") is not None else "—"}</span> · {w["vol"]} <b id="gvol">{big_usd(G.get("vol"))}</b></div>'
              f'{spark(METRICS["btc"]["spark"], 260, 44) if "btc" in A else ""}</div>')
    w_dom = (f'<div class="card wd"><div class="wt">{w["dom"]}</div><div class="wv" id="gdom">{f"{dom:.1f}%" if dom else "—"}</div>'
             f'<div class="dbar"><i style="width:{dom or 0:.1f}%;background:#f7931a"></i><i style="width:{edom or 0:.1f}%;background:#627eea"></i></div>'
             f'<div class="ws">BTC {f"{dom:.1f}%" if dom else "—"} · ETH {f"{edom:.1f}%" if edom else "—"}</div></div>')
    w_fng = (f'<div class="card wd fng" onclick="location.href=\'{url(lang, "fear-and-greed")}\'" style="cursor:pointer"><div class="wt"><a href="{url(lang, "fear-and-greed")}">{w["fng"]} →</a></div><div class="fgw">{fng_gauge(fv)}<div class="fgv"><b id="fngv">{fv if fv is not None else "—"}</b>'
             f'<span id="fngl">{fng_label(lang, fv) if fv is not None else ""}</span></div></div>'
             f'<div class="fhs">{fh(1, w["yday"])}{fh(7, w["week"])}{fh(30, w["month"])}</div></div>')
    trend = [s.lower() for s in (G.get('trending') or []) if s.lower() in A and (A[s.lower()].get('mcap') or 0) >= 1e8][:5]
    if not trend:
        trend = [i for i in ids if A[i]['cat'] == 'crypto'][:5]
    w_tr = (f'<div class="card wd" data-mv="trend"><div class="wt">🔥 {w["trending"]}</div>' +
            ''.join(mini_row(lang, i, f'<span class="mc {cls(METRICS[i]["chg"])}" data-c="{i}">{pct(METRICS[i]["chg"])}</span>') for i in trend) + '</div>')
    big = lambda i: A[i]['cat'] != 'crypto' or (A[i].get('mcap') or 0) >= 1e9   # no micro-caps on the home page
    movers = [i for i in ids if METRICS[i]['chg'] is not None and ORD[i] < 400 and big(i)]
    up = sorted(movers, key=lambda i: -METRICS[i]['chg'])[:6]
    dn = sorted(movers, key=lambda i: METRICS[i]['chg'])[:6]
    w_up = f'<div class="card wd"><div class="wt">🚀 {w["gainers"]}</div>' + ''.join(mini_row(lang, i, f'<span class="mc good">{pct(METRICS[i]["chg"])}</span>') for i in up) + '</div>'
    w_dn = f'<div class="card wd"><div class="wt">📉 {w["losers"]}</div>' + ''.join(mini_row(lang, i, f'<span class="mc bad">{pct(METRICS[i]["chg"])}</span>') for i in dn) + '</div>'
    bat = [i for i in ('btc', 'eth', 'nvda', 'aapl', 'spy', 'qqq', 'gold', 'silver') if i in A and METRICS[i]['r5'] is not None]
    bat.sort(key=lambda i: -METRICS[i]['r5'])
    mx = max([simulate(i, END_I - 60)['val'] for i in bat] or [1])
    rows = ''
    for i in bat:
        r = simulate(i, END_I - 60)
        rows += (f'<a class="brow" href="{aurl(lang, i)}"><span class="bn">{icon(A[i])}{esc(nm(A[i], lang))}</span>'
                 f'<span class="bb"><i style="width:{max(2, r["val"] / mx * 100):.1f}%" class="{cls(r["roi"])}"></i></span><b>{usd_h(r["val"])}</b></a>')
    inv5 = usd(simulate(bat[0], END_I - 60)['inv']) if bat else ''
    w_bat = f'<div class="card wd battle"><div class="wt">⚔️ {w["battle"]}</div><div class="ws">{w["q_inv"]}: {inv5}</div>{rows}</div>'
    X_ = S['x']
    banner = (f'<section class="banner section"><div><b>{w["cta"]}</b><p>{w["cta_text"]}</p></div>'
              f'<a class="btn" id="ctaBuy2" href="{url(lang, "exchanges")}">{w["cta"]} →</a></section>')
    # DCA leaders cards (as before)
    cards = []
    b1, b5l = best_by('r1', [i for i in ids if big(i)]), best_by('r5', [i for i in ids if big(i)])
    bc = best_by('r1', [i for i in ids if A[i]['cat'] == 'crypto' and ORD[i] < 60 and big(i)])
    if b1: cards.append(hl_card(lang, b1[0], S['hl1'], 'r1', S['sub1']))
    if b5l: cards.append(hl_card(lang, b5l[0], S['hl5'], 'r5', S['sub5']))
    if bc: cards.append(hl_card(lang, bc[0], S['hlc'], 'r1', S['sub1']))
    for aid in ('btc', 'spy', 'gold'):
        if aid in A and len(cards) < 4:
            cards.append(hl_card(lang, aid, nm(A[aid], lang), 'r5', S['sub5']))
    filt = f'<div class="toolbar"><div class="filter">{SEARCH_ICON}<input id="flt" type="search" autocomplete="off"></div></div>'
    top10 = table_block(lang, HOME_ORDER[:20], None, interactive=True, dca=True)
    rest = ''
    tl = news_tl(lang)
    nws = news_items(lang)[:4]
    w_news = (f'<div class="card wd wnews"><div class="wt">📰 {esc(hm["news"])}</div><div class="nlist own" id="hnews" data-tags="{esc(json.dumps(tl, ensure_ascii=False))}">' + ''.join(news_row(lang, k, m, tl) for k, m in nws)
              + f'</div><a class="calc" href="{url(lang, "news")}">{esc(hm["all"])} →</a></div>') if nws else w_tr
    def mv(cat, sign):
        pool = [i for i in ids if A[i]['cat'] == cat and METRICS[i]['chg'] is not None and big(i) and ORD[i] < (400 if cat == 'crypto' else 900)]
        pool.sort(key=lambda i: -sign * METRICS[i]['chg'])
        pool = [i for i in pool if sign * METRICS[i]['chg'] > 0][:5]
        ttl = f'{"🚀" if sign > 0 else "📉"} {S["ui"][cat]} · {w["gainers"] if sign > 0 else w["losers"]}'
        return (f'<div class="card wd" data-mv="{cat}{"+" if sign > 0 else "-"}"><div class="wt">{esc(ttl)}</div>'
                + ''.join(mini_row(lang, i, f'<span class="mc {"good" if sign > 0 else "bad"}">{pct(METRICS[i]["chg"])}</span>') for i in pool) + '</div>')
    today = (f'<section class="section today"><h2>{esc(hm["today"])}</h2><div class="tgrid">'
             f'{mv("crypto", 1)}{mv("crypto", -1)}{mv("stock", 1)}{mv("stock", -1)}{w_news}</div></section>')
    # owner 2026-12-21 (quality pass): home without the AI-scenario box, Telegram banner, offer card (Inzhur) and partner strip
    # owner 2026-11-19: right after the hero comes the main ranking with charts; then today's movers and news; DCA extras (battle, habits,
    # top-DCA cards, poll, «start DCA» banner) left the home page — they live on their own pages
    body = (hero + my_block(lang) + f'<section class="section toprank"><div class="tabs" id="tabs"></div>{filt}{top10}</section>'
            + today + f'<div class="wgrid3">{w_tr if nws else w_fng}<div class="wstack">{w_mcap}{w_dom}</div>{w_fng if nws else ""}</div>'
            + poly_block(lang) + nl_block(lang, 'home') + f'{rest}'
            f'<section class="card section faq"><h2>{S["faq"]}</h2><details open><summary>{esc(S["q3"])}</summary><p>{esc(S["a3"])}</p></details></section>')
    jsonld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": BRAND, "url": SITE + url(lang),
               "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "inLanguage": S['loc'],
               "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": desc},
              {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "alternateName": ["WhatIfStack", "whatifstack", "whatifstack.com", "What If Stack"],
               "url": SITE + '/', "inLanguage": S['loc'],
               "potentialAction": {"@type": "SearchAction", "target": SITE + url(lang) + '?q={search_term_string}', "query-input": "required name=search_term_string"}},
              {"@context": "https://schema.org", "@type": "Organization", "name": BRAND, "alternateName": "whatifstack", "url": SITE + '/',
               "logo": SITE + '/assets/icon-512.png', "sameAs": [u for _, u in SOCIAL],
               "description": "Independent markets site: live prices, news and calculators for crypto, stocks and gold, in plain language and 20 languages."}]
    return shell(lang, None, title, desc, body, dict(home=True, wa=WA[lang]['nav'], wau=url(lang, 'world-assets')), ver, jsonld)


def compare(lang, ver):
    S = TR[lang]
    sel = [i for i in ('btc', 'nvda', 'gold', 'spy', 'eth') if i in A]
    pairs = ''.join(f'<a class="chip" href="{url(lang, vs_slug(x, y))}">{esc(_sn(x, lang))} vs {esc(_sn(y, lang))}</a>' for x, y in VS_OK)
    body = (f'<h1>{S["cmp_h1"]}</h1><p class="lead">{S["cmp_lead"]}</p>{calc_block(lang)}'
            f'<section class="section"><h2>{esc(VS[lang]["more"])}</h2><div class="chips">{pairs}</div></section>')
    return shell(lang, 'compare', S['cmp_title'], S['cmp_desc'], body, dict(sel=sel, since=i2ym(END_I - 60)), ver)


def default_since(aid):
    """Site-wide default: the last 5 years (same as the DCA 5y column and the home calculator), or since launch."""
    s0 = ym2i(A[aid]['start'])
    return i2ym(max(s0, END_I - 60))


def bench(aid):
    for b in ('btc', 'spy', 'qqq', 'gold'):
        if b != aid and b in A:
            yield b


def _jload(name):
    f = os.path.join(ROOT, 'data', name)
    return json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}


COININFO, STOCKINFO = _jload('coininfo.json'), _jload('stockinfo.json')
# owner 2026-11-23: /memes/ shows memecoins only — tickers of real projects we list (CoinGecko categories without «Meme»: ZRO, ICP, AAVE…) are hidden
NOMEME = sorted({a['tk'].upper() for a in A.values() if a.get('cat') == 'crypto' and (COININFO.get(a.get('cgid')) or {}).get('cat')
                 and not any('meme' in c.lower() for c in COININFO[a['cgid']]['cat'])})
VENUES = _jload('coin_venues.json')   # scripts/fetch_coin_venues.py: KuCoin/Bitget/HTX/BingX pair or DEX pool for coins outside our main exchanges
TV_EX = {'kucoin': 'KUCOIN', 'bitget': 'BITGET', 'htx': 'HTX', 'bingx': 'BINGX'}
STOCKATH = _jload('stock_ath.json')   # real record highs from daily Yahoo highs (split-aware): scripts/stock_ath.py
STOCKSTATS = _jload('stockstats.json')   # key stats from scripts/stock_stats.py (rotating daily refresh)


def to_usd(v, ccy):
    """Amount in a listing/report currency -> USD (None if the rate is unknown)."""
    if v is None:
        return None
    c, k = (ccy or 'USD'), 1.0
    if c in ('GBp', 'GBX'):
        c, k = 'GBP', 0.01
    elif c == 'ILA':
        c, k = 'ILS', 0.01
    elif c == 'ZAc':
        c, k = 'ZAR', 0.01
    if c == 'USD':
        return v * k
    rate = FX.get('rates', {}).get(c)
    return v * k / rate if rate else None


# Listing currency by Yahoo suffix: stockinfo.json market caps are in the listing currency, not USD
SUFFIX_CCY = {'.DE': 'EUR', '.PA': 'EUR', '.MC': 'EUR', '.MI': 'EUR', '.AS': 'EUR', '.L': 'GBp', '.T': 'JPY', '.KS': 'KRW', '.KQ': 'KRW', '.NS': 'INR', '.BO': 'INR',
              '.WA': 'PLN', '.IS': 'TRY', '.HK': 'HKD', '.TO': 'CAD', '.AX': 'AUD', '.SW': 'CHF', '.SA': 'BRL', '.MX': 'MXN', '.BK': 'THB', '.JK': 'IDR',
              '.TW': 'TWD', '.TWO': 'TWD', '.SR': 'SAR', '.SS': 'CNY', '.SZ': 'CNY', '.PS': 'PHP', '.VN': 'VND', '.ME': 'RUB'}
SUFFIX_CCY.update({k: v[1] for k, v in SUFFIX3.items()})


def sym_ccy(sym):
    for suf, c in SUFFIX_CCY.items():
        if sym.endswith(suf):
            return c
    return 'USD'


def to_usd_main(v, ccy):
    """Like to_usd, but for Yahoo totals and dividends of pence/agorot/cents listings (LSE GBp, TASE ILA, JSE ZAc): Yahoo
    quotes the share price in the minor unit, but marketCap and dividendRate in the main unit (GBP/ILS/ZAR). Before 2026-11-23
    every London market cap was 100x too small (HSBC $2.8B), so Compass Group led the UK ranking."""
    return to_usd(v, {'GBp': 'GBP', 'GBX': 'GBP', 'ILA': 'ILS', 'ZAc': 'ZAR'}.get(ccy, ccy))


for _sym, _inf in list(STOCKINFO.items()):   # convert every listing-currency market cap first
    if _inf.get('mcap') and sym_ccy(_sym) != 'USD':
        _m = to_usd_main(_inf['mcap'], (STOCKSTATS.get(_sym) or {}).get('ccy') or sym_ccy(_sym))
        STOCKINFO[_sym] = dict(_inf, mcap=_m) if _m else {k: v for k, v in _inf.items() if k != 'mcap'}
for _sym, _st in STOCKSTATS.items():   # stats refresh the older profile file; market cap always stored in USD
    _m = to_usd_main(_st.get('mcap'), _st.get('ccy'))
    STOCKINFO[_sym] = {**STOCKINFO.get(_sym, {}), **{k: v for k, v in _st.items() if k in ('web', 'sec', 'ind', 'cty', 'emp', 'ds')}}
    if _m:
        STOCKINFO[_sym]['mcap'] = _m


def fnum(v, money=False):
    if v is None:
        return '—'
    w = NUMFMT[CUR_FMT[0]][3]
    for d, k in ((1e12, 3), (1e9, 2), (1e6, 1)):
        if abs(v) >= d:
            body = _num(v / d, 2) + NBSP + w[k]
            return _money(body) if money else body
    return _money(_num(v, 0)) if money else _num(v, 0)


def fbig(v):
    return fnum(v, money=True)


def auto_about(lang, aid):
    """Plain-language facts from the monthly price series, for assets without a written profile (20 languages)."""
    a, T, S = A[aid], AUTO_AB[lang], TR[lang]
    p = [v for v in (a.get('p') or [])]
    if len(p) < 3:
        return ''
    y0, m0 = map(int, a['start'].split('-'))
    def lab(k):
        y, m = y0 + (m0 - 1 + k) // 12, (m0 - 1 + k) % 12 + 1
        return {'ja': f'{y}年{m}月', 'zh': f'{y}年{m}月', 'ko': f'{y}년 {m}월'}.get(lang) or f"{S['months'][m - 1]} {y}"
    ok = [(k, v) for k, v in enumerate(p) if v]
    if len(ok) < 3:
        return ''
    k0 = ok[0][0]
    out = []   # category sentence (T[0]) is covered by the 'What it is' paragraph
    kh, hi = max(ok, key=lambda kv: kv[1])
    last = ok[-1][1]
    out.append(T[2].format(hi=price(hi)) if kh == ok[-1][0] else T[1].format(hi=price(hi), hid=lab(kh), dd=f"{(1 - last / hi) * 100:.0f}%"))
    tail = ok[-13:]
    n = len(tail) - 1
    if n >= 6:
        out.append(T[3].format(n=n, pos=sum(1 for (_, x), (_, y) in zip(tail, tail[1:]) if y > x)))
    yr = {}
    for k, v in ok:
        yr.setdefault(y0 + (m0 - 1 + k) // 12, []).append((k, v))
    prev, rets = None, {}
    for y in sorted(yr):
        if prev is not None and (m0 - 1 + yr[y][-1][0]) % 12 == 11:   # full calendar years only
            rets[y] = yr[y][-1][1] / prev - 1
        prev = yr[y][-1][1]
    if len(rets) >= 2:
        by, wy = max(rets, key=rets.get), min(rets, key=rets.get)
        out.append(T[4].format(by=by, br=pct(rets[by]), wy=wy, wr=pct(rets[wy])))
    return ' '.join(out)


def side_block(lang, aid):
    """About card next to the chart (like CryptoRank): what the company/coin is and does, plus a few stable facts and links.
    No auto-generated, ever-changing numbers here (owner's request)."""
    a, t, T = A[aid], INF[lang], PROF_T[lang]
    rows, links, desc, dlang = [], [], None, lang
    def row(k, v):
        rows.append(f'<div class="ir"><span>{esc(k)}</span><b>{v}</b></div>')
    if a['cat'] == 'crypto':
        ci = COININFO.get(a.get('cgid') or '', {})
        if a.get('mcap'): row(t['mcap'], usd_h(a['mcap']))
        if a.get('circ'): row(t['circ'], f"{fnum(a['circ'])} {esc(a['tk'])}")
        row(t['max'], f"{fnum(a['maxs'])} {esc(a['tk'])}" if a.get('maxs') else '∞')
        if a.get('ath'): row(t['ath'], f"{price(a['ath'])} <small class=\"muted\">{esc(a.get('athd') or '')}</small>")
        L = ci.get('l', {})
        for k, lab in (('web', t['web']), ('wp', t['wp']), ('exp', t['exp']), ('x', 'X'), ('tg', 'Telegram'), ('gh', t['src'])):
            if L.get(k): links.append((L[k], lab, k))
        ds = ci.get('ds', {})
        desc = ds.get(lang) or ds.get('en')
        dlang = lang if ds.get(lang) else 'en'
    else:
        si = STOCKINFO.get(a.get('yahoo') or '', {})
        if si.get('sec') or a.get('sector'): row(t['sector'], esc(si.get('sec') or a.get('sector')))
        if si.get('ind'): row(t['industry'], esc(si['ind']))
        if si.get('cty'): row(t['country'], esc(si['cty']))
        if si.get('emp'): row(t['emp'], f"{si['emp']:,}".replace(',', ' '))
        if si.get('mcap'): row(t['mcap'], fbig(si['mcap']))
        if si.get('web'): links.append((si['web'], t['web'], 'web'))
        desc = (si.get('ds') or {}).get('en')
        dlang = 'en'
    prof = PROFILES.get(lang, {}).get(aid)
    what = T['c_' + a['cat']].format(name=nm(a, lang), tk=a['tk'])
    own = DESC.get(lang, {}).get(aid)
    if own:                          # our localized short description wins over source texts
        desc, dlang = own, lang
    elif dlang != lang:              # never show a foreign-language text: generic line + facts until translated
        desc = None
    if own:
        body = f'<div class="sclip"><p>{esc(own)}</p></div>'
    elif prof and prof.get('kind') != 'analysis':
        body = f'<div class="artbody iprof sclip">{md(prof["body"], lang)}</div>'
    elif desc:
        body = f'<p class="swhat">{esc(what)}</p><div class="sclip"{"" if dlang == lang else f" lang=\"{dlang}\""}><p>{esc(desc)}</p></div>'
    elif a['cat'] in ('stock', 'etf') and tv_embeddable(tv_symbol(a)) and lang == 'en':   # no English description fetched yet -> TradingView profile
        body = tvw('symbol-profile', dict(width='100%', height='100%', isTransparent=True, colorTheme='light', symbol=tv_symbol(a), locale=TV_LOC.get(lang, 'en')), 400)
    else:
        body = f'<p class="swhat">{esc(what)}</p>'
    LK_IC = {'web': '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/></svg>', 'wp': '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/></svg>', 'exp': '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>', 'x': '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" fill="currentColor"><path d="M17.8 3h3.1l-6.8 7.8L22 21h-6.3l-4.9-6.4L5.2 21H2.1l7.3-8.4L1.8 3h6.4l4.4 5.9zm-1.1 16.2h1.7L7.4 4.7H5.6z"/></svg>', 'tg': '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 4 3 11l6 2.5M21 4l-3 16-9-6.5M21 4 9 13.5V19l3-3.2"/></svg>', 'rd': '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="13.5" r="6.5"/><circle cx="18.5" cy="5.5" r="1.5"/><path d="M12 7l1.2-4 5.3 2.5M9.5 15.5c1.4 1 3.6 1 5 0"/></svg>', 'gh': '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m8 8-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/></svg>'}   # owner 2026-12-21: clean line icons instead of emoji
    lk = ''.join(f'<a class="ilink" href="{esc(u)}" target="_blank" rel="nofollow noopener"><span class="ilic">{LK_IC.get(k, "↗")}</span>{esc(l)}</a>' for u, l, k in links)
    # scales (owner 2026-11-28: «make it alive»): 1-year range with the live price, share of max supply issued, distance to the record
    X, viz = SIDE[lang], ''
    pr = METRICS[aid]['price']
    ps = [v for v in (a.get('p') or [])[-13:] if v]
    if pr and len(ps) >= 6:
        lo, hi = min(ps + [pr]), max(ps + [pr])
        if hi > lo:
            viz += (f'<div class="sviz" title="{esc(X["rng"])}: {esc(X["mnote"])}"><div class="svh"><span>{esc(X["rng"])}</span><span>{esc(X["now"])} <b data-p="{aid}">{price(pr)}</b></span></div><div class="srng" data-rg="{aid}" data-lo="{lo:.6g}" data-hi="{hi:.6g}">'
                    f'<i style="left:{(pr - lo) / (hi - lo) * 100:.1f}%"></i></div><div class="svl"><span>{esc(X["lo"])} <span class="rlo">{price(lo)}</span></span><span>{esc(X["hi"])} <span class="rhi">{price(hi)}</span></span></div><div class="svl"><small>{esc(X["mnote"])}</small></div></div>')
    if a['cat'] == 'crypto' and a.get('circ') and a.get('maxs') and a['maxs'] >= a['circ']:
        sh = a['circ'] / a['maxs']
        viz += (f'<div class="sviz"><div class="sbar"><i style="width:{sh * 100:.1f}%"></i></div><div class="svl"><span>{esc(X["issued"].format(p=pctu(sh)))}</span></div></div>')
    rh = (a['ath'] if a.get('ath') and (a['cat'] != 'crypto' or ath_ok(a)) else None) if a['cat'] == 'crypto' else rec_high(aid)[0]   # owner 2026-12-02: every asset, linked to /ath/
    if rh and pr and pr < rh:
        viz += (f'<a class="storec" href="{url(lang, "ath")}" data-fa="{aid}" data-ath="{rh:.8g}" data-t="{esc(X["torec"])}"><span class="frt">{esc(X["torec"].format(p=pctu(1 - pr / rh)))}</span><span class="frn"><small>{esc(TT[lang]["a_back"])}</small> <b class="good frb">{pct(rh / pr - 1)}</b></span></a>')   # owner 2026-12-02: also «+642% to get back»
    head = f'<div class="sideh">{icon(a, True)}<div><h2>{esc(nm(a, lang))} <span class="muted">{esc(a["tk"])}</span></h2>' + (f'<span class="badge">#{a["rank"]}</span>' if a.get('rank') else '') + '</div></div>'
    return (f'<aside class="card side">{head}{body}'
            f'<button class="smore" type="button" data-less="{esc(t["less"])}" hidden>{esc(t["more"])}</button>{viz}'
            + (f'<div class="srows">{"".join(rows)}</div>' if rows else '') + (f'<div class="ilinks">{lk}</div>' if lk else '') + gfav(lang) + '</aside>')


def long_block(lang, aid):
    """Full description lower on the page (CryptoRank-style): our hand-written profile, or the source text in the page language."""
    a, prof, own = A[aid], PROFILES.get(lang, {}).get(aid), DESC.get(lang, {}).get(aid)
    if prof and prof.get('kind') == 'analysis':   # the full analysis is already on the page (analysis_block)
        return ''
    if prof and own:
        return (f'<section class="card section long"><h2>{esc(prof.get("title") or nm(a, lang))}</h2>'
                f'<div class="artbody iprof">{md(prof["body"], lang)}</div></section>')
    if a['cat'] == 'crypto':
        src = (COININFO.get(a.get('cgid') or '', {}).get('ds') or {}).get(lang)
    else:
        src = (STOCKINFO.get(a.get('yahoo') or '', {}).get('ds') or {}).get('en') if lang == 'en' else None
    if own and src and src.strip() != own.strip():
        return (f'<section class="card section long"><h2>{esc(INF[lang]["about"])} {esc(nm(a, lang))}</h2>'
                + ''.join(f'<p>{esc(x.strip())}</p>' for x in src.split('\n') if x.strip()) + '</section>')
    return ''


def info_block(lang, aid):
    a, t = A[aid], INF[lang]
    rows, links, desc = [], [], None
    def row(k, v, sub=''):
        rows.append(f'<div class="ir"><span>{esc(k)}</span><b>{v}</b>{sub}</div>')
    pr = METRICS[aid]['price']
    if a['cat'] == 'crypto':
        ci = COININFO.get(a.get('cgid') or '', {})
        if a.get('mcap'): row(t['mcap'], fbig(a['mcap']))
        if a.get('fdv'): row(t['fdv'], fbig(a['fdv']))
        if a.get('vol'):
            row(t['vol'], fbig(a['vol']))
            if a.get('mcap'): row(t['volm'], f"{a['vol'] / a['mcap']:.4f}")
        if a.get('circ'):
            bar = ''
            if a.get('maxs'):
                k = min(1, a['circ'] / a['maxs'])
                bar = f'<div class="ibar"><i style="width:{k * 100:.1f}%"></i></div><small class="muted">{k * 100:.1f}% / {esc(t["max"].lower())}</small>'
            row(t['circ'], f"{fnum(a['circ'])} {esc(a['tk'])}", bar)
        if a.get('supply'): row(t['total'], f"{fnum(a['supply'])} {esc(a['tk'])}")
        row(t['max'], f"{fnum(a['maxs'])} {esc(a['tk'])}" if a.get('maxs') else '∞')
        if a.get('ath'):
            row(t['ath'], f"{price(a['ath'])} <small class=\"muted\">{esc(a.get('athd') or '')}</small>", f'<small class="{cls(pr / a["ath"] - 1)}">{pct(pr / a["ath"] - 1)}</small>')
        if a.get('atl'):
            row(t['atl'], f"{price(a['atl'])} <small class=\"muted\">{esc(a.get('atld') or '')}</small>", f'<small class="good">{pct(pr / a["atl"] - 1)}</small>')
        L = ci.get('l', {})
        for k, lab in (('web', t['web']), ('wp', t['wp']), ('exp', t['exp']), ('x', 'X'), ('tg', 'Telegram'), ('rd', 'Reddit'), ('gh', t['src'])):
            if L.get(k):
                links.append((L[k], lab))
        ds = ci.get('ds', {})
        desc = ds.get(lang) or (ds.get('en') if lang == 'en' else None)   # never show English text on other-language pages
    else:
        si = STOCKINFO.get(a.get('yahoo') or '', {})
        if si.get('mcap'): row(t['mcap'], fbig(si['mcap']))
        if si.get('sec') or a.get('sector'): row(t['sector'], esc(si.get('sec') or a.get('sector')))
        if si.get('ind'): row(t['industry'], esc(si['ind']))
        if si.get('cty'): row(t['country'], esc(si['cty']))
        if si.get('emp'): row(t['emp'], f"{si['emp']:,}".replace(',', ' '))
        if si.get('web'): links.append((si['web'], t['web']))
        desc = (si.get('ds') or {}).get('en') if lang == 'en' else None
    prof = PROFILES.get(lang, {}).get(aid)
    auto = '' if prof else auto_about(lang, aid)
    if not rows and not links and not desc and not prof and not auto:
        return ''
    lk = ''.join(f'<a class="chip" href="{esc(u)}" target="_blank" rel="nofollow noopener">{esc(l)} ↗</a>' for u, l in links)
    about = ''
    if prof:
        about = (f'<section class="card iabout"><h2>{esc(prof.get("title") or (t["about"] + " " + nm(a, lang)))}</h2>'
                 f'<div class="artbody iprof">{md(prof["body"], lang)}</div>'
                 + (f'<h3>{esc(t["links"])}</h3><div class="ilinks">{lk}</div>' if lk else '') + '</section>')
    elif desc or lk or auto:
        T = PROF_T[lang]
        what = T['c_' + a['cat']].format(name=nm(a, lang), tk=a['tk'])
        if a['cat'] == 'crypto' and a.get('rank'):
            what += ' ' + T['rank'].format(rank=a['rank'])
        mc = a.get('mcap') if a['cat'] == 'crypto' else (STOCKINFO.get(a.get('yahoo') or '', {}) or {}).get('mcap')
        if mc:
            what += ' ' + T['mcap'].format(mcap=fbig(mc))
        about = (f'<section class="card iabout"><h2>{esc(t["about"])} {esc(nm(a, lang))}</h2>'
                 f'<div class="iprof"><h3>{esc(T["hw"])}</h3><p>{esc(what)}</p>'
                 + (f'<h3>{esc(T["hf"])}</h3><p class="iauto">{esc(auto)}</p>' if auto else '')
                 + f'<h3>{esc(T["hr"])}</h3><p>{esc(T["r_" + a["cat"]])}</p><p class="muted"><small>{esc(T["na"])}</small></p></div>'
                 + (f'<details class="idesc"><summary><span class="ip">{esc(desc[:220])}{"…" if len(desc) > 220 else ""}</span><span class="im">{esc(t["more"])}</span></summary><p>{esc(desc)}</p></details>' if desc else '')
                 + (f'<h3>{esc(t["links"])}</h3><div class="ilinks">{lk}</div>' if lk else '') + '</section>')
    stats = f'<section class="card istats"><h2>{esc(t["title"])}</h2>{"".join(rows)}</section>' if rows else ''
    return f'<div class="cols2 section info">{stats}{about}</div>'


def seas_block(lang, aid):
    a, t = A[aid], SEA[lang]
    cfg = esc(json.dumps(dict(id=aid, bn=(a.get('binance') or (a['tk'] + 'USDT' if a['cat'] == 'crypto' and a.get('src') == 'yahoo' else '')), t=t), ensure_ascii=False))
    return (f'<section class="section seas" id="seas" data-cfg="{cfg}"><div class="seasc" id="seasc"></div><div class="card seasbox">'
            f'<div class="seash"><h2>{esc(t["title"].format(name=nm(a, lang) + " (" + a["tk"] + ")"))}</h2><div class="seg" id="seasm"></div></div>'
            f'<div class="seasw" id="seasg"><div class="bload"><i></i></div></div></div></section>')


def local_price(a, lang):
    if not a.get('lp') or a.get('ccy', 'USD') == 'USD':
        return ''
    v, c = a['lp'], a['ccy']
    t = (f"{v:,.0f}" if v >= 1000 else f"{v:,.2f}").replace(',', ' ') + ' ' + CCY_SIGN.get(c, c)
    return f'<span class="lp" title="{esc(CTRY[lang][2])}">{esc(CTRY[lang][2])}: <b>{t}</b></span>'



def pctu(p):
    return pct(p).lstrip('+')


def stock_stats(a):
    return STOCKSTATS.get(a.get('yahoo') or '', {}) if a.get('cat') in ('stock', 'etf') else {}


# ---------- categories (niche tags, CryptoRank-style) and «X vs Y» pages ----------
def _cat_of(aid):
    """Category slugs of an asset: crypto from CoinGecko categories (data/coininfo.json), stocks from Yahoo sector/industry (data/stockstats.json)."""
    a, out = A[aid], []
    if a['cat'] == 'crypto':
        cc = set((COININFO.get(a.get('cgid') or '') or {}).get('cat') or [])
        out = [k for k, (kind, m, _) in CATS.items() if kind == 'c' and cc & set(m)]
    elif a['cat'] == 'stock':
        si = stock_stats(a)
        for k, (kind, m, _) in CATS.items():
            if kind != 's':
                continue
            f, v = m
            if (f == 'sec' and si.get('sec') == v) or (f == 'ind' and (si.get('ind') or '').startswith(v)):
                out.append(k)
    return out


ASSET_CATS = {aid: _cat_of(aid) for aid in A}
CAT_IDS = {k: [i for i in ORDERED if k in ASSET_CATS.get(i, ())] for k in CATS}
CAT_IDS = {k: v for k, v in CAT_IDS.items() if len(v) >= 3}   # a category page needs at least 3 assets


def cat_chips(lang, aid, n=4):
    ks = [k for k in ASSET_CATS.get(aid, []) if k in CAT_IDS][:n]
    return ''.join(f' <a class="badge tagc" href="{url(lang, "categories/" + k)}">{esc(CATS[k][2][lang])}</a>' for k in ks)


def _mc(aid):
    a = A[aid]
    if a['cat'] == 'crypto':
        return a.get('mcap') or 0
    return (stock_stats(a) or {}).get('mcap') and to_usd_main(stock_stats(a)['mcap'], stock_stats(a).get('ccy') or 'USD') or 0


def earnings_list(days=21):
    """Upcoming quarterly reports of our stocks (Yahoo earningsTimestamp in data/stockstats.json), soonest first, biggest first per day."""
    now = time.time()
    out = []
    for i, a in A.items():
        if a['cat'] != 'stock':
            continue
        t = (STOCKSTATS.get(a.get('yahoo') or '') or {}).get('ern')
        if t and now - 6 * 3600 < t < now + days * 86400:
            out.append((t, i))
    big = lambda i: -_mcap(i)
    return sorted(out, key=lambda x: (time.strftime('%Y-%m-%d', time.gmtime(x[0])), big(x[1])))


def _mcap(i):
    return A[i].get('mcap') or (STOCKSTATS.get(A[i].get('yahoo') or '') or {}).get('mcap') or 0


def earn_day(lang, ts):
    g = time.gmtime(ts)
    wd, d, m = WDAY[lang][g.tm_wday], g.tm_mday, g.tm_mon
    if lang in ('ja', 'zh'):
        return f'{m}月{d}日（{wd}）'
    if lang == 'ko':
        return f'{m}월 {d}일 {wd}'
    if lang == 'en':
        return f'{wd}, {TR[lang]["months"][m - 1]} {d}'
    return f'{wd}, {d:02d}.{m:02d}'


def earn_when(lang, aid, ts):
    if A[aid].get('mkt') not in (None, 'us'):
        return ''
    h = time.gmtime(ts).tm_hour + time.gmtime(ts).tm_min / 60
    return EARN[lang]['bmo' if h < 14.5 else 'amc' if h >= 20 else 'dur']


def earn_block(lang, days=7, per_day=6):
    """«Earnings this week» on /stocks/: one small card per day."""
    E = EARN[lang]
    by = {}
    for t, i in earnings_list(days):
        by.setdefault(time.strftime('%Y-%m-%d', time.gmtime(t)), []).append((t, i))
    if not by:
        return ''
    cards = ''
    for d, rows in sorted(by.items()):
        cards += (f'<div class="card wd" data-ed="{d}"><div class="wt">📅 {esc(earn_day(lang, rows[0][0]))}</div>'
                  + ''.join(mini_row(lang, i, f'<span class="mc muted">{esc(earn_when(lang, i, t))}</span>') for t, i in rows[:per_day])
                  + (f'<a class="calc" href="{url(lang, "earnings-calendar")}#d{d}">+{len(rows) - per_day} →</a>' if len(rows) > per_day else '') + '</div>')
    return (f'<section class="section today earn"><h2>{esc(E["cal_h"])}</h2><p class="muted">{esc(E["cal_d"])}</p><div class="egrid">{cards}</div>'
            f'<p><a class="chip" href="{url(lang, "earnings-calendar")}">📅 {esc(E["cal_all"])} →</a></p></section>')


def earnings_page(lang, ver):
    """/earnings-calendar/ (owner 2026-11-22): next 3 weeks of quarterly reports, by day, all 20 languages."""
    E, u = EARN[lang], TR[lang]['ui']
    by = {}
    for t, i in earnings_list(21):
        by.setdefault(time.strftime('%Y-%m-%d', time.gmtime(t)), []).append((t, i))
    head = (f'<tr><th class="l">{esc(u["name"])}</th><th class="l hide-sm">{esc(E["when"])}</th><th>{esc(u["price"])}</th><th>{esc(TR[lang]["ui"]["chg"])}</th>'
            f'<th class="hide-sm">{esc(E["mc"])}</th></tr>')
    secs = ''
    for d, rows in sorted(by.items()):
        tr = ''.join(f'<tr><td class="l"><a class="asset" href="{aurl(lang, i)}">{icon(A[i])}<span><span class="nm">{flag(A[i].get("mkt") or "us")} {esc(nm(A[i], lang))}</span>'
                     f'<span class="tk">{esc(A[i]["tk"])}<em class="ewhen"> · {esc(earn_when(lang, i, t))}</em></span></span></a></td><td class="l muted hide-sm">{esc(earn_when(lang, i, t))}</td>'
                     f'<td data-p="{i}">{price(METRICS[i]["price"])}</td><td class="{cls(METRICS[i]["chg"] or 0)}" data-c="{i}">{pct(METRICS[i]["chg"])}</td>'
                     f'<td class="hide-sm">{usd_h(_mcap(i) or None)}</td></tr>' for t, i in rows)
        secs += (f'<section class="section card" id="d{d}" data-ed="{d}"><h2>📅 {esc(earn_day(lang, rows[0][0]))} <span class="cn">{len(rows)}</span></h2>'
                 f'<div class="tw"><table class="mt"><thead>{head}</thead><tbody>{tr}</tbody></table></div></section>')
    if not secs:
        secs = f'<p class="muted">{esc(E["cal_none"])}</p>'
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / <a href="{url(lang, "stocks")}">{esc(u["stock"])}</a> / {esc(E["cal_h"])}</nav>'
            f'<h1>{esc(E["cal_t"])}</h1><p class="lead">{esc(E["cal_lead"])}</p>{secs}<p class="note">Yahoo Finance · {UPDATED[:10]}</p>')
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": E['cal_t'],
          "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": nm(A[i], 'en'), "url": SITE + aurl(lang, i)} for k, (t, i) in enumerate(earnings_list(21)[:30])]}
    return shell(lang, 'earnings-calendar', f'{E["cal_t"]} | {BRAND}', E['cal_lead'][:160], body, {}, ver, [ld])


def lessons(lang):
    """Lessons of the «Learn» section by track: blog posts with category: learn, ordered by step (then date)."""
    by = {t: [] for t in TRACKS}
    for slug, m in POSTS.get(lang, {}).items():
        tr = 'crypto' if m.get('track') == 'safety' else m.get('track')   # safety lessons live in the crypto folder
        if m.get('category') == 'learn' and tr in by:
            by[tr].append((int(m.get('step') or 99), m.get('date', ''), slug, m))
    return {t: [x[2:] for x in sorted(v)] for t, v in by.items()}


_LS = 'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
LRN_SVG = dict(
    start=f'<svg viewBox="0 0 24 24" width="22" height="22" {_LS}><path d="M12 21v-9"/><path d="M12 12C12 7 8.5 4 4 4c0 4.5 3.5 8 8 8z"/><path d="M12 14c0-4 3-7 8-7 0 4-3 7-8 7z"/></svg>',
    stocks=f'<svg viewBox="0 0 24 24" width="22" height="22" {_LS}><path d="M4 20h16"/><path d="M4 16l5-5 4 3 7-7"/><path d="M15 7h5v5"/></svg>',
    crypto=f'<svg viewBox="0 0 24 24" width="22" height="22" {_LS}><circle cx="12" cy="12" r="9"/><path d="M9.5 7.5h4a2 2 0 0 1 0 4h-4zm0 4h4.5a2 2 0 0 1 0 4H9.5zM9.5 7.5v8M11 6v1.5M11 15.5V17"/></svg>',
    trading=f'<svg viewBox="0 0 24 24" width="22" height="22" {_LS}><path d="M7 4v3M7 15v5M17 4v5M17 17v3"/><rect x="5" y="7" width="4" height="8" rx="1"/><rect x="15" y="9" width="4" height="8" rx="1"/></svg>',
    memes=f'<svg viewBox="0 0 24 24" width="22" height="22" {_LS}><path d="M5 19c1-6 4-11 9-14l5 5c-3 5-8 8-14 9z"/><path d="M14 5l5 5"/><circle cx="13" cy="11" r="1.5"/><path d="M5 19l3-1-2-2z"/></svg>',
    safety=f'<svg viewBox="0 0 24 24" width="22" height="22" {_LS}><path d="M12 3 4 6v6c0 4.4 3.4 8.4 8 9 4.6-.6 8-4.6 8-9V6z"/></svg>')


def learn_page(lang, ver):
    """/learn/ (owner 2026-11-22/23): plain step-by-step lessons for complete beginners, in folders — investing basics, stocks, crypto,
    trading, memecoins (folder cards on top, then each folder's lessons in order), 20 languages."""
    L = LRN[lang]
    ls = lessons(lang)
    # owner 2026-12-22 (polish): folder cards = tabs (line icons, no progress bars), one folder shown at a time in the browser
    # (every lesson link stays in the HTML), phones: one lesson per row
    def fic(t):
        return f'<span class="lfi lfi-{t}">{LRN_SVG.get(t, "")}</span>'
    folders = ''.join(f'<a class="card lfold{" on" if k == 0 else ""}" href="#{t}" data-t="{t}">{fic(t)}<span class="lft"><b>{esc(L[t])}</b>'
                      f'<small class="muted">{(str(len(ls[t])) + " " + esc(L.get("nles", ""))) if ls[t] else esc(L.get("csoon", ""))}</small></span></a>'
                      for k, t in enumerate(TRACKS))
    secs = ''
    for t, rows in ls.items():
        inner = ('<ol class="lsteps lgrid">' + ''.join(f'<li><a class="lcard" href="{url(lang, "blog/" + slug)}"><span class="lnum">{k}</span><span class="ltx"><b>{esc(post_meta_title(m, lang))}</b><span class="muted">{esc(post_meta_title(dict(title=m.get("description", "")), lang))}</span></span></a></li>' for k, (slug, m) in enumerate(rows, 1))
                 + '</ol>') if rows else f'<p class="muted">{esc(L.get("csoon", ""))}</p>'
        secs += f'<section class="section lrn" id="{t}"><h2>{fic(t)} {esc(L[t])} <small class="muted">{len(rows)} {esc(L.get("nles", ""))}</small></h2>{inner}</section>'
    body = (f'<h1>{esc(L["h1"])}</h1><p class="lead">{esc(L["lead"])}</p><div class="lfolds" id="lfolds">{folders}</div><div id="lsecs">{secs}</div><p class="muted lsoon">{esc(L["soon"])}</p>')
    return shell(lang, 'learn', f'{L["h1"]} | {BRAND}', L['lead'][:160], body, {}, ver)


def gainers_page(lang, ver):
    """/crypto/gainers-losers/: biggest 24h / 7d movers among the top 1000 coins. Static first view from our data, then live (api/quote?gl=1)."""
    t = GL[lang]
    pool = [i for i in ORDERED if A[i]['cat'] == 'crypto' and METRICS[i]['chg'] is not None and (A[i].get('mcap') or 0) > 0][:1000]
    def rows(ids, key):
        out = ''
        for k, i in enumerate(ids, 1):
            v = METRICS[i]['chg'] if key == 'd' else A[i].get('c7')
            out += (f'<tr><td class="l n hide-sm">{k}</td><td class="l"><a class="asset" href="{aurl(lang, i)}">{icon(A[i])}<span><span class="nm">{esc(nm(A[i], lang))}</span>'
                    f'<span class="tk">{esc(A[i]["tk"])}</span></span></a></td><td data-p="{i}">{price(METRICS[i]["price"])}</td>'
                    f'<td class="{cls(v or 0)}">{pct(v)}</td><td class="hide-sm">{usd_h(A[i].get("mcap"))}</td></tr>')
        return out
    up = sorted(pool, key=lambda i: -(METRICS[i]['chg'] or 0))[:30]
    dn = sorted(pool, key=lambda i: (METRICS[i]['chg'] or 0))[:30]
    head = f'<tr><th class="l n hide-sm">#</th><th class="l">{esc(TR[lang]["ui"]["name"])}</th><th>{esc(TR[lang]["ui"]["price"])}</th><th id="glk">{esc(t["t24"])}</th><th class="hide-sm">{esc(MKT[lang]["mcap"])}</th></tr>'
    mcs = ''.join(f'<button type="button" data-m="{v}"{" class=on" if v == 0 else ""}>{lab}</button>' for v, lab in ((0, esc(t['all'])), (1e7, '$10M'), (1e8, '$100M'), (1e9, '$1B')))
    cfg = dict(t24=t['t24'], t7=t['t7'])
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / <a href="{url(lang, "crypto")}">{esc(TR[lang]["ui"]["crypto"])}</a> / {esc(t["nav"])}</nav>'
            f'<h1>{esc(t["h1"])}</h1><p class="lead">{esc(t["d"])}</p>'
            f'<div class="glctl" id="glbar" data-cfg="{esc(json.dumps(cfg, ensure_ascii=False))}"><div class="seg" id="glper"><button type="button" data-k="d" class="on">{esc(t["t24"])}</button><button type="button" data-k="w">{esc(t["t7"])}</button></div>'
            f'<span class="muted">{esc(t["mc"])}</span><div class="seg" id="glmc">{mcs}</div><span class="muted" id="glupd"></span></div>'
            f'<div class="glgrid"><section class="card"><h2>🚀 {esc(t["gain"])}</h2><div class="tw"><table class="mt"><thead>{head}</thead><tbody id="glup">{rows(up, "d")}</tbody></table></div></section>'
            f'<section class="card"><h2>📉 {esc(t["lose"])}</h2><div class="tw"><table class="mt"><thead>{head}</thead><tbody id="gldn">{rows(dn, "d")}</tbody></table></div></section></div>')
    return shell(lang, 'crypto/gainers-losers', f'{t["h1"]} | {BRAND}', t['d'], body, dict(glupd=t['upd']), ver)


# ===== Trading section (owner 2026-11-28): /trading/ hub + /trading/hyperliquid/ whale tracker =====
def _hl_load():
    """Snapshot for the static first view: on Vercel our own live API (/api/quote?hl=1), else data/hl.json; empty -> the page fills in the browser."""
    if os.environ.get('VERCEL') and sys.argv[0].endswith('build.py'):   # build only — api/page.py imports this module
        try:
            import urllib.request as _ur
            with _ur.urlopen(_ur.Request(SITE + '/api/quote?hl=1', headers={'User-Agent': 'WhatIfStack build'}), timeout=45) as r:
                d = json.loads(r.read().decode())
            if d.get('tr'):
                return d
        except Exception as e:
            print('hyperliquid snapshot: live API unavailable', repr(e)[:120])
    return _jload('hl.json') or {}


HLD = _hl_load()


# whale box (owner 2026-11-28: «weave the web» — every BTC/ETH/… article, news and coin page points to the whale tracker)
HL_K = {'PEPE': 'kPEPE', 'SHIB': 'kSHIB', 'BONK': 'kBONK', 'FLOKI': 'kFLOKI', 'LUNC': 'kLUNC', 'NEIRO': 'kNEIRO', 'DOGS': 'kDOGS'}
HL_MAJOR = {'BTC', 'ETH', 'SOL', 'HYPE', 'XRP', 'DOGE', 'SUI', 'BNB', 'ADA', 'AVAX', 'LINK', 'LTC', 'TRX', 'DOT', 'TON', 'ZEC', 'ENA', 'AAVE', 'UNI', 'NEAR', 'APT', 'ARB', 'OP', 'WLD', 'TAO', 'kPEPE', 'kBONK', 'FARTCOIN', 'PUMP', 'XPL', 'ASTER'}
HL_COINS = HL_MAJOR | {c['c'] for c in (HLD.get('coins') or [])} | {p['c'] for p in (HLD.get('pos') or [])}


def hl_coin(aid):
    """Hyperliquid perp name for one of our crypto assets, or None."""
    a = A.get(aid)
    if not a or a['cat'] != 'crypto':
        return None
    tk = (a.get('tk') or '').upper()
    c = HL_K.get(tk, tk)
    return c if c in HL_COINS else None


def whale_box(lang, coin):
    t = TRD[lang]
    d = HLD or {}
    cs = next((c for c in (d.get('coins') or []) if c['c'] == coin), None)
    big = next((p for p in (d.get('pos') or []) if p['c'] == coin), None)
    nn = sum(1 for p in (d.get('near') or []) if p['c'] == coin)
    tot = ((cs['l'] + cs['s']) if cs else 0) or 1
    w = f'{cs["l"] / tot * 100:.1f}' if cs else '50'
    bar = (f'<div class="hlbar"><i style="width:{w}%"></i></div><div class="hlcs">'
           f'<span class="up">{esc(t["longs"])} <i class="hv">{usd_h(cs["l"]) if cs else "…"}</i> · <i class="hn">{cs["nl"] if cs else "…"}</i></span>'
           f'<span class="dn">{esc(t["shorts"])} <i class="hv">{usd_h(cs["s"]) if cs else "…"}</i> · <i class="hn">{cs["ns"] if cs else "…"}</i></span></div>')
    return (f'<aside class="card hlbox" data-hlc="{esc(coin)}"><div class="hlbh"><a href="{url(lang, "trading/hyperliquid")}"><b>🐋 {esc(t["w_h"].format(c=coin))}</b></a></div>{bar}'
            f'<p class="hlbcta"><a class="btn sm" href="/go/hyperliquid?from=whales-{esc(coin.lower())}&l={lang}" target="_blank" rel="sponsored noopener">{esc(t["cta"])} ↗</a>'
            f' <span class="affi" title="{esc(t["aff"])}" aria-label="{esc(t["aff"])}">i</span></p></aside>')   # owner 2026-12-21: no visible «Partner link» text; the mark stays as a small ⓘ with a tooltip   # owner 2026-11-28: only the long/short ratio + the Hyperliquid button


def whale_for(lang, ids):
    for i in ids or []:
        c = hl_coin(i)
        if c:
            return whale_box(lang, c)
    return ''


def hl_who(lang, a, nm_=None):
    lab = nm_ or (a[:6] + '…' + a[-4:])
    return f'<a class="hlw" href="{url(lang, "trading/hyperliquid/trader")}?a={a}" rel="nofollow">{esc(lab)}</a>'


def hl_px(v):
    return price(v) if v is not None else '—'


def hl_tables(lang, d):
    """Server-side first view; app.js «hyperliquid» re-renders the same markup from /api/quote?hl=1 every 2 minutes."""
    t = TRD[lang]
    side = lambda s: f'<span class="hls {"up" if s == "L" else "dn"}">{esc(t["long"] if s == "L" else t["short"])}</span>'
    pnl = lambda v: f'<span class="{cls(v or 0)}">{usd_h(v)}</span>' if v is not None else '—'
    coins = ''
    for c in (d.get('coins') or [])[:8]:
        tot = (c['l'] + c['s']) or 1
        coins += (f'<div class="hlc"><div class="hlch"><b>{esc(c["c"])}</b><span>{hl_px(c.get("p"))} <span class="{cls(c.get("ch") or 0)}">{pct(c.get("ch"))}</span></span></div>'
                  f'<div class="hlbar"><i style="width:{c["l"] / tot * 100:.1f}%"></i></div>'
                  f'<div class="hlcs"><span class="up">{esc(t["longs"])} {usd_h(c["l"])} · {c["nl"]}</span><span class="dn">{esc(t["shorts"])} {usd_h(c["s"])} · {c["ns"]}</span></div></div>')
    prow = lambda p, k: (f'<tr><td class="l n hide-sm">{k}</td><td class="l">{hl_who(lang, p["a"], p.get("nm"))}</td><td class="l"><b>{esc(p["c"])}</b></td><td>{side(p["s"])}</td>'
                         f'<td class="num"><b>{usd_h(p["ntl"])}</b></td><td class="num hide-sm">{hl_px(p.get("e"))}</td><td class="num">{pnl(p.get("u"))}</td>'
                         f'<td class="num hide-sm">{(str(p["lev"]) + "×") if p.get("lev") else "—"}</td><td class="num hide-sm">{hl_px(p.get("liq"))}</td>'
                         f'<td class="num">{pctu(p["dist"]) if p.get("dist") is not None else "—"}</td></tr>')
    ph = (f'<tr><th class="l n hide-sm">#</th><th class="l">{esc(t["trader"])}</th><th class="l">{esc(t["coin"])}</th><th>{esc(t["side"])}</th><th>{esc(t["size"])}</th>'
          f'<th class="hide-sm">{esc(t["entry"])}</th><th>{esc(t["pnl"])}</th><th class="hide-sm">{esc(t["lev"])}</th><th class="hide-sm">{esc(t["liq"])}</th><th>{esc(t["dist"])}</th></tr>')
    pos = ''.join(prow(p, k) for k, p in enumerate((d.get('pos') or [])[:25], 1))
    near = ''.join(prow(p, k) for k, p in enumerate((d.get('near') or [])[:15], 1))
    best = ''.join(f'<tr><td class="l n">{k}</td><td class="l">{hl_who(lang, r["a"], r.get("nm"))}</td><td class="num">{pnl(r.get("d"))}</td><td class="num hide-sm">{usd_h(r.get("av"))}</td></tr>'
                   for k, r in enumerate(((d.get('best') or {}).get('d') or [])[:15], 1))
    accts = ''.join(f'<tr><td class="l n hide-sm">{k}</td><td class="l">{hl_who(lang, r["a"], r.get("nm"))}</td><td class="num"><b>{usd_h(r.get("av"))}</b></td><td class="num">{usd_h(r.get("ntl"))}</td>'
                    f'<td class="num hide-sm">{(str(r["lev"]) + "×") if r.get("lev") else "—"}</td><td class="num">{pnl(r.get("m"))}</td><td class="num hide-sm">{r.get("np") or 0}</td></tr>'
                    for k, r in enumerate((d.get('tr') or [])[:25], 1))
    return dict(coins=coins, ph=ph, pos=pos, near=near, best=best, accts=accts)


HLI = {"uk": {"h": "Головне зараз", "sub": "Що роблять великі трейдери, простими словами. Оновлюється кожні 2 хвилини.", "bear": "Кити ставлять на падіння", "bull": "Кити ставлять на зростання", "mix": "Кити розділились", "t_mood": "{p}% грошей найбільших трейдерів (рахунки понад $10 млн) у шортах: {s} проти {l} у лонгах.", "t_mood_l": "{p}% грошей найбільших трейдерів (рахунки понад $10 млн) у лонгах: {l} проти {s} у шортах.", "coin_h": "Де найбільша ставка", "t_coin": "На {c} кити тримають {side} на {v}. Це {p}% усіх їхніх грошей у цій монеті.", "risk_h": "Найризикованіша позиція", "t_risk": "{side} {c} на {v} з плечем {lev}×. Якщо {c} {dir} на {d}% (до {liq}), біржа її закриє.", "up": "виросте", "down": "впаде", "shorts": "шорти", "longs": "лонги", "short1": "Шорт", "long1": "Лонг", "map_h": "Карта ліквідацій", "map_d": "На яких цінах біржа примусово закриє позиції великих трейдерів. Великі смуги показують зони, де ціна може різко смикнутись.", "map_up": "Якщо {c} виросте до {p}, закриють шорти на {v}", "map_dn": "Якщо {c} впаде до {p}, закриють лонги на {v}", "now": "зараз", "what": "Що таке лонг, шорт і ліквідація?", "what_t": "Лонг це ставка на зростання, шорт це ставка на падіння. Плече множить і прибуток, і збиток. Ліквідація: коли збиток з’їдає заставу, біржа сама закриває позицію."}, "ru": {"h": "Главное сейчас", "sub": "Что делают крупные трейдеры, простыми словами. Обновляется каждые 2 минуты.", "bear": "Киты ставят на падение", "bull": "Киты ставят на рост", "mix": "Киты разделились", "t_mood": "{p}% денег крупнейших трейдеров (счета больше $10 млн) в шортах: {s} против {l} в лонгах.", "t_mood_l": "{p}% денег крупнейших трейдеров (счета больше $10 млн) в лонгах: {l} против {s} в шортах.", "coin_h": "Где самая большая ставка", "t_coin": "На {c} киты держат {side} на {v}. Это {p}% всех их денег в этой монете.", "risk_h": "Самая рискованная позиция", "t_risk": "{side} {c} на {v} с плечом {lev}×. Если {c} {dir} на {d}% (до {liq}), биржа её закроет.", "up": "вырастет", "down": "упадёт", "shorts": "шорты", "longs": "лонги", "short1": "Шорт", "long1": "Лонг", "map_h": "Карта ликвидаций", "map_d": "На каких ценах биржа принудительно закроет позиции крупных трейдеров. Большие полосы показывают зоны, где цена может резко дёрнуться.", "map_up": "Если {c} вырастет до {p}, закроют шорты на {v}", "map_dn": "Если {c} упадёт до {p}, закроют лонги на {v}", "now": "сейчас", "what": "Что такое лонг, шорт и ликвидация?", "what_t": "Лонг это ставка на рост, шорт это ставка на падение. Плечо умножает и прибыль, и убыток. Ликвидация: когда убыток съедает залог, биржа сама закрывает позицию."}, "en": {"h": "The big picture", "sub": "What the biggest traders are doing, in plain words. Updates every 2 minutes.", "bear": "Whales are betting on a drop", "bull": "Whales are betting on a rise", "mix": "Whales are split", "t_mood": "{p}% of the money of the biggest traders (accounts over $10M) is in shorts: {s} vs {l} in longs.", "t_mood_l": "{p}% of the money of the biggest traders (accounts over $10M) is in longs: {l} vs {s} in shorts.", "coin_h": "The biggest bet", "t_coin": "On {c} whales hold {side} worth {v}. That is {p}% of all their money in this coin.", "risk_h": "The riskiest position", "t_risk": "{side} {c} worth {v} at {lev}× leverage. If {c} {dir} {d}% (to {liq}), the exchange closes it.", "up": "rises", "down": "falls", "shorts": "shorts", "longs": "longs", "short1": "Short", "long1": "Long", "map_h": "Liquidation map", "map_d": "Prices at which the exchange force-closes big traders’ positions. Big bars are zones where the price can jerk sharply.", "map_up": "If {c} rises to {p}, shorts worth {v} get closed", "map_dn": "If {c} falls to {p}, longs worth {v} get closed", "now": "now", "what": "What are long, short and liquidation?", "what_t": "A long bets on a rise, a short on a drop. Leverage multiplies both profit and loss. Liquidation: when the loss eats the collateral, the exchange closes the position itself."}}


def hl_ins(lang):
    """«The big picture» + liquidation map (owner 2026-12-22: «не шаблонна інфа з API, а корисно і гарно подано»); filled by app.js from the live data."""
    if lang not in HLI:
        return ''
    t = HLI[lang]
    return (f'<section class="section hlins" id="hlins" data-t="{esc(json.dumps(t, ensure_ascii=False))}"><div class="hlinsh"><h2>{esc(t["h"])}</h2><span class="hllive"><i></i>LIVE <time></time></span></div><p class="muted hlsub">{esc(t["sub"])}</p>'
            f'<div class="hlinsg" id="hlinsg"></div>'
            f'<div class="card hlmap"><div class="hlmaph"><div><h3>{esc(t["map_h"])}</h3><p class="muted">{esc(t["map_d"])}</p></div><div class="seg" id="hlmapc"></div></div><div id="hlmapb"></div><div class="hlmapt" id="hlmapt"></div></div>'
            f'<details class="hlwhat"><summary>{esc(t["what"])}</summary><p>{esc(t["what_t"])}</p></details></section>')


def hl_sum(lang, d):
    """Big visual summary (owner 2026-12-02: «nice diagrams»): donut of all whale longs vs shorts + per-coin share bars."""
    t = TRD[lang]
    L = sum(c['l'] for c in (d.get('coins') or [])); S_ = sum(c['s'] for c in (d.get('coins') or []))
    pl = L / (L + S_) * 100 if L + S_ else 50
    bars = ''.join(f'<div class="hlsb"><b>{esc(c["c"])}</b><span class="hlsbar"><i class="l" style="width:{c["l"] / ((c["l"] + c["s"]) or 1) * 100:.1f}%"></i></span><small>{usd_h(c["l"] + c["s"])}</small></div>'
                   for c in (d.get('coins') or [])[:6])
    return (f'<div class="card hlsum" id="hlsum"><div class="hldon" style="--p:{pl:.1f}"><div><b class="up">{pl:.0f}%</b><small>{esc(t["longs"])}</small></div></div>'
            f'<div class="hlsl"><div class="hlst2"><span class="up">● {esc(t["longs"])} <b class="v">{usd_h(L)}</b></span><span class="dn">● {esc(t["shorts"])} <b class="v">{usd_h(S_)}</b></span></div>'
            f'<div class="hlsbs">{bars}</div></div></div>')


def hl_page(lang, ver):
    t, d = TRD[lang], HLD
    T = hl_tables(lang, d)
    upd = time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime(d['at'] / 1000)) if d.get('at') else ''
    meta = t['tracked'].format(n=d.get('n') or '—', v=usd_h(d.get('tot'))) if d.get('tot') else esc(t['loading'])
    cta = f'<a class="btn" href="/go/hyperliquid?from=hl-{{p}}&l={lang}" target="_blank" rel="sponsored noopener">{esc(t["cta"])} ↗</a> <span class="affi" title="{esc(t["aff"])}" aria-label="{esc(t["aff"])}">i</span>'
    seg = lambda i, opts: f'<div class="seg" id="{i}">' + ''.join(f'<button type="button" data-k="{k}"{" class=on" if j == 0 else ""}>{esc(lb)}</button>' for j, (k, lb) in enumerate(opts)) + '</div>'
    sec = lambda i, h, head, rows, extra='': (f'<section class="section card hlsec" id="{i}"><div class="hlhd"><h2>{h}</h2>{extra}</div>'
                                            f'<div class="tw"><table class="mt hlt"><thead>{head}</thead><tbody>{rows}</tbody></table></div></section>')
    faq = '<div class="faq">' + ''.join(f'<details><summary>{esc(t["q" + k])}</summary><p>{esc(t["a" + k])}</p></details>' for k in '123') + '</div>'
    tools = ''.join(f'<a class="chip" href="{url(lang, k)}">{lb}</a>' for k, lb in (
        ('crypto/gainers-losers', '🚀 ' + esc(GL[lang]['nav'])), ('crypto-exchanges/derivatives', '📊 ' + esc(XC[lang]['h_der'])),
        ('memes', '🐸 ' + esc(MEM[lang]['nav'])), ('learn', '🎓 ' + esc(LRN[lang]['nav']))) if has_page(lang, k))
    cfg = {k: t[k] for k in ('long', 'short', 'longs', 'shorts', 'm_open', 'm_add', 'm_close', 'm_liq', 'm_none', 'tracked', 'p_d', 'p_w', 'p_m', 'p_t', 'tr_none')}
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / <a href="{url(lang, "trading")}">{esc(t["nav"])}</a> / {esc(t["hl_nav"])}</nav>'
            f'<div id="hl" data-cfg="{esc(json.dumps(cfg, ensure_ascii=False))}" data-tr="{url(lang, "trading/hyperliquid/trader")}">'
            f'<h1>🐋 {esc(t["h1"])}</h1><p class="lead">{esc(t["lead"])}</p>'
            f'<p class="hlmeta"><span id="hlmeta">{meta}</span> · {esc(t["upd"])} <span id="hlupd">{upd}</span></p>'
            f'<p class="hlcta">{cta.replace("{p}", "top")}</p>'
            f'{hl_ins(lang)}'
            f'<section class="section"><h2>{esc(t["s_coins"])}</h2>{hl_sum(lang, d)}<div class="hlcoins" id="hlcoins">{T["coins"]}</div></section>'
            + sec('hlpos', esc(t['s_pos']), T['ph'], T['pos'])
            + f'<section class="section card hlsec"><div class="hlhd"><h2>{esc(t["s_moves"])}</h2></div><ul class="hlev" id="hlev"><li class="muted">{esc(t["m_none"])}</li></ul></section>'
            + sec('hlbest', '🏆 ' + esc(t['s_best']), f'<tr><th class="l n">#</th><th class="l">{esc(t["trader"])}</th><th id="hlbk">{esc(t["pnl"])}</th><th class="hide-sm">{esc(t["acct"])}</th></tr>', T['best'],
                  seg('hlper', [('d', t['p_d']), ('w', t['p_w']), ('m', t['p_m']), ('t', t['p_t'])]) + seg('hlbw', [('b', t['best']), ('w', t['worst'])]))
            + sec('hlacc', '💼 ' + esc(t['s_top']), f'<tr><th class="l n hide-sm">#</th><th class="l">{esc(t["trader"])}</th><th>{esc(t["acct"])}</th><th>{esc(t["size"])}</th><th class="hide-sm">{esc(t["lev"])}</th><th>{esc(t["pnl"])} · {esc(t["p_m"])}</th><th class="hide-sm">#</th></tr>', T['accts'])
            + f'<p class="hlcta">{cta.replace("{p}", "bottom")}</p>'
            f'<section class="section"><h2>FAQ</h2>{faq}</section>'
            f'<section class="section"><h2>{esc(t["tools"])}</h2><div class="chips">{tools}</div></section>'
            f'<p class="note">{esc(t["src"])}</p></div>')
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": t['q' + k], "acceptedAnswer": {"@type": "Answer", "text": t['a' + k]}} for k in '123']}
    body = _tidy_body(lang, body)
    return shell(lang, 'trading/hyperliquid', f'{t["title"]} | {BRAND}', t['d'], body, {'_sec': 'trading'}, ver, [ld])


def hl_trader_page(lang, ver):
    t = TRD[lang]
    cfg = {k: t[k] for k in ('long', 'short', 'tr_none', 'entry', 'mark', 'pnl', 'liq', 'lev', 'size', 'coin', 'side', 'acct', 'p_d', 'p_w', 'p_m', 'p_t', 'dist')}
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / <a href="{url(lang, "trading")}">{esc(t["nav"])}</a> / <a href="{url(lang, "trading/hyperliquid")}">{esc(t["hl_nav"])}</a> / {esc(t["tr_h1"])}</nav>'
            f'<div id="hlu" data-cfg="{esc(json.dumps(cfg, ensure_ascii=False))}"><h1 id="hluh">🐋 {esc(t["tr_h1"])}</h1><p class="muted" id="hlua"></p>'
            f'<div class="hlstats" id="hlus"><p class="muted">{esc(t["loading"])}</p></div>'
            f'<section class="section card"><h2>{esc(t["tr_pos"])}</h2><div class="tw"><table class="mt hlt"><tbody id="hlup"></tbody></table></div></section>'
            f'<section class="section card"><h2>{esc(t["tr_fills"])}</h2><div class="tw"><table class="mt hlt"><tbody id="hluf"></tbody></table></div></section>'
            f'<p class="hlcta"><a class="btn ghost" id="hlux" href="https://app.hyperliquid.xyz/" target="_blank" rel="nofollow noopener">{esc(t["ex"])} ↗</a> '
            f'<a class="btn" href="/go/hyperliquid?from=hl-trader&l={lang}" target="_blank" rel="sponsored noopener">{esc(t["cta"])} ↗</a> <span class="affi" title="{esc(t["aff"])}" aria-label="{esc(t["aff"])}">i</span></p>'
            f'<p class="note">{esc(t["src"])}</p></div>')
    return shell(lang, 'trading/hyperliquid/trader', f'{t["tr_h1"]} | {BRAND}', t['d'], body, {'_sec': 'trading'}, ver).replace(
        '<link rel="canonical"', '<meta name="robots" content="noindex, follow"><link rel="canonical"', 1)


def trading_hub(lang, ver):
    t, d = TRD[lang], HLD
    T = hl_tables(lang, d)
    hl_url = url(lang, 'trading/hyperliquid')
    # owner 2026-12-02: no «gainers» / «derivatives exchanges» cards here — instead the «who is who» whale groups (wtiers)
    W = TRDW[lang]
    tiers = (d.get('tiers') or [])
    grp = ''.join(f'<div class="wt" data-k="{k}"><span class="we">{ic}</span><div class="wtn"><b>{esc(W[2][k])}</b><small class="muted">{rg}</small></div>'
                  f'<div class="wtb"><div class="hlbar"><i class="l" style="width:50%"></i><i class="s" style="width:50%"></i></div><small class="wtv muted">—</small></div>'
                  f'<b class="wtc">—</b></div>' for k, (ic, rg) in enumerate((('🐋', '≥ $10M'), ('🦈', '$1M – 10M'), ('🐬', '$100K – 1M'), ('🐟', '< $100K'))))
    grid = (f'<section class="section card wtiers" id="wtiers" data-w="{esc(W[3])}" data-t="{esc(json.dumps(tiers))}"><h2>{esc(W[0])}</h2><p class="muted">{esc(W[1])}</p>{grp}'
            f'<a class="btn" href="{url(lang, "trading/hyperliquid")}">🐋 {esc(t["hl_nav"])} →</a></section>')
    ph = T['ph']
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / {esc(t["nav"])}</nav>'
            f'<h1>{esc(t["hub_h1"])}</h1><p class="lead">{esc(t["hub_lead"])}</p>{hl_ins(lang)}{grid}'
            f'<div id="hl" data-hub="1" data-cfg="{esc(json.dumps({k: t[k] for k in ("long", "short", "longs", "shorts", "tracked", "m_open", "m_add", "m_close", "m_liq", "m_none")}, ensure_ascii=False))}" data-tr="{url(lang, "trading/hyperliquid/trader")}">'
            f'<section class="section"><h2><a href="{hl_url}">🐋 {esc(t["s_coins"])}</a></h2>{hl_sum(lang, d)}<div class="hlcoins" id="hlcoins">{T["coins"]}</div></section>'
            f'<section class="section card hlsec" id="hlpos"><div class="hlhd"><h2>{esc(t["s_pos"])}</h2><a href="{hl_url}">{esc(t["all"])} →</a></div><div class="tw"><table class="mt hlt"><thead>{ph}</thead><tbody>{T["pos"]}</tbody></table></div></section>'
            f'</div>')
    body = _tidy_body(lang, body)
    return shell(lang, 'trading', f'{t["hub_h1"]} | {BRAND}', t['hub_lead'][:160], body, {'_sec': 'trading'}, ver)


def categories_hub(lang, ver):
    t = TG[lang]
    def card(k):
        ids = CAT_IDS[k]
        big = sorted(ids, key=lambda i: -_mc(i))[:3]
        chg = [METRICS[i]['chg'] for i in ids[:30] if METRICS[i]['chg'] is not None]
        avg = sum(chg) / len(chg) if chg else None
        logos = ''.join(icon(A[i]) for i in big)
        return (f'<a class="card catc" href="{url(lang, "categories/" + k)}"><span class="catl">{logos}</span><b>{esc(CATS[k][2][lang])}</b>'
                f'<small class="muted">{esc(t["n"].format(n=len(ids)))}</small><span class="{cls(avg or 0)}">{pct(avg)} · 24h</span></a>')
    cr = ''.join(card(k) for k in CAT_IDS if CATS[k][0] == 'c')
    st = ''.join(card(k) for k in CAT_IDS if CATS[k][0] == 's')
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / {esc(t["nav"])}</nav><h1>{esc(t["hub_h1"])}</h1><p class="lead">{esc(t["hub_d"])}</p>'
            f'<section class="section"><h2>🪙 {esc(t["crypto"])}</h2><div class="catg">{cr}</div></section>'
            f'<section class="section"><h2>🏢 {esc(t["stock"])}</h2><div class="catg">{st}</div></section>')
    return shell(lang, 'categories', f'{t["hub_h1"]} | {BRAND}', t['hub_d'], body, {}, ver)


def category_page(lang, k, ver):
    t, name = TG[lang], CATS[k][2][lang]
    ids = CAT_IDS[k]
    big = [i for i in ids if METRICS[i]['chg'] is not None][:60]
    cards = ''.join(hl_card(lang, i, nm(A[i], lang), 'chg', TR[lang]['ui']['chg']) for i in sorted(big, key=lambda i: -METRICS[i]['chg'])[:4])
    cards += f'<i class="glpool" hidden data-ids="{",".join(big)}"></i>'   # live 24h leaders (app.js)
    others = ''.join(f'<a class="chip" href="{url(lang, "categories/" + o)}">{esc(CATS[o][2][lang])}</a>' for o in CAT_IDS if o != k and CATS[o][0] == CATS[k][0])
    filt = f'<div class="toolbar"><div class="filter">{SEARCH_ICON}<input id="flt" type="search" autocomplete="off"></div></div>'
    h1, d = t['h1'].format(name=name), t['d'].format(name=name, n=len(ids))
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / <a href="{url(lang, "categories")}">{esc(t["nav"])}</a> / {esc(name)}</nav>'
            f'<h1>{esc(h1)}</h1><p class="lead">{esc(d)}</p><div class="hl">{cards}</div><div class="tabs" id="tabs" hidden></div>{filt}{table_block(lang, ids[:200])}'
            f'<section class="section"><h2>{esc(t["more"])}</h2><div class="chips">{others}</div></section>')
    page = shell(lang, 'categories/' + k, f'{h1} | {BRAND}', d, body, dict(tab='all', only=ids), ver)
    return noidx(page) if thin_page('categories/' + k) else page


def _pchg(aid, months):
    p = A[aid]['p']
    return p[-1] / p[-1 - months] - 1 if len(p) > months and p[-1 - months] else None


def _sn(i, lang):
    """Short display name for chips (owner 2026-12-22 polish): «Coca-Cola Company (The)» → «Coca-Cola», «Alphabet Inc. (Class A)» → «Alphabet»."""
    n = nm(A[i], lang)
    n = _re.sub(r'\s*\((The|Class [A-C]|MicroStrategy)\)', '', n)
    n = _re.sub(r',?\s+(Inc\.?|Corporation|Corp\.?|Company|Co\.|plc|N\.V\.|S\.A\.|AG)$', '', n.strip())
    return n.strip() or nm(A[i], lang)


def vs_slug(a, b):
    return f'compare/{a}-vs-{b}'


def _vs_duel(lang, a, b):
    """Head-to-head hero (owner 2026-12-22 «щоб кидалось в очі»): two big cards with live price + 24 h, a VS badge,
    and the 5-year «$10 a day» result as two bars; the winner gets the accent."""
    ra, rb = METRICS[a]['r5'], METRICS[b]['r5']
    def card(i, r, win):
        m = METRICS[i]
        return (f'<a class="card vsc{" win" if win else ""}" href="{aurl(lang, i)}">{icon(A[i])}<b>{esc(nm(A[i], lang))}</b>'
                f'<span class="vsp" data-p="{i}">{price(m["price"])}</span><span class="vsd {cls(m["chg"])}" data-c="{i}">{pct(m["chg"])}</span>'
                + (f'<span class="vsr"><small>{esc(VSD.get(lang, VSD["en"]))}</small><em class="{cls(r)}">{pct(r)}</em></span>' if r is not None else '') + '</a>')
    wa = ra is not None and rb is not None and ra >= rb
    wb = ra is not None and rb is not None and rb > ra
    bars = ''
    if ra is not None and rb is not None:
        mx = max(abs(ra), abs(rb)) or 1
        bar = lambda i, r, w: (f'<div class="vsbar{" win" if w else ""}"><span>{esc(nm(A[i], lang))}</span><i><b style="width:{max(3, abs(r) / mx * 100):.1f}%"'
                               f' class="{"neg" if r < 0 else ""}"></b></i><em class="{cls(r)}">{pct(r)}</em></div>')
        bars = f'<div class="vsbars">{bar(a, ra, wa)}{bar(b, rb, wb)}</div>'
    return f'<div class="vsduel">{card(a, ra, wa)}<span class="vsx">VS</span>{card(b, rb, wb)}</div>{bars}'


VSD = dict(uk='$10 щодня, 5 років', ru='$10 в день, 5 лет', en='$10 a day, 5 years', es='$10 al día, 5 años', de='10 $ täglich, 5 Jahre', pl='10 $ dziennie, 5 lat')


def vs_page(lang, a, b, ver):
    S, v = TR[lang], VS[lang]
    na, nb = nm(A[a], lang), nm(A[b], lang)
    def cell(fn, i, o=None):
        x = fn(i)
        y = fn(o) if o else None
        win = isinstance(x, float) and isinstance(y, float) and x > y   # owner 2026-12-22: the better value of each row stands out
        return f'<td class="num {cls(x or 0) if isinstance(x, float) else ""}{" vwin" if win else ""}">{pct(x) if isinstance(x, float) else x}</td>'
    rows = [(S['ui']['price'], lambda i: price(METRICS[i]['price'])), (S['ui']['chg'], lambda i: METRICS[i]['chg']),
            (v['row_mc'], lambda i: usd_h(_mc(i)) if _mc(i) else '—'),
            (v['row_y1'], lambda i: _pchg(i, 12)), (v['row_y3'], lambda i: _pchg(i, 36)), (v['row_y5'], lambda i: _pchg(i, 60)),
            (v['row_d1'], lambda i: METRICS[i]['r1']), (v['row_d3'], lambda i: METRICS[i]['r3']), (v['row_d5'], lambda i: METRICS[i]['r5']),
            (v['row_start'], lambda i: mlabel(A[i]['start'], lang))]
    th = f'<tr><th></th><th><a href="{aurl(lang, a)}">{icon(A[a])} {esc(na)}</a></th><th><a href="{aurl(lang, b)}">{icon(A[b])} {esc(nb)}</a></th></tr>'
    tb = ''.join(f'<tr><td class="l">{esc(lab)}</td>{cell(fn, a, b if k else None)}{cell(fn, b, a if k else None)}</tr>' for k, (lab, fn) in enumerate(rows))
    ra, rb = METRICS[a]['r5'], METRICS[b]['r5']
    verdict = ''
    if ra is not None and rb is not None:
        w, l = (a, b) if ra >= rb else (b, a)
        verdict = '<p class="lead">' + esc(v['verdict'].format(w=nm(A[w], lang), l=nm(A[l], lang), wr=pct(METRICS[w]['r5']), lr=pct(METRICS[l]['r5']))) + '</p>'
    chip = lambda x, y: f'<a class="chip" href="{url(lang, vs_slug(x, y))}">{esc(_sn(x, lang))} vs {esc(_sn(y, lang))}</a>'
    near = [p_ for p_ in VS_OK if p_ != (a, b) and ({p_[0], p_[1]} & {a, b})][:8]
    far = [p_ for p_ in VS_OK if not ({p_[0], p_[1]} & {a, b})][:6]
    more = ''.join(chip(x, y) for x, y in near + far)
    h1 = v['h1'].format(a=na, b=nb)
    d = v['d'].format(a=na, b=nb)
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / <a href="{url(lang, "compare")}">{esc(S["nav_cmp"])}</a> / {esc(na)} vs {esc(nb)}</nav>'
            f'<h1>{esc(h1)}</h1><p class="muted">{esc(v["lead"].format(a=na, b=nb))}</p>{_vs_duel(lang, a, b)}{verdict}'
            f'<div class="tw"><table class="rt vst"><thead>{th}</thead><tbody>{tb}</tbody></table></div>'
            f'<p class="vsw"><span hidden><button class="star" data-s="{a}">☆</button><button class="star" data-s="{b}">☆</button></span>'
            f'<button type="button" class="btn ghost" onclick="this.parentNode.querySelectorAll(\'.star\').forEach(function(s){{if(!s.classList.contains(\'on\'))s.click()}});this.classList.add(\'on\');this.firstChild.textContent=\'★ \'"><span>☆ </span>{esc(v["both"])}</button></p>'
            f'<section class="section"><h2>{esc(v["tool"])}</h2>{calc_block(lang)}</section>'
            f'<section class="section"><h2>{esc(v["more"])}</h2><div class="chips">{more}</div></section>')
    since = i2ym(max(ym2i(A[a]['start']), ym2i(A[b]['start']), END_I - 60))
    return noidx(shell(lang, vs_slug(a, b), f'{h1} | {BRAND}', d, body, dict(sel=[a, b], since=since), ver))   # index slim-down 2026-12-08


VS_OK = [(x, y) for x, y in VS_PAIRS if x in A and y in A]


# ===== «Price of A at the market cap of B» (owner 2026-12-02, marketcapof-style; only adds pages) =====
def mco_sup(i):
    """circulating supply / shares outstanding = market cap ÷ price (current)."""
    m, pr = _mc(i), METRICS[i]['price'] if i in METRICS else None
    return m / pr if m and pr else None


def mco_peak(i):
    """record market cap ≈ record price × today's supply (approximation, said on the page)."""
    sp = mco_sup(i)
    if not sp:
        return None
    rh = (A[i].get('ath') if ath_ok(A[i]) else None) if A[i]['cat'] == 'crypto' else rec_high(i)[0]
    return rh * sp if rh else None


def _mco_pairs():
    cr = [i for i in ORDERED if A[i]['cat'] == 'crypto' and not A[i].get('stable') and mco_sup(i)][:25]
    st = sorted([i for i in A if A[i]['cat'] == 'stock' and mco_sup(i)], key=lambda i: -_mc(i))[:15]
    out = []
    for grp, bs in ((cr, ('btc', 'eth', 'nvda', 'gold')), (st, ('nvda', 'aapl', 'msft', 'btc'))):
        for x in grp:
            for y in bs:
                if y in A and y != x and mco_sup(y) and _mc(y) > _mc(x):
                    out.append((x, y))
    return out


MCO_PAIRS = _mco_pairs()


MCOV = dict(uk=('Капіталізація зараз', 'Шлях ціни', 'зараз', 'ціль'), ru=('Капитализация сейчас', 'Путь цены', 'сейчас', 'цель'),
            en=('Market cap now', 'Price path', 'now', 'target'))


def _mco_viz(lang, a, b, pa, pif):
    """Owner 2026-12-22 «щоб кидалось в очі»: two bubbles sized by market cap (area ∝ value) and a price path bar now → target."""
    t = MCOV.get(lang, MCOV['en'])
    ma, mb = _mc(a) or 0, _mc(b) or 0
    if not ma or not mb:
        return ''
    big = max(ma, mb)
    da, db = max(14, 150 * (ma / big) ** .5), max(14, 150 * (mb / big) ** .5)
    fr = max(2, min(100, pa / pif * 100)) if pif else 0
    bub = lambda i, d, m, cl: (f'<div class="mcob2 {cl}"><span class="mcobc" style="--d:{d:.0f}px">{icon(A[i])}</span>'
                               f'<b>{esc(nm(A[i], lang))}</b><small>{usd_h(m)}</small></div>')
    return (f'<div class="mcoviz"><div class="mcobub"><small class="muted">{esc(t[0])}</small><div class="mcobr">{bub(a, da, ma, "ca")}{bub(b, db, mb, "cb")}</div></div>'
            f'<div class="mcopath"><small class="muted">{esc(t[1])}</small><div class="mcotrack"><i style="width:{fr:.1f}%"></i><span class="mcodot" style="left:{fr:.1f}%"></span></div>'
            f'<div class="mcoends"><span><small>{esc(t[2])}</small><b data-p="{a}">{price(pa)}</b></span><span class="r"><small>{esc(t[3])}</small><b class="good" data-mcot>{price(pif)}</b></span></div></div></div>')


def _thn(x, lang):
    """«122,517,265» → «122 517 265» in languages that group thousands with a space."""
    return x.replace(',', '\u00a0') if lang in ('uk', 'ru', 'pl', 'fr', 'cs', 'sv', 'fi') and '.' not in x else x


def mco_box(lang, a, b):
    """result card; live: app.js recalculates price_if = live price of B × supply B ÷ supply A."""
    M = MCO[lang]
    sa, sb = mco_sup(a), mco_sup(b)
    pa, pif = METRICS[a]['price'], METRICS[b]['price'] * sb / sa
    pk = mco_peak(b)
    rows = ''.join(f'<tr><td class="l">{esc(lab)}</td><td class="num">{x}</td><td class="num">{y}</td></tr>' for lab, x, y in (
        (M['price'], f'<b data-p="{a}">{price(pa)}</b>', f'<b data-p="{b}">{price(METRICS[b]["price"])}</b>'),
        (M['mc'], usd_h(_mc(a)), usd_h(_mc(b))),
        (M['sup'], _thn(_num(sa, 0), lang), _thn(_num(sb, 0), lang))))
    th = f'<tr><th></th><th><a href="{aurl(lang, a)}">{icon(A[a])} {esc(nm(A[a], lang))}</a></th><th><a href="{aurl(lang, b)}">{icon(A[b])} {esc(nm(A[b], lang))}</a></th></tr>'
    peak = (f'<div class="mcopk"><small class="muted">{esc(M["peak"].format(b=nm(A[b], lang)))}</small><b>{price(pk / sa)}</b>'
            f'<span class="good">×{_num(pk / sa / pa, 1)}</span></div>') if pk and pk > _mc(b) * 1.01 else ''
    return (f'<div class="card mcobox" data-mco="{a}" data-b="{b}" data-sa="{sa:.6g}" data-sb="{sb:.6g}">'
            f'<div class="mcoh"><div><small class="muted">{esc(M["h1"].format(a=nm(A[a], lang), b=nm(A[b], lang)))}</small>'
            f'<div class="mcov good" data-mcov>{price(pif)}</div></div><div class="mcox"><small class="muted">{esc(M["x"])}</small><b data-mcox>×{_num(pif / pa, 2)}</b></div></div>'
            f'{_mco_viz(lang, a, b, pa, pif)}{peak}<div class="tw"><table class="rt"><thead>{th}</thead><tbody>{rows}</tbody></table></div>'
            f'<p class="muted mcon" data-nt="{esc(M["note"])}">{esc(M["note"].format(a=nm(A[a], lang)))}</p></div>')


_MCO_SET = None
_MCO_POOL = {}


def mco_targets(aid, k=2):
    """Who to compare an asset with (owner 2026-12-04: «only 2, where the numbers are big — interesting»): only BIGGER assets,
    crypto → Bitcoin, Ethereum (then the giants Nvidia/Apple/Microsoft); stocks → the sector leader, Nvidia, Apple, Microsoft, Bitcoin."""
    a = A[aid]
    if a['cat'] not in ('crypto', 'stock') or a.get('stable') or not mco_sup(aid):
        return []
    ma = _mc(aid)
    if not ma:
        return []
    if a['cat'] == 'crypto':
        cand = ['btc', 'eth', 'nvda', 'aapl', 'msft']
    else:
        if 'stock' not in _MCO_POOL:
            _MCO_POOL['stock'] = sorted([i for i in A if A[i]['cat'] == 'stock' and mco_sup(i) and _mc(i)], key=lambda i: -_mc(i))
        sec = (stock_stats(a) or {}).get('sec')
        lead = [i for i in _MCO_POOL['stock'] if sec and (stock_stats(A[i]) or {}).get('sec') == sec][:1]
        cand = lead + ['nvda', 'aapl', 'msft', 'btc']
    out = []
    for i in cand:
        if i in A and i != aid and i not in out and mco_sup(i) and _mc(i) > ma * 1.3:
            out.append(i)
    return sorted(out[:k], key=_mc)


def mco_asset_block(lang, aid):
    """«What if A were as big as B» lines under the asset description; numbers live (data-mco, same calc as /market-cap-of/)."""
    global _MCO_SET
    ts = mco_targets(aid)
    if not ts:
        return ''
    if _MCO_SET is None:
        _MCO_SET = set(MCO_PAIRS)
    M, H = MCO[lang], MCOA[lang]
    a, sa, pa = A[aid], mco_sup(aid), METRICS[aid]['price']
    na = esc(nm(a, lang))
    rows = ''
    for b in ts:
        sb = mco_sup(b)
        pif = METRICS[b]['price'] * sb / sa
        x = pif / pa
        href = url(lang, f'market-cap-of/{aid}/{b}') if lang in MCO_LANGS and (aid, b) in _MCO_SET else url(lang, 'market-cap-of') + f'?a={aid}&b={b}'
        txt = esc(MCOC[lang]).format(a=f'<b>{na}</b>', b=f'<b>{esc(nm(A[b], lang))}</b>', ta=esc(a['tk']), p=f'<strong class="good" data-mcov>{price(pif)}</strong>',
                                     x=f'<em data-mcop>+{_num((x - 1) * 100, 0)}%</em>')
        rows += (f'<a class="mcoar" href="{href}" data-mco="{aid}" data-b="{b}" data-sa="{sa:.6g}" data-sb="{sb:.6g}">'
                 f'<span class="mcoi">{icon(a)}{icon(A[b])}</span><span class="mcot2">{txt}</span><i>→</i></a>')
    return (f'<section class="card section mcoa"><h2>⚖️ {esc(H[0].format(a=nm(a, lang)))}</h2>{rows}'
            f'<p><a class="more" href="{url(lang, "market-cap-of")}?a={aid}">{esc(H[1])} →</a></p></section>')


def mco_picker(lang, a, b):
    """two asset pickers (button → panel with search, Crypto/Stocks tabs, icon list) and a swap button; filled by app.js from WIX.IDX + mco.json."""
    M, u = MCO[lang], TR[lang]['ui']
    def one(k, i, lab):
        return (f'<div class="mcos" data-k="{k}"><small class="muted">{esc(lab)}</small><button type="button" class="mcob {k}">{icon(A[i])}<b>{esc(nm(A[i], lang))}</b>'
                f'<span class="muted">{esc(A[i]["tk"])}</span><i class="car">▾</i></button>'
                f'<div class="mcod" hidden><input type="search" placeholder="{esc(u["filter"])}" autocomplete="off"><div class="seg mcot"><button type="button" data-c="crypto" class="on">{esc(u["crypto"])}</button>'
                f'<button type="button" data-c="stock">{esc(u["stock"])}</button></div><div class="mcol"></div></div></div>')
    return (f'<div class="mcopk2" data-a="{a}" data-b="{b}">{one("a", a, M["a"])}<button type="button" class="mcosw" aria-label="swap">⇄</button>{one("b", b, M["b"])}</div>')


def mco_cards(lang, pairs):
    M = MCO[lang]
    out = ''
    for x, y in pairs:
        sa, sb = mco_sup(x), mco_sup(y)
        pif = METRICS[y]['price'] * sb / sa
        out += (f'<a class="card mcoc" href="{url(lang, f"market-cap-of/{x}/{y}")}"><span class="mcoi">{icon(A[x])}{icon(A[y])}</span>'
                f'<b>{esc(nm(A[x], lang))} <span class="muted">→</span> {esc(nm(A[y], lang))}</b>'
                f'<span class="mcocv"><strong class="good">{price(pif)}</strong><em>×{_num(pif / METRICS[x]["price"], 1)}</em></span></a>')
    return f'<div class="mcogrid">{out}</div>'


def mco_h1(M, a, b):
    t = esc(M['h1'])
    return t.replace('{a}', f'<span class="ca">{a}</span>').replace('{b}', f'<span class="cb">{b}</span>')


def mco_pair_page(lang, a, b, ver):
    M = MCO[lang]
    na, nb, ta = nm(A[a], lang), nm(A[b], lang), A[a]['tk']
    sa, sb = mco_sup(a), mco_sup(b)
    pif = METRICS[b]['price'] * sb / sa
    x = pif / METRICS[a]['price']
    lead = M['lead'].format(a=na, b=nb, ta=ta, p=price(pif), x='×' + _num(x, 1))
    near = [p_ for p_ in MCO_PAIRS if p_ != (a, b) and (p_[0] == a or p_[1] == b)][:9]
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / <a href="{url(lang, "market-cap-of")}">{esc(M["hub_h1"])}</a> / {esc(na)} → {esc(nb)}</nav>'
            f'<div class="mcohero"><h1>{mco_h1(M, esc(na), esc(nb))}</h1><p class="lead">{esc(lead)}</p>{mco_picker(lang, a, b)}</div>'
            f'<div id="mcohub">{mco_box(lang, a, b)}</div>'
            f'<p><a class="btn" href="{aurl(lang, a)}">{icon(A[a])} {esc(na)} →</a></p>'
            f'<section class="section"><h2>{esc(M["more"])}</h2>{mco_cards(lang, near)}</section>')
    return noidx(shell(lang, f'market-cap-of/{a}/{b}', M['title'].format(a=na, ta=ta, b=nb) + f' | {BRAND}', M['d'].format(a=na, ta=ta, b=nb), body, {}, ver))   # index slim-down 2026-12-08


FNGD = _jload('fng.json')
_FNGS = {}


def fng_zone(v):
    return 0 if v < 25 else 1 if v < 45 else 2 if v < 56 else 3 if v < 76 else 4


def fng_stats():
    """Bitcoin's change 30/90/365 days after each day, grouped by the Fear & Greed zone of that day (data/fng.json)."""
    if 'z' in _FNGS:
        return _FNGS
    v, b = FNGD.get('v') or [], FNGD.get('btc') or []
    z = [{'n': 0, 30: [], 90: [], 365: []} for _ in range(5)]
    for i, x in enumerate(v):
        if x is None or i >= len(b) or not b[i]:
            continue
        k = fng_zone(x)
        z[k]['n'] += 1
        for h in (30, 90, 365):
            if i + h < len(b) and b[i + h]:
                z[k][h].append(b[i + h] / b[i] - 1)
    for k in z:
        for h in (30, 90, 365):
            r = k[h]
            k[h] = (sum(r) / len(r), sum(1 for x in r if x > 0) / len(r), len(r)) if r else None
    _FNGS['z'] = z
    return _FNGS


def fng_chart(lang):
    import math
    v, b, st = FNGD.get('v') or [], FNGD.get('btc') or [], FNGD.get('start')
    if not v or not st:
        return ''
    d0 = date.fromisoformat(st)
    wk = []
    for i in range(0, len(v), 7):
        vv = [x for x in v[i:i + 7] if x is not None]
        bb = [x for x in b[i:i + 7] if x]
        if vv and bb:
            wk.append((d0 + timedelta(i), sum(vv) / len(vv), bb[-1]))
    if len(wk) < 10:
        return ''
    W, H1, top, gap, H2 = 1000, 220, 10, 24, 90
    n = len(wk)
    lo, hi = math.log(min(x[2] for x in wk)), math.log(max(x[2] for x in wk))
    X = lambda i: 40 + (W - 50) * i / (n - 1)
    Y = lambda p: top + H1 - (math.log(p) - lo) / (hi - lo) * H1
    line = ' '.join(f'{X(i):.1f},{Y(x[2]):.1f}' for i, x in enumerate(wk))
    cols = ['#e5484d', '#f59e0b', '#eab308', '#84cc16', '#14a44d']
    y2 = top + H1 + gap
    bw = max((W - 50) / n, 1.2)
    bars = ''.join(f'<rect x="{X(i) - bw / 2:.1f}" y="{y2 + H2 - x[1] / 100 * H2:.1f}" width="{bw:.2f}" height="{x[1] / 100 * H2:.1f}" fill="{cols[fng_zone(x[1])]}"/>' for i, x in enumerate(wk))
    yrs = ''
    for i, x in enumerate(wk):
        if i and x[0].year != wk[i - 1][0].year:
            yrs += (f'<line x1="{X(i):.1f}" x2="{X(i):.1f}" y1="{top}" y2="{y2 + H2}" stroke="currentColor" stroke-opacity=".08"/>'
                    f'<text x="{X(i) + 3:.1f}" y="{y2 + H2 + 14}" font-size="11" fill="currentColor" fill-opacity=".55">{x[0].year}</text>')
    ticks = ''
    for p in (1e3, 3e3, 1e4, 3e4, 1e5, 3e5):
        if math.exp(lo) <= p <= math.exp(hi):
            ticks += f'<text x="0" y="{Y(p) + 4:.1f}" font-size="11" fill="currentColor" fill-opacity=".55">${int(p / 1000)}K</text>'
    lab = TR[lang]['w']['fng']
    return (f'<svg class="fngch" viewBox="0 0 {W} {y2 + H2 + 20}" preserveAspectRatio="none" role="img" aria-label="{esc(lab)}">{yrs}{ticks}'
            f'<polyline points="{line}" fill="none" stroke="#f7931a" stroke-width="2"/>'
            f'<text x="44" y="{y2 - 6}" font-size="11" fill="currentColor" fill-opacity=".55">0–100</text>{bars}</svg>')


def _fng_after(lang, F, labs, cols, z0, st):
    """Owner 2026-12-22: what Bitcoin did 30/90/365 days after days in each zone (fng_stats; strings after_* existed but the block
    was not on the page). Today's zone is highlighted; history, not a forecast."""
    z = fng_stats().get('z') or []
    if not z or not st:
        return ''
    def c(r):
        if not r:
            return '<td class="num">—</td>'
        avg, up, n = r
        return f'<td class="num"><b class="{cls(avg)}">{pct(avg)}</b><small title="{esc(F["c_pos"])}">↑ {up * 100:.0f}%</small></td>'
    rows = ''.join(f'<tr class="{"on" if k == z0 else ""}"><td class="l"><span class="fngzp" style="--c:{cols[k]}">{esc(labs[k])}</span></td>'
                   f'<td class="num hide-sm">{_thn(_num(z[k]["n"], 0), lang)}</td>{c(z[k][30])}{c(z[k][90])}{c(z[k][365])}</tr>' for k in range(5))
    r = z[z0][365]
    today = ''
    if r:
        today = (f'<div class="fngnow" style="--c:{cols[z0]}"><div class="fngnb"><b>{r[1] * 100:.0f}%</b><small>{esc(F["c_pos"])}</small></div>'
                 f'<p>{esc(F["today_line"].format(z=labs[z0], p=f"{r[1] * 100:.0f}%", r=pct(r[0])))}</p></div>')
    th = f'<tr><th class="l">{esc(F["c_zone"])}</th><th class="hide-sm">{esc(F["c_days"])}</th><th>{esc(F["c_30"])}</th><th>{esc(F["c_90"])}</th><th>{esc(F["c_365"])}</th></tr>'
    return (f'<section class="section fngaft"><h2>{esc(F["after_h"])}</h2><p class="muted">{esc(F["after_lead"].format(s=st[:4]))}</p>{today}'
            f'<div class="tw card"><table class="rt fngt"><thead>{th}</thead><tbody>{rows}</tbody></table></div><p class="muted small">{esc(F["after_note"])}</p></section>')


def fng_page(lang, ver):
    F, w = FNGP[lang], TR[lang]['w']
    labs = w['fng_l'].split('|')
    vals = FNGD.get('v') or []
    fv = (G.get('fng') or [None])[0]
    if fv is None and vals:
        fv = vals[-1]
    cols = ['#e5484d', '#f97316', '#eab308', '#84cc16', '#16a34a']
    def ago(k):
        return vals[-1 - k] if len(vals) > k and vals[-1 - k] is not None else None
    hist = ''
    for lab, x in ((w['yday'], ago(1)), (w['week'], ago(7)), (w['month'], ago(30)), (F['year'], ago(365))):
        if x is None:
            continue
        z = fng_zone(x)
        hist += (f'<div class="fngh"><span>{esc(lab)}</span><div class="fnghv"><b style="color:{cols[z]}">{x}</b><i>{esc(labs[z])}</i></div>'
                 f'<div class="fnghb"><s style="width:{x}%;background:{cols[z]}"></s></div></div>')
    z0 = fng_zone(fv) if fv is not None else 2
    ang = -90 + (fv or 0) * 1.8
    arc = ''.join(f'<stop offset="{k * 25}%" stop-color="{c}"/>' for k, c in enumerate(cols))
    gauge = (f'<svg class="fngsv" viewBox="-12 0 264 140" aria-hidden="true"><defs><linearGradient id="fgg" x1="0" x2="1">{arc}</linearGradient></defs>'
             f'<path d="M20 120 A100 100 0 0 1 220 120" fill="none" stroke="var(--line)" stroke-width="18" stroke-linecap="round"/>'
             f'<path d="M20 120 A100 100 0 0 1 220 120" fill="none" stroke="url(#fgg)" stroke-width="18" stroke-linecap="round"/>'
             + ''.join(f'<text x="{120 + 120 * __import__("math").cos(__import__("math").pi * (1 - t / 100)):.0f}" y="{124 - 116 * __import__("math").sin(__import__("math").pi * (1 - t / 100)):.0f}" font-size="9" text-anchor="middle" fill="currentColor" fill-opacity=".45">{t}</text>' for t in (0, 25, 50, 75, 100)) +
             f'<g id="fngnd" style="transform:rotate({ang:.1f}deg);transform-origin:120px 120px"><line x1="120" y1="120" x2="120" y2="36" stroke="currentColor" stroke-width="4" stroke-linecap="round"/></g>'
             f'<circle cx="120" cy="120" r="9" fill="currentColor"/></svg>')
    hero = (f'<div class="card fnghero" id="fngpage"><div class="fngg">{gauge}<div class="fgv"><span class="muted">{esc(F["now"])}</span>'
            f'<b id="fngv" style="color:{cols[z0]}">{fv if fv is not None else "—"}</b><span id="fngl" class="fngz" style="background:{cols[z0]}">{esc(labs[z0]) if fv is not None else ""}</span></div></div>'
            f'<div class="fnghs">{hist}</div></div>')
    # interactive chart data: weekly [days since start, avg index, last BTC close]
    v, b, st = FNGD.get('v') or [], FNGD.get('btc') or [], FNGD.get('start')
    pts = []
    for k in range(0, len(v), 7):
        vv = [x for x in v[k:k + 7] if x is not None]
        bb = [x for x in b[k:k + 7] if x]
        if vv and bb:
            pts.append([k, round(sum(vv) / len(vv)), round(bb[-1])])
    chart = ''
    if pts and st:
        cfg = json.dumps({'s': st, 'p': pts, 'z': labs, 'c': cols, 'intl': TR[lang]['intl']}, separators=(',', ':'))
        chart = (f'<section class="section"><h2>{esc(F["chart_h"].format(y=st[:4]))}</h2><div class="card fngcw">'
                 f'<div class="fngtabs" id="fngr"><button data-r="1">1Y</button><button data-r="3">3Y</button><button data-r="0" class="on">{st[:4]}–</button></div>'
                 f'<div class="fngbox" id="fngbox">{fng_chart(lang)}'
                 f'<div class="fngtip" id="fngtip" hidden></div></div>'
                 f'<div class="fnglg"><span><i style="background:#f7931a"></i>BTC</span>' + ''.join(f'<span><i style="background:{c}"></i>{esc(l)}</span>' for c, l in zip(cols, labs)) + '</div>'
                 f'<script type="application/json" id="fngd">{cfg}</script></div>'
                 f'<p class="muted small">{esc(F["chart_note"])}</p></section>')
    txt = ''.join(f'<section class="section"><h2>{esc(F[h])}</h2><p>{esc(F[t])}</p></section>'
                  for h, t in (('what_h', 'what_p'), ('how_h', 'how_p'), ('read_h', 'read_p'), ('dca_h', 'dca_p')))
    links = (f'<p class="fngl"><a class="btn ghost" href="{aurl(lang, "btc")}">{icon(A["btc"])} Bitcoin</a> <a class="btn ghost" href="{url(lang, "ath")}">ATH</a> '
             f'<a class="btn ghost" href="{url(lang, "compare")}">{esc(TR[lang]["nav_cmp"])}</a></p>')
    after = _fng_after(lang, F, labs, cols, z0, st) if F.get('after_h') else ''
    faq = ''.join(f'<details class="card faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in F['faq'])
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in F['faq']]}
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / {esc(F["h1"])}</nav><h1>{esc(F["h1"])}</h1><p class="lead">{esc(F["lead"])}</p>'
            f'{hero}{after}{chart}{links}{txt}<section class="section"><h2>{esc(F["faq_h"])}</h2>{faq}</section><p class="muted small">{esc(F["src"])}</p>')
    return shell(lang, 'fear-and-greed', F['title'], F['d'], body, {}, ver, [ld])


def mco_hub(lang, ver):
    M = MCO[lang]
    a0, b0 = ('xrp' if 'xrp' in A else 'eth'), 'btc'
    cards = mco_cards(lang, MCO_PAIRS[:24]) if lang in MCO_LANGS else ''
    body = (f'<div class="mcohero"><h1>{mco_h1(M, "A", "B") if lang in MCO_LANGS else esc(M["hub_h1"])}</h1><p class="lead">{esc(M["hub_lead"])}</p>{mco_picker(lang, a0, b0)}</div>'
            f'<div id="mcohub">{mco_box(lang, a0, b0)}</div>'
            + (f'<section class="section"><h2>{esc(M["more"])}</h2>{cards}</section>' if cards else ''))
    return shell(lang, 'market-cap-of', M['hub_h1'] + f' | {BRAND}', M['hub_lead'], body, {}, ver)


def stock_ctry(lang, a, st):
    mk = a.get('mkt') or ('us' if (st.get('cty') or 'United States') == 'United States' else None)
    try:
        return CTRY[lang][3][mk][0] if mk else st.get('cty', '')
    except (KeyError, IndexError, TypeError):
        return st.get('cty', '')


def stock_facts(lang, aid):
    """Key numbers for a stock in display form (USD), or {} when there is no data."""
    a, m = A[aid], METRICS[aid]
    st = stock_stats(a)
    if not st:
        return {}
    k, c = KS[lang], st.get('ccy')
    cur = m['price']
    lc = to_usd(1.0, c) or None   # local listing currency -> USD factor for per-share values
    tgt = st['tgt'] * lc if st.get('tgt') and lc else None
    h52 = st['h52'] * lc if st.get('h52') and lc else None
    l52 = st['l52'] * lc if st.get('l52') and lc else None
    fc = st.get('fcy') or c
    # dividend yield from the dividend per share (yfinance's own yield field switched units between versions)
    lm = to_usd_main(1.0, c)   # dividends per share come in the main unit (GBP, not pence)
    dy = (st['dps'] * lm / cur) if st.get('dps') and lm and cur else (st.get('dy') if (st.get('dy') or 0) < 0.25 else None)
    f = dict(name=nm(a, lang), tk=a['tk'], sec=SECT[lang].get(st.get('sec'), st.get('sec') or ''), cty=stock_ctry(lang, a, st),
             mcap=to_usd_main(st.get('mcap'), c), rev=to_usd(st.get('rev'), fc), ni=to_usd(st.get('ni'), fc), revg=st.get('revg'), pm=st.get('pm'),
             pe=st.get('pe'), dy=dy, beta=st.get('beta'), tgt=tgt, h52=h52, l52=l52, cur=cur, n=st.get('nan'),
             rec=k.get(st.get('rec') or '', None), ern=st.get('ern'), emp=st.get('emp'), d=st.get('d', ''))
    return f


def _when(ts, lang):
    try:
        d = datetime.fromtimestamp(int(ts), timezone.utc).date()
    except (TypeError, ValueError, OSError):
        return None
    return d if d >= date.fromisoformat(UPDATED[:10]) else None


def stock_summary(lang, f):
    k = KS[lang]
    out = []
    if f.get('sec') and f.get('cty'):
        out.append(k['s_intro'].format(name=f['name'], tk=f['tk'], sec=f['sec'], cty=f['cty']))
    if f.get('mcap'):
        out.append(k['s_size'].format(mcap=usd(f['mcap'])))
    if f.get('rev') and f.get('revg') is not None:
        out.append(k['s_rev'].format(rev=usd(f['rev']), revg=pct(f['revg'])))
    if f.get('ni') is not None and f.get('rev'):
        if f['ni'] > 0 and f.get('pm'):
            out.append(k['s_profit'].format(pm=usd(100 * f['pm'])))
        elif f['ni'] < 0:
            out.append(k['s_loss'].format(ni=usd(-f['ni'])))
    if f.get('pe') and 0 < f['pe'] < 500:
        out.append(k['s_pe'].format(pe=_num(f['pe'], 0 if f['pe'] >= 10 else 1)))
    if f.get('h52') and f.get('l52') and f.get('cur') and f['h52'] > f['l52']:
        out.append(k['s_52'].format(below=pctu(max(0, 1 - f['cur'] / f['h52'])), above=pctu(max(0, f['cur'] / f['l52'] - 1))))
    if f.get('dy'):
        out.append(k['s_div'].format(dy=pctu(f['dy'])))
    elif f.get('mcap'):
        out.append(k['s_nodiv'])
    if f.get('rec') and f.get('n') and f.get('tgt') and f.get('cur'):
        out.append(k['s_an'].format(n=f['n'], rec=f['rec'], tgt=usd(f['tgt']), up=pct(f['tgt'] / f['cur'] - 1)))
    return out


def stock_block(lang, aid):
    """Key numbers + plain-language summary + analysts for stocks/ETFs with Yahoo stats (20 languages)."""
    f = stock_facts(lang, aid)
    if not f:
        return ''
    k = KS[lang]
    tiles = []
    def tile(lab, val, sub=''):
        tiles.append(f'<div class="ks"><span>{esc(lab)}</span><b>{val}</b>{f"<small>{sub}</small>" if sub else ""}</div>')
    wr = world_rank(aid)
    if f.get('mcap'): tile(k['mcap'], usd_h(f['mcap']), f'<a href="{url(lang, "largest-companies")}">{esc(LC[lang]["world"].format(n=wr))}</a>' if wr else '')
    yc = year_chg(aid)
    if yc is not None: tile(LC[lang]['year'], f'<span class="{cls(yc)}">{pct(yc)}</span>')
    if f.get('pe') and f['pe'] > 0: tile(k['pe'], _num(f['pe'], 1))
    tile(k['div'], pctu(f['dy']) if f.get('dy') else esc(k['divno']))
    if f.get('rev'): tile(k['rev'], usd_h(f['rev']), f'<span class="{cls(f.get("revg"))}">{pct(f["revg"])}</span>' if f.get('revg') is not None else '')
    if f.get('ni') is not None: tile(k['ni'], f'<span class="{cls(f["ni"])}">{"−" if f["ni"] < 0 else ""}{usd_h(abs(f["ni"]))}</span>', f'{esc(k["pm"])}: {pctu(f["pm"]) if f["pm"] >= 0 else pct(f["pm"])}' if f.get('pm') is not None else '')
    if f.get('beta') is not None:
        b = f['beta']
        tile(k['beta'], _num(b, 2), esc(k['b_lo'] if b < 0.8 else k['b_hi'] if b > 1.2 else k['b_mid']))
    if f.get('emp'): tile(k['emp'], _num(f['emp'], 0))
    if f.get('sec'): tile(k['sec'], esc(f['sec']))
    rng = ''
    if f.get('h52') and f.get('l52') and f['h52'] > f['l52'] and f.get('cur'):
        x = min(100, max(0, (f['cur'] - f['l52']) / (f['h52'] - f['l52']) * 100))
        rng = (f'<div class="k52"><span>{esc(k["r52"])}</span><div class="k52b"><i style="left:{x:.1f}%"></i></div>'
               f'<div class="k52l"><span>{esc(k["lo"])} {usd_h(f["l52"])}</span><span>{esc(k["hi"])} {usd_h(f["h52"])}</span></div></div>')
    an = ''
    if f.get('rec') and f.get('tgt') and f.get('cur'):
        up = f['tgt'] / f['cur'] - 1
        an = (f'<div class="kan"><span>{esc(k["an"])}{f" · {f[chr(110)]}" if f.get("n") else ""}</span><b>{esc(f["rec"])}</b>'
              f'<small>{esc(k["tgt"])}: {usd_h(f["tgt"])} <span class="{cls(up)}">({pct(up)})</span></small></div>')
    ed = _when(f.get('ern'), lang)
    ern = f'<div class="kan"><span>{esc(k["ern"])}</span><b>{ed.isoformat()}</b></div>' if ed else ''
    summ = stock_summary(lang, f)
    smn = _sm_links(lang, aid) if lang in SM_LANGS and sm_ok(aid, 'market-cap') else ''
    return (f'<section class="section kstats"><h2>{esc(k["h"])} · {esc(f["tk"])}</h2>{smn}<div class="kgrid"><div class="card kcard"><div class="ktiles">{"".join(tiles)}</div>{rng}</div>'
            f'<div class="card kside">{an}{ern}<h3>{esc(k["sum_h"])}</h3><p>{esc(" ".join(summ))}</p><p class="muted ksrc">{esc(k["src"].format(d=f["d"]).replace("Yahoo Finance", "Moscow Exchange (MOEX)") if (A[aid].get("yahoo") or "").startswith("MOEX:") else k["src"].format(d=f["d"]))} {esc(k["notadv"])}</p></div></div></section>')



ANW = {'en': 'analysis', 'uk': 'аналіз', 'ru': 'анализ', 'es': 'análisis', 'de': 'Analyse', 'pt': 'análise', 'pl': 'analiza', 'tr': 'analiz',
       'fr': 'analyse', 'it': 'analisi', 'nl': 'analyse', 'id': 'analisis', 'vi': 'phân tích', 'th': 'บทวิเคราะห์', 'hi': 'विश्लेषण', 'ja': '分析',
       'ko': '분석', 'zh': '分析', 'ar': 'تحليل', 'fil': 'pagsusuri'}


TOCW = {'en': 'In this analysis', 'uk': 'У цьому аналізі', 'ru': 'В этом анализе', 'es': 'En este análisis', 'pt': 'Nesta análise', 'de': 'In dieser Analyse',
        'fr': 'Dans cette analyse', 'it': 'In questa analisi', 'pl': 'W tej analizie', 'tr': 'Bu analizde', 'nl': 'In deze analyse', 'id': 'Dalam analisis ini',
        'vi': 'Trong bài phân tích', 'th': 'ในบทวิเคราะห์นี้', 'hi': 'इस विश्लेषण में', 'ja': 'この分析の内容', 'ko': '이 분석의 내용', 'zh': '本文内容',
        'ar': 'في هذا التحليل', 'fil': 'Sa pagsusuring ito'}


def analysis_block(lang, aid):
    """Full written analysis of the asset (content/profiles/<lang>/<id>.md with `kind: analysis`), shown in full on the page."""
    prof = PROFILES.get(lang, {}).get(aid)
    if not prof or prof.get('kind') != 'analysis':
        return ''
    # owner 2026-11-23: the text looked like «half a page» — wide screens get a sticky table of contents on the right (filled by app.js)
    return (f'<section class="section card anl" id="analysis"><div class="anlw"><div class="anlm"><h2>{esc(prof.get("title", ""))}</h2>'
            f'<p class="muted anld">{author_byline(lang)} · {esc(prof.get("date", ""))}</p><div class="artbody clamp" data-more="{esc(XC[lang]["more"])}">{md(prof["body"], lang)}</div></div>'
            f'<aside class="anltoc" data-h="{esc(TOCW.get(lang, TOCW["en"]))}" hidden></aside></div></section>'
            + _track_block(lang, [aid]) + xoffer_ph(lang))   # the analysis reads like an article (whale box is already higher on the coin page): same «Track it» call to action as news and articles

def stock_faq(lang, aid):
    f = stock_facts(lang, aid)
    if not f:
        return []
    k, n = KS[lang], f['name']
    s = stock_summary(lang, f)
    out = []
    if s:
        out.append((k['q_what'].format(name=n), ' '.join(s[:3])))
    out.append((k['q_div'].format(name=n), k['s_div'].format(dy=pctu(f['dy'])) if f.get('dy') else k['s_nodiv']))
    if f.get('pe') and 0 < f['pe'] < 500:
        out.append((k['q_pe'].format(name=n), k['s_pe'].format(pe=_num(f['pe'], 1))))
    ed = _when(f.get('ern'), lang)
    if ed:
        out.append((k['q_ern'].format(name=n), ed.isoformat()))
    if f.get('rec') and f.get('n') and f.get('tgt') and f.get('cur'):
        out.append((k['q_an'].format(name=n), k['s_an'].format(n=f['n'], rec=f['rec'], tgt=usd(f['tgt']), up=pct(f['tgt'] / f['cur'] - 1)) + ' ' + k['notadv']))
    return out



LC_TABS = [('mcap', ''), ('rev', 'revenue'), ('ni', 'earnings'), ('emp', 'employees'), ('div', 'dividend'), ('pe', 'pe-ratio')]
_LCU = {}


def lc_universe():
    """Stocks with key stats: dict id -> numbers in USD (market cap, revenue, earnings, employees, dividend yield, P/E)."""
    if _LCU:
        return _LCU
    for aid, a in A.items():
        if a['cat'] != 'stock':
            continue
        st = stock_stats(a)
        mc = STOCKINFO.get(a.get('yahoo') or '', {}).get('mcap') if st else None
        if not mc:
            continue
        c, fc = st.get('ccy'), st.get('fcy') or st.get('ccy')
        lcf = to_usd_main(1.0, c)   # dividends per share in the main unit
        cur = METRICS[aid]['price']
        dy = (st['dps'] * lcf / cur) if st.get('dps') and lcf and cur else None
        _LCU[aid] = dict(mcap=mc, rev=to_usd(st.get('rev'), fc), ni=to_usd(st.get('ni'), fc), emp=st.get('emp'),
                         div=dy if dy and dy < 0.25 else None, pe=st.get('pe') if st.get('pe') and 0 < st['pe'] < 300 else None,
                         mkt=a.get('mkt') or 'us', web=(st.get('web') or '').lower().replace('https://', '').replace('http://', '').replace('www.', '').strip('/'))
    seen = {}   # one row per company: share classes / ADR + home listing share a website -> keep the better-known listing
    for aid in sorted(_LCU, key=lambda i: ORD.get(i, 1e9)):
        w = _LCU[aid]['web']
        if w and w in seen:
            del _LCU[aid]
        elif w:
            seen[w] = aid
    return _LCU


_RANKED = {}


def ranked(cat, sector=None):
    """Assets of one class (and sector) by size: crypto by market-cap rank, stocks by world market-cap rank."""
    k = (cat, sector)
    if k not in _RANKED:
        ids = [i for i in ORDERED if A[i]['cat'] == cat and (sector is None or A[i].get('sector') == sector)]
        if cat == 'stock':
            ids.sort(key=lambda i: world_rank(i) or 10 ** 6)
        _RANKED[k] = ids
    return _RANKED[k]


def similar_ids(lang, aid, n=10):
    """«Similar» table (owner 2026-11-26, crawl): 3 leaders + neighbours by size, so every page gets links from the pages
    around it instead of all 3,600 pages linking the same top 10. Only pages that are complete in this language."""
    a = A[aid]
    base = ranked(a['cat'], a.get('sector')) if a.get('sector') and len(ranked(a['cat'], a.get('sector'))) >= 8 else ranked(a['cat'])
    ok = [i for i in base if i == aid or page_ok(i, lang)]
    j = ok.index(aid) if aid in ok else 0
    out = []
    for i in ok[:3] + ok[max(0, j - 4):j] + ok[j + 1:j + 1 + n]:
        if i != aid and i not in out:
            out.append(i)
    return out[:n]


def world_rank(aid):
    u = lc_universe()
    if aid not in u:
        return None
    if '_rank' not in _LCU.get('__meta__', {}):
        order = sorted((i for i in u if i != '__meta__'), key=lambda i: -u[i]['mcap'])
        _LCU['__meta__'] = {'_rank': {i: k + 1 for k, i in enumerate(order)}}
    return _LCU['__meta__']['_rank'].get(aid)


def year_chg(aid):
    p = A[aid]['p']
    return p[-1] / p[-13] - 1 if len(p) >= 13 and p[-13] else None


def lc_slug(m):
    return MKTS[m][0].replace('stocks-', '') if m in MKTS else m


def lc_ids(tab, mkt=None):
    u = {i: v for i, v in lc_universe().items() if i != '__meta__' and (mkt is None or v['mkt'] == mkt)}
    if tab == 'pe':
        ids = sorted((i for i in u if u[i]['pe']), key=lambda i: u[i]['pe'])
    else:
        ids = sorted((i for i in u if u[i].get(tab)), key=lambda i: -u[i][tab])
    return ids


LC_MAX = 100000   # owner 2026-11-24: global rankings list EVERY company with numbers (was top 300)
LC_STATIC = 6     # world rankings: pages 1–6 are static files; the rest render on demand (api/page.py ?lc=), so the deploy does not grow


def lc_page(lang, tab='mcap', mkt=None, ver=None, pg=1):
    t = LC[lang]
    u = lc_universe()
    ids = lc_ids(tab, mkt)
    if mkt is None:
        ids = ids[:LC_MAX]
    total, np_ = len(ids), max(1, -(-len(ids) // PER_PAGE))
    off = (pg - 1) * PER_PAGE
    # rank change vs yesterday (market cap tab only): yesterday's cap = today's / (1 + day change)
    moves = {}
    if tab == 'mcap':
        y = sorted(ids, key=lambda i: -u[i]['mcap'] / (1 + (METRICS[i]['chg'] or 0)))
        ry = {i: k for k, i in enumerate(y)}
        moves = {i: ry[i] - k for k, i in enumerate(ids)}
    cname = (lambda m: CTRY[lang][3][m][0] if m in CTRY[lang][3] else m.upper())
    val = {'mcap': lambda v: usd_h(v['mcap']), 'rev': lambda v: usd_h(v['rev']), 'ni': lambda v: usd_h(v['ni']),
           'emp': lambda v: _num(v['emp'], 0), 'div': lambda v: pctu(v['div']), 'pe': lambda v: _num(v['pe'], 1)}[tab]
    rows = ''
    for k, i in enumerate(ids[off:off + PER_PAGE], start=off):
        a, m, v = A[i], METRICS[i], u[i]
        mv = moves.get(i, 0)
        arr = f'<span class="rk {"up" if mv > 0 else "dn"}">{"▲" if mv > 0 else "▼"}{abs(mv)}</span>' if mv else ''
        yc = year_chg(i)
        extra = f'<td class="num hide-sm">{usd_h(v["mcap"])}</td>' if tab != 'mcap' else ''
        rows += (f'<tr><td class="l n">{arr}{k + 1}</td><td class="l"><a class="asset" href="{aurl(lang, i)}">{icon(a)}<span><span class="nm">{esc(nm(a, lang))}</span>'
                 f'<span class="tk">{esc(a["tk"])}</span></span></a></td><td class="num"><b>{val(v)}</b></td>{extra}'
                 f'<td class="num hide-sm" data-p="{i}">{price(m["price"])}</td><td class="num {cls(m["chg"])}" data-c="{i}">{pct(m["chg"])}</td>'
                 f'<td class="num hide-sm {cls(yc)}">{pct(yc)}</td><td class="hide-sm">{spark(m["spark"])}</td>'
                 f'<td class="l hide-sm">{flag(v["mkt"])}{esc(cname(v["mkt"]))}</td></tr>')
    lab = t['t_' + tab]
    th = (f'<tr><th class="l n">{esc(t["rank"])}</th><th class="l">{esc(t["name"])}</th><th>{esc(lab)}</th>'
          + (f'<th class="hide-sm">{esc(t["t_mcap"])}</th>' if tab != 'mcap' else '')
          + f'<th class="hide-sm">{esc(t["price"])}</th><th>{esc(t["day"])}</th><th class="hide-sm">{esc(t["year"])}</th><th class="hide-sm"></th><th class="l hide-sm">{esc(t["ctry"])}</th></tr>')
    base = 'largest-companies'
    if mkt is None:
        h1 = t['h_' + tab]
        path = base + ('/' + dict(LC_TABS)[tab] if tab != 'mcap' else '')
    else:
        cn = ('the ' if lang == 'en' and mkt in ('gb', 'us', 'nl', 'cz', 'ae', 'ph') else '') + cname(mkt)
        h1 = t['h_ctry'].format(c=cn)
        path = base + '/' + lc_slug(mkt)
    tabs = ''.join(f'<a class="chip{" on" if k == tab and mkt is None else ""}" href="{url(lang, base + ("/" + s if s else ""))}">{esc(t["t_" + k])}</a>' for k, s in LC_TABS)
    mk = sorted({v['mkt'] for i, v in u.items() if i != '__meta__'}, key=lambda m: (MKT_LANG.get(m) != lang, -len(lc_ids('mcap', m))))
    ctry = ''.join(f'<a class="chip{" on" if m == mkt else ""}" href="{url(lang, base + "/" + lc_slug(m))}">{flag(m)}{esc(cname(m))}</a>' for m in mk if len(lc_ids('mcap', m)) >= 5)
    _cc = [m for m in mk if len(lc_ids('mcap', m)) >= 5]
    if len(_cc) > 12:   # owner 2026-12-22 polish: 49 country chips filled 5 rows — first 10, the rest behind «+N»
        _ch = lambda m: f'<a class="chip{" on" if m == mkt else ""}" href="{url(lang, base + "/" + lc_slug(m))}">{flag(m)}{esc(cname(m))}</a>'
        _vis = _cc[:10] + ([mkt] if mkt in _cc[10:] else [])
        ctry = ''.join(_ch(m) for m in _vis) + f'<button type="button" class="chip lcmore" onclick="this.parentNode.classList.add(\'all\');this.remove()">+{len(_cc) - len(_vis)}</button>' + ''.join(_ch(m).replace('class="chip', 'class="chip lcx2', 1) for m in _cc[10:] if m not in _vis)
    top = ids[:3]
    desc = (t['lead'] + ' ' + ', '.join(f'{nm(A[i], lang)}' for i in top)).strip()[:300]
    ttl = f'{h1} ({UPDATED[:4]})'
    if mkt is None and tab == 'mcap' and lang in LCW:   # world ranking: its own search-shaped description (owner 2026-11-23)
        desc = LCW[lang].format(y=UPDATED[:4], n=total, top=('、' if lang in ('ja', 'zh') else ', ').join(nm(A[i], lang) for i in top))[:300]
    if mkt is not None and lang in LC_CT:  # country pages: search-shaped title + country-specific description (growth 2026-11-23)
        ttl = LC_CT[lang][0].format(c=cn, y=UPDATED[:4])
        desc = LC_CT[lang][1].format(c=cn, n=total, top=('、' if lang in ('ja', 'zh') else ', ').join(nm(A[i], lang) for i in top))[:300]
    body = (f'<h1>{esc(h1)}</h1><p class="lead">{esc(t["lead"])}</p>{lc_summary(lang, ids) if pg == 1 and tab == "mcap" else ""}'
            f'<div class="cchips lcchips lctabs"><b>{esc(t["by"])}:</b>{tabs}</div><div class="cchips lcchips lcctry"><b>{esc(t["ctry_h"])}:</b>{ctry}</div>'
            f'<section class="section"><div class="tw"><table class="mt lct"><thead>{th}</thead><tbody>{rows}</tbody></table></div>{pager(lang, path, pg, np_, total)}</section>'
            f'<p class="note">{esc(t["note"])} {UPDATED[:10]}</p>')
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": h1,
          "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": nm(A[i], 'en'), "url": SITE + aurl(lang, i)} for k, i in enumerate(ids[:20])]}
    if pg > 1:   # 2026-12-02 (owner): indexable again — pages 2+ had real impressions before 28.11 (the noindex of 28.11 is reverted)
        return paged_path(path, pg), shell(lang, paged_path(path, pg), f'{ttl} — {pg} | {BRAND}', desc, body, {}, ver, [ld])
    return path, shell(lang, path, f'{ttl} | {BRAND}', desc, body, {}, ver, [ld])


def lc_summary(lang, ids):
    """Own text for each ranking (owner 2026-11-28): total value, leader and its share, top sector, best/weakest year in the top 20."""
    u, tpl = lc_universe(), LCX.get(lang) or LCX['en']
    if len(ids) < 5:
        return ''
    tot = sum(u[i]['mcap'] for i in ids)
    sec = {}
    for i in ids:
        sc = (stock_stats(A[i]) or {}).get('sec')
        if sc:
            n_, v_ = sec.get(sc, (0, 0))
            sec[sc] = (n_ + 1, v_ + u[i]['mcap'])
    out = [tpl[0].format(n=(_num(len(ids), 0).replace(',', '\u00a0') if lang in ('uk', 'ru', 'pl', 'fr', 'de', 'es') else _num(len(ids), 0)), tot=usd_h(tot)),
           tpl[1].format(a1=esc(nm(A[ids[0]], lang)), v1=usd_h(u[ids[0]]['mcap']), sh=pctu(u[ids[0]]['mcap'] / tot),
                         a2=esc(nm(A[ids[1]], lang)), v2=usd_h(u[ids[1]]['mcap']), a3=esc(nm(A[ids[2]], lang)), v3=usd_h(u[ids[2]]['mcap']))]
    if sec:
        bs = max(sec, key=lambda k: sec[k][1])
        out.append(tpl[2].format(sec=esc(SECT.get(lang, SECT['en']).get(bs, bs)), ns=_num(sec[bs][0], 0), ssh=pctu(sec[bs][1] / tot)))
    yc = [(year_chg(i), i) for i in ids[:20] if year_chg(i) is not None]
    if len(yc) >= 5:
        (dc, bd), (bc, bu) = min(yc), max(yc)
        out.append(tpl[3].format(bu=esc(nm(A[bu], lang)), bc=pct(bc), bd=esc(nm(A[bd], lang)), dc=pct(dc)))
    return f'<p class="lcx">{" ".join(out)}</p>'   # templates are plain trusted text; names escaped below


def lc_np(tab, mkt):
    n = len(lc_ids(tab, mkt))
    return max(1, -(-(min(n, LC_MAX) if mkt is None else n) // PER_PAGE))


def lc_pages(lang, ver):
    out = [lc_page(lang, k, None, ver, pg) for k, _ in LC_TABS for pg in range(1, min(lc_np(k, None), LC_STATIC) + 1)]
    u = lc_universe()
    for m in sorted({v['mkt'] for i, v in u.items() if i != '__meta__'}):
        if len(lc_ids('mcap', m)) >= 5:
            out += [lc_page(lang, 'mcap', m, ver, pg) for pg in range(1, lc_np('mcap', m) + 1)]
    return out


XCH = _jload('exchanges.json') or {}
TAXD = (_jload('taxes.json') or {}).get('countries', {})   # crypto + stock taxes by country (owner 2026-11-27)
XC_PARTNER = {'binance': 'binance', 'okx': 'okx', 'kucoin': 'kucoin', 'bybit': 'bybit', 'gate': 'gate', 'bingx': 'bingx', 'mexc': 'mexc', 'kraken': 'kraken', 'hyperliquid': 'hyperliquid'}


def xc_partner(name):
    k = (name or '').lower().split()[0].replace('.io', '') if name else ''
    return XC_PARTNER.get(k)


def xc_has(lang, xid=None):
    if not XCH.get('spot'):
        return False
    return xid is None or xid in XCH.get('detail', {})


def xc_url(lang, xid):
    return url(lang if lang in FULL else 'en', 'crypto-exchanges/' + xid)


XLOGO_DIR = os.path.join(ROOT, 'data/xlogos')
_XLOGOS = {f[:-5] for f in os.listdir(XLOGO_DIR) if f.endswith('.webp')} if os.path.isdir(XLOGO_DIR) else set()


def _xlogo(e):
    l0 = esc((e.get('name') or '?')[0])
    if e.get('id') in _XLOGOS:   # self-hosted copy (fetch_exchanges.py)
        e = dict(e, img=f'/assets/xlogo/{e["id"]}.webp')
    return (f'<span class="ic"><img src="{esc(e["img"])}" alt="" loading="lazy" width="26" height="26" referrerpolicy="no-referrer" '
            f'onerror="this.parentNode.textContent=\'{l0}\'"></span>' if e.get('img')
            else f'<span class="ic">{esc((e.get("name") or "?")[0])}</span>')


def _xvsvg(pts, w=640, h=170):
    if len(pts) < 2:
        return ''
    mx = max(v for _, v in pts) or 1
    xy = [(i / (len(pts) - 1) * w, h - 4 - v / mx * (h - 12)) for i, (_, v) in enumerate(pts)]
    line = ' '.join(f'{x:.1f},{y:.1f}' for x, y in xy)
    return (f'<svg class="spk up xchart" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true">'
            f'<polygon points="0,{h} {line} {w},{h}"/><polyline points="{line}"/></svg>')


def xc_spot_page(lang, ver, pg=1):
    t, btc = XC[lang], METRICS['btc']['price'] if 'btc' in METRICS else 0
    # ranked by 24h spot volume (as the title says; CryptoRank-style), 50 per page
    vb = lambda e: e.get('nvol_btc') or e.get('vol_btc') or 0   # normalized volume (wash trading filtered), like CryptoRank's adjusted volume
    # trusted venues (CoinGecko trust score ≥ 7) first, each group by volume: low-trust volume is often inflated
    sp = sorted([e for e in XCH['spot'] if vb(e)], key=lambda e: ((e.get('trust') or 0) < 7, -vb(e)))[:100]
    tot = sum(vb(e) for e in sp) or 1
    np_ = max(1, -(-len(sp) // PER_PAGE))
    rows = ''
    for k, e in list(enumerate(sp))[(pg - 1) * PER_PAGE:pg * PER_PAGE]:
        det = e['id'] in XCH.get('detail', {})
        nm_ = f'<a class="asset" href="{xc_url(lang, e["id"])}">' if det else '<span class="asset">'
        ch = XCH.get('detail', {}).get(e['id'], {}).get('chart') or []
        go = xc_partner(e.get('name'))
        golink = f'<a class="buy" href="/go/{go}?from=xc-list&l={lang}" target="_blank" rel="sponsored noopener" title="{esc(t["aff"])}">↗</a>' if go else ''
        rows += (f'<tr><td class="l n">{k + 1}</td><td class="l">{nm_}{_xlogo(e)}<span><span class="nm">{esc(e["name"])}</span>'
                 f'<span class="tk">{esc(e.get("country") or "")}</span></span>{"</a>" if det else "</span>"}</td>'
                 f'<td class="num"><b>{usd_h(vb(e) * btc)}</b></td>'
                 f'<td class="num">{pctu(vb(e) / tot)}</td><td class="num hide-sm">{e.get("trust") or "—"}/10</td>'
                 f'<td class="hide-sm">{spark([v for _, v in ch][-14:]) if ch else ""}</td>'
                 f'<td>{golink}</td></tr>')
    th = (f'<tr><th class="l n">#</th><th class="l">{esc(t["name"])}</th><th>{esc(t["vol"])}</th>'
          f'<th>{esc(t["share"])}</th><th class="hide-sm">{esc(t["trust"])}</th><th class="hide-sm"></th><th></th></tr>')
    return _xc_shell(lang, ver, 'spot', t['h_spot'], t['lead_spot'], th, rows, pg, np_, len(sp))


def der2spot(name):
    """Derivatives venue «Binance (Futures)» -> spot exchange id with its own page («binance»)."""
    n = _re.sub(r'\s*[\(\[]?(futures|derivatives|perpetuals?|perps?|swap|contract)[\)\]]?\s*$', '', (name or ''), flags=_re.I).strip().lower()
    if not n:
        return None
    det = XCH.get('detail', {})
    for e in XCH.get('spot', []):
        en = (e.get('name') or '').lower()
        if e['id'] in det and (en == n or en.split(' ')[0] == n.split(' ')[0] and len(n.split(' ')[0]) > 2):
            return e['id']
    return None


def xc_der_page(lang, ver):
    t, btc = XC[lang], METRICS['btc']['price'] if 'btc' in METRICS else 0
    rows = ''
    for k, e in enumerate([e for e in XCH.get('derivatives', []) if e.get('oi_btc')][:60]):
        go = xc_partner(e.get('name'))
        sx = der2spot(e.get('name'))
        o_, c_ = (f'<a class="asset" href="{xc_url(lang, sx)}">', '</a>') if sx else ('<span class="asset">', '</span>')
        rows += (f'<tr><td class="l n">{k + 1}</td><td class="l">{o_}{_xlogo(e)}<span><span class="nm">{esc(e["name"])}</span>'
                 f'<span class="tk">{esc(e.get("country") or "")}</span></span>{c_}</td><td class="num"><b>{usd_h(e["oi_btc"] * btc)}</b></td>'
                 f'<td class="num">{usd_h((e.get("vol_btc") or 0) * btc)}</td><td class="num hide-sm">{e.get("perp") or 0}</td><td class="num hide-sm">{e.get("fut") or 0}</td>'
                 f'<td>{f"<a class=buy href=/go/{go}?from=xc-der&l={lang} target=_blank rel=\"sponsored noopener\">↗</a>" if go else ""}</td></tr>')
    th = (f'<tr><th class="l n">#</th><th class="l">{esc(t["name"])}</th><th>{esc(t["oi"])}</th><th>{esc(t["vol"])}</th>'
          f'<th class="hide-sm">{esc(t["perp"])}</th><th class="hide-sm">{esc(t["fut"])}</th><th></th></tr>')
    return _xc_shell(lang, ver, 'derivatives', t['h_der'], t['lead_der'], th, rows)


def _xc_shell(lang, ver, kind, h1, lead, th, rows, pg=1, np_=1, total=0):
    t = XC[lang]
    base = 'crypto-exchanges' + ('/derivatives' if kind == 'derivatives' else '')
    path = paged_path(base, pg)
    tabs = (f'<a class="chip{" on" if kind == "spot" else ""}" href="{url(lang, "crypto-exchanges")}">{esc(t["tab_spot"])}</a>'
            f'<a class="chip{" on" if kind == "derivatives" else ""}" href="{url(lang, "crypto-exchanges/derivatives")}">{esc(t["tab_der"])}</a>'
            f'<a class="chip" href="{url(lang, "exchanges")}">{esc(EX[lang]["nav"])}</a>')
    body = (f'<h1>{esc(h1)}</h1><p class="lead">{esc(lead)}</p><div class="cchips lcchips">{tabs}</div>'
            f'<section class="section"><div class="tw"><table class="mt lct">{"<thead>" + th + "</thead>"}<tbody>{rows}</tbody></table></div>{pager(lang, base, pg, np_, total)}</section>'
            f'<p class="note">{esc(t["src"].format(d=XCH.get("updated", "")))} {esc(t["aff"])}: ↗</p>')
    return path, shell(lang, path, f'{h1}{" — " + str(pg) if pg > 1 else ""} | {BRAND}', lead, body, {}, ver).replace(
        '<link rel="canonical"', '<meta name="robots" content="noindex, follow"><link rel="canonical"', 1)   # hidden for now (owner 2026-11-20)


def stable_icon(tk):
    """Small logo for stablecoins (and wrapped ETH) that have no page of their own."""
    k = (tk or '').upper()
    lg = (SB.get(k) or {}).get('logo') or ((A.get('eth') or {}).get('logo') if k == 'WETH' else None)
    return (f'<span class="ic"><img src="{esc(lg)}" alt="" loading="lazy" width="26" height="26" referrerpolicy="no-referrer" onerror="this.parentNode.textContent=\'{esc(k[:1])}\'"></span>'
            if lg else '')


def xc_detail_page(lang, xid, ver):
    t, btc = XC[lang], METRICS['btc']['price'] if 'btc' in METRICS else 0
    sp = XCH['spot']
    e = next(x for x in sp if x['id'] == xid)
    d = XCH['detail'][xid]
    tot = sum(x.get('vol_btc') or 0 for x in sp) or 1
    name = e['name']
    cg2aid = {a.get('cgid'): i for i, a in A.items() if a.get('cgid')}
    cpart = f' ({e["country"]}{", " + str(e["year"]) if e.get("year") else ""})' if e.get('country') else ''
    lead = t['x_lead'].format(x=name, c=cpart, v=usd((e.get('vol_btc') or 0) * btc), s=pctu((e.get('vol_btc') or 0) / tot), r=e.get('rank') or '—')
    go = xc_partner(name)
    fee = ''
    if go:
        fz = {'binance': ('0.10% / 0.10%', 'Auto-Invest'), 'bybit': ('0.10% / 0.10%', 'Auto-Invest'), 'kraken': ('0.40% / 0.80%', 'Recurring Buy (1%)'),
              'gate': ('0.10–0.20%', 'Auto-Invest'), 'bingx': ('0.10% / 0.10%', 'Recurring Buy'), 'mexc': ('0% / 0.05%', 'Spot DCA')}.get(go)
        if fz:
            fee = f'<div class="ks"><span>{esc(t["fees"])}</span><b>{fz[0]}</b><small>{esc(t["dca"])}: {esc(fz[1])}</small></div>'
    yr = f'<small>{esc(t["year"])}: {e["year"]}</small>' if e.get('year') else ''
    tiles = (f'<div class="ks xlvol"><span>{esc(t["vol"])}</span><b>{usd_h((e.get("vol_btc") or 0) * btc)}</b></div>'
             f'<div class="ks"><span>{esc(t["share"])}</span><b>{pctu((e.get("vol_btc") or 0) / tot)}</b></div>'
             f'<div class="ks"><span>{esc(t["trust"])}</span><b>{e.get("trust") or "—"}/10</b><small>#{e.get("rank") or "—"}</small></div>'
             + (f'<div class="ks"><span>{esc(t["country"])}</span><b>{esc(e["country"])}</b>{yr}</div>' if e.get('country') else '')
             + (f'<div class="ks"><span>{esc(t["f_coins"])} / {esc(t["f_pairs"])}</span><b>{_num(_cp.get("coins"), 0)} / {_num(_cp.get("pairs"), 0)}</b></div>'
                if (_cp := d.get('api') or d.get('prof') or {}).get('coins') else '')
             + fee)
    pr = ''
    qs = set()
    pairs = d.get('pairs', [])
    pv = sum(p.get('usd') or 0 for p in pairs[:100]) or 1
    for k, p in enumerate(pairs[:100]):
        aid = cg2aid.get(p.get('cg'))
        lab = f'{esc(p.get("b", ""))}/{esc(p.get("q", ""))}'
        lab = (f'<a href="{aurl(lang, aid)}">{icon(A[aid])}{lab}</a>' if aid
               else f'<a href="{url(lang, p["b"].lower())}">{stable_icon(p["b"])}{lab}</a>' if p.get('b') in SB else stable_icon(p.get('b')) + lab)
        g = _qg(p.get('q'))
        qs.add(g)
        pr += (f'<tr data-q="{g}"{" class=xh" if k >= 30 else ""}><td class="l">{lab}</td><td class="num">{_num(p["last"], 6 if (p.get("last") or 0) < 1 else 2) if p.get("last") is not None else "—"}</td>'
               f'<td class="num"><b>{usd_h(p.get("usd"))}</b></td><td class="num hide-sm">{pctu((p.get("usd") or 0) / pv)}</td><td class="num hide-sm">{pctu((p.get("spread") or 0) / 100) if p.get("spread") is not None else "—"}</td></tr>')
    cta = (f'<a class="btn" href="/go/{go}?from=xc-{xid}&l={lang}" target="_blank" rel="sponsored noopener">{esc(t["go"].format(x=name))}</a> <span class="affi" title="{esc(t["aff"])}" aria-label="{esc(t["aff"])}">i</span>' if go
           else (f'<a class="btn ghost" href="{esc(e["url"])}" target="_blank" rel="nofollow noopener">{esc(t["site"])} ↗</a>' if e.get('url') else ''))
    h1 = t['x_h1'].format(x=name)
    body = (f'<nav class="crumbs"><a href="{url(lang, "crypto-exchanges")}">{esc(t["nav"])}</a> / {esc(name)}</nav>'
            + xc_v3(lang, xid, e, d, name, h1, lead, cta, go, fee, tot, btc, pr)
            + xc_reserves_block(lang, xid, name)
            + f'<p class="note">{esc(t["src"].format(d=XCH.get("updated", "")))}{f" · {esc(t["pairs_h"].replace("{x}", name).replace("{name}", name))}: {esc(name)} API, {esc(d["tp"])} UTC" if d.get("src") == "api" and d.get("tp") else ""}</p>')
    path = 'crypto-exchanges/' + xid
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": name, "url": e.get('url') or '', "foundingDate": str(e.get('year') or '')}
    return path, shell(lang, path, f'{h1} | {BRAND}', lead, body, {}, ver, [ld])



XC_NATIVE = {'binance': 'bnb', 'okex': 'okb', 'kucoin': 'kcs', 'gate': 'gt', 'mxc': 'mx', 'bitget': 'bgb', 'huobi': 'htx', 'crypto_com': 'cro', 'bingx': None, 'bybit_spot': 'mnt', 'lbank': None}
XC3 = dict(uk=('Резерви на гаманцях', 'оновлюється щодня', 'Обсяг торгів', 'Обсяг у BTC', 'Нативний токен', 'Про біржу', 'Читати повністю', 'Ринки {x}', 'Пошук монети', 'Ціна', '24 год', 'Макс / мін 24 год', 'Обсяг 24 год', 'Частка', 'Ще 20', 'Бонус для нових користувачів', 'Реєстрація за нашим посиланням', 'Рік заснування', '7 днів', '30 днів', 'наживо з API {x}, щохвилини', 'Ростуть', 'Падають', 'За обсягом'),
           ru=('Резервы на кошельках', 'обновляется ежедневно', 'Объём торгов', 'Объём в BTC', 'Нативный токен', 'О бирже', 'Читать полностью', 'Рынки {x}', 'Поиск монеты', 'Цена', '24 ч', 'Макс / мин 24 ч', 'Объём 24 ч', 'Доля', 'Ещё 20', 'Бонус для новых пользователей', 'Регистрация по нашей ссылке', 'Год основания', '7 дней', '30 дней', 'вживую из API {x}, каждую минуту', 'Растут', 'Падают', 'По объёму'),
           en=('Reserves in wallets', 'updated daily', 'Trading volume', 'Volume in BTC', 'Native token', 'About the exchange', 'Read more', '{x} markets', 'Search a coin', 'Price', '24h', '24h high / low', '24h volume', 'Share', '20 more', 'Bonus for new users', 'Sign up with our link', 'Founded', '7 days', '30 days', 'live from the {x} API, every minute', 'Gainers', 'Losers', 'By volume'))


XC4 = dict(uk=('Обсяг за 24 год', 'Торгових пар', 'монет', 'Частка ринку', 'серед спотових бірж', 'Резерви', 'Довіра', 'місце {r} у рейтингу', 'Обсяг торгів по днях', 'Лідери за 24 год', 'Ростуть', 'Падають', 'пари з обсягом від 250 тис. $', 'наживо з API біржі', 'дані CoinGecko, раз на добу'),
           ru=('Объём за 24 ч', 'Торговых пар', 'монет', 'Доля рынка', 'среди спотовых бирж', 'Резервы', 'Доверие', 'место {r} в рейтинге', 'Объём торгов по дням', 'Лидеры за 24 ч', 'Растут', 'Падают', 'пары с объёмом от 250 тыс. $', 'вживую из API биржи', 'данные CoinGecko, раз в сутки'),
           en=('24h volume', 'Trading pairs', 'coins', 'Market share', 'among spot exchanges', 'Reserves', 'Trust', 'rank {r}', 'Daily trading volume', '24h leaders', 'Gainers', 'Losers', 'pairs with $250k+ volume', 'live from the exchange API', 'CoinGecko data, daily'))


def _xpr(v):
    """Pair price like the live table: 45 155 · 57,87 · 0,9332 · 0,0001234 (5 significant digits under 1)."""
    v = float(v)
    if v >= 1000:
        return _num(v, 0)
    if v >= 1:
        return _num(v, 2 if v >= 100 else 4).rstrip('0').rstrip(NUMFMT[CUR_FMT[0]][1]) if '.' in f'{v}' else _num(v, 0)
    d_ = max(2, 4 - int(__import__('math').floor(__import__('math').log10(v))) if v > 0 else 2)
    return _num(v, min(d_, 10)).rstrip('0').rstrip(NUMFMT[CUR_FMT[0]][1])


def xc_v3(lang, xid, e, d, name, h1, lead, cta, go, fee, tot, btc, static_rows):
    """Exchange page v3 (owner 2026-12-22: «сторінки бірж жахливі — вивчи CryptoRank»): hero = identity + reserves | volume with bars;
    about (folded) + socials | partner bonus; facts grid; one markets table (live from the exchange API every 60 s, CoinGecko pairs otherwise)."""
    T, t = XC3.get(lang, XC3['en']), XC[lang]
    r = (XCH.get('reserves') or {}).get(xid) or {}
    vol_usd, vol_btc = (e.get('vol_btc') or 0) * btc, e.get('vol_btc') or 0
    T4 = XC4.get(lang, XC4['en'])
    live = xid in XC_LIVE
    pf0 = d.get('prof') or {}
    chips = (f'<span class="xchip">{esc(t["f_cex"] if pf0.get("cen", True) else t["f_dex"])}</span>'
             + ('<span class="hllive"><i></i>LIVE</span>' if live else ''))
    ap0 = d.get('api') or pf0
    st = lambda k, v, sub='', cl='', href='': (f'<a class="xst" href="{href}">' if href else '<div class="xst">') + f'<small>{esc(k)}</small><b{cl}>{v}</b><em>{sub}</em>' + ('</a>' if href else '</div>')
    stats = (st(T4[0], usd_h(vol_usd), f'<span class="xvb">₿ {_thn(_num(vol_btc, 0), lang)}</span>', ' class="xvu"')
             + (st(T4[1], _thn(_num(ap0.get("pairs"), 0), lang), f'<span class="xvc">{_thn(_num(ap0.get("coins"), 0), lang)}</span> {esc(T4[2])}', ' class="xvn"') if ap0.get('pairs') else '')
             + st(T4[3], pctu(vol_btc / tot), esc(T4[4]))
             + (st(T4[5], usd_h(r['tvl']), 'DefiLlama ›', ' class="blue"', '#reserves') if r.get('tvl') else '')
             + st(T4[6], f'{e.get("trust") or "—"}<small>/10</small>', esc(T4[7].format(r=e.get('rank') or '—')), ' class="good"'))
    idc = (f'<div class="card xtop"><div class="xtid">{_xlogo(e)}<div class="xidt"><h1>{esc(h1)}</h1><div class="xchips">{chips}</div></div>'
           + (f'<div class="xcta">{cta}</div>' if cta else '') + f'</div><div class="xstats">{stats}</div></div>')
    ch = d.get('chart') or []
    mx = max([v for _, v in ch] or [1]) or 1
    dd = lambda ts: __import__('datetime').datetime.utcfromtimestamp(ts).strftime('%d.%m')
    plain = lambda v: _re.sub(r'<[^>]+>', '', usd_h(v)).replace('&nbsp;', ' ')
    bars = ''.join(f'<i style="height:{max(3, v / mx * 100):.1f}%" data-v="{v:.4g}" data-t="{dd(ts)} · {esc(plain(v * btc))}"></i>' for ts, v in ch)
    volc = (f'<div class="card xvol"><div class="xvh"><h2>{esc(T4[8])}</h2>'
            + (f'<div class="seg xbt"><button type="button" data-n="7">{esc(T[18])}</button><button type="button" data-n="30" class="on">{esc(T[19])}</button></div>' if bars else '') + '</div>'
            + (f'<div class="xch"><span class="xmx">{esc(plain(mx * btc))}</span><div class="xbars" data-n="30">{bars}</div>'
               f'<div class="xax"><span class="xa0">{dd(ch[0][0])}</span><span>{dd(ch[-1][0])}</span></div></div>' if bars else '')
            + '</div>')
    movc = (f'<div class="card xmov" hidden><div class="xvh"><h2>{esc(T4[9])}</h2><div class="seg xms"><button type="button" class="on" data-k="up">{esc(T4[10])}</button>'
            f'<button type="button" data-k="dn">{esc(T4[11])}</button></div></div><div class="xml"></div><small class="muted">{esc(T4[12])}</small></div>') if live else ''
    movc = ''   # owner 2026-12-22: no 24h leaders card
    pf = (d.get('prof') or {})
    soc = pf.get('soc') or {}
    SI = {'site': '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/></svg>',
          'X': '<svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor"><path d="M17.5 3h3.3l-7.2 8.2L22 21h-6.6l-5.2-6.8L4.3 21H1l7.7-8.8L1 3h6.8l4.7 6.2zm-1.1 16h1.8L7.7 4.9H5.8z"/></svg>',
          'Telegram': '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M21.9 4.3 18.7 19.4c-.2 1-.9 1.3-1.8.8l-4.9-3.6-2.4 2.3c-.3.3-.5.5-1 .5l.3-5 9.1-8.2c.4-.4-.1-.6-.6-.2L6.2 13l-4.8-1.5c-1-.3-1-1 .2-1.5L20.5 2.8c.9-.3 1.6.2 1.4 1.5z"/></svg>',
          'Facebook': '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M14 8V6c0-.8.2-1.3 1.4-1.3H17V1.2C16.7 1.1 15.7 1 14.5 1 12 1 10.3 2.5 10.3 5.3V8H7.5v3.9h2.8V23H14V11.9h2.8l.4-3.9z"/></svg>',
          'Reddit': '<svg viewBox="0 0 24 24" width="17" height="17" fill="currentColor"><path d="M22 12.1a2.2 2.2 0 0 0-3.7-1.6 10.8 10.8 0 0 0-5.8-1.8l1-4.6 3.2.7a1.6 1.6 0 1 0 .2-.9l-3.6-.8a.5.5 0 0 0-.6.4l-1.1 5.2a10.8 10.8 0 0 0-5.9 1.8 2.2 2.2 0 1 0-2.4 3.6 4.3 4.3 0 0 0 0 .6c0 3.3 3.8 6 8.6 6s8.6-2.7 8.6-6a4.3 4.3 0 0 0 0-.6 2.2 2.2 0 0 0 1.5-2zM7.7 13.6a1.5 1.5 0 1 1 1.5 1.5 1.5 1.5 0 0 1-1.5-1.5zm8.5 4c-1 .8-2.5 1.2-4.2 1.2s-3.2-.4-4.2-1.2a.4.4 0 0 1 .6-.6 6 6 0 0 0 3.6.9 6 6 0 0 0 3.6-.9.4.4 0 0 1 .6.6zm-.3-2.5a1.5 1.5 0 1 1 1.5-1.5 1.5 1.5 0 0 1-1.5 1.5z"/></svg>'}
    links = ([('site', e['url'])] if e.get('url') else []) + ([('X', 'https://x.com/' + soc['tw'].lstrip('@'))] if soc.get('tw') else []) \
        + [(n_, soc[k]) for k, n_ in (('tg', 'Telegram'), ('fb', 'Facebook'), ('rd', 'Reddit')) if soc.get(k)]
    socs = ''.join(f'<a class="xsoc" href="{esc(u_)}" target="_blank" rel="nofollow noopener" title="{esc(t["site"] if n_ == "site" else n_)}">{SI[n_]}</a>' for n_, u_ in links)
    facts = xc_facts_block(lang, xid, e)
    para = _re.search(r'<p>(.*?)</p>', facts, _re.S)
    note = _re.search(r'(<details class="xnotice">.*?</details>|<p class="xnotice">.*?</p>)', facts, _re.S)
    about = (f'<div class="card xabout"><h2>{esc(T[5])}</h2><p class="lead">{esc(lead)}</p>'
             + (f'<details class="xmore"><summary>{esc(T[6])}</summary><p>{para.group(1)}</p></details>' if para else '')
             + (f'<div class="xsocs">{socs}</div>' if socs else '') + '</div>')
    promo = (f'<div class="card xpromo"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="8" width="18" height="13" rx="2"/><path d="M3 12h18M12 8v13M7.5 8a2.5 2.5 0 1 1 4.5-1.5V8M16.5 8A2.5 2.5 0 1 0 12 6.5V8"/></svg>'
             f'<b>{esc(T[15])}</b><small class="muted">{esc(T[16])}</small><a class="btn" href="/go/{go}?from=xc-{xid}&l={lang}" target="_blank" rel="sponsored noopener">{esc(t["go"].format(x=name))}</a></div>') if go else ''
    nat = XC_NATIVE.get(xid)
    ap = d.get('api') or pf
    ftile = lambda k, v, sub='': f'<div class="card xft"><small>{esc(k)}</small><b>{v}</b>' + (f'<em>{sub}</em>' if sub else '') + '</div>'
    ftiles = ((ftile(T[4], f'<a href="{aurl(lang, nat)}">{icon(A[nat])}{esc(A[nat]["tk"])}</a>') if nat in A else '')
              + (ftile(t['country'], esc(e['country'])) if e.get('country') else '')
              + (ftile(T[17], str(e['year'])) if e.get('year') else '')
              + (_re.sub(r'<div class="ks"><span>(.*?)</span><b>(.*?)</b><small>(.*?)</small></div>', lambda m: ftile(__import__('html').unescape(m.group(1)), m.group(2), m.group(3)), fee) if fee else ''))
    if True:   # CoinGecko pairs (daily): the table for exchanges without a live parser, and the fallback until/if the live API answers
        cg2aid = {a_.get('cgid'): i for i, a_ in A.items() if a_.get('cgid')}
        prs = d.get('pairs') or []
        pv = sum(p_.get('usd') or 0 for p_ in prs[:100]) or 1
        static_rows = ''
        for k, p_ in enumerate(prs[:100], 1):
            aid = cg2aid.get(p_.get('cg'))
            nm_ = nm(A[aid], lang) if aid else ''
            lab = (f'{icon(A[aid]) if aid else stable_icon(p_.get("b"))}<span class="xpn"><b>{esc(p_.get("b", ""))}<small>/{esc(p_.get("q", ""))}</small></b>'
                   + (f'<em>{esc(nm_)}</em>' if nm_ and nm_.upper() != (p_.get('b') or '').upper() else '') + '</span>')
            lab = f'<a href="{aurl(lang, aid)}">{lab}</a>' if aid else f'<span>{lab}</span>'
            static_rows += (f'<tr data-q="{esc(p_.get("q", ""))}"{" hidden" if k > 20 else ""}><td class="l n">{k}</td><td class="l xlp">{lab}</td>'
                            f'<td class="num"><b>{_xpr(p_["last"]) if p_.get("last") is not None else "—"}</b></td><td class="num">—</td><td class="num hide-sm">—</td>'
                            f'<td class="num hide-sm">{pctu((p_.get("spread") or 0) / 100) if p_.get("spread") is not None else "—"}</td><td class="num"><b>{usd_h(p_.get("usd"))}</b></td><td class="num hide-sm">{pctu((p_.get("usd") or 0) / pv)}</td></tr>')
    mk = (f'<section class="section xmk" id="markets"' + (f' data-xc="{xid}" data-l="{esc(json.dumps([T[9], T[10], T[11], T[12], T[13], T[14], t["q_all"], T[20].format(x=name), T[21], T[22], T[23]], ensure_ascii=False))}"' if live else '') + '>'
          f'<div class="xmkh"><h2>{esc(T[7].format(x=name))}</h2><small class="muted xlt"></small></div>'
          f'<div class="xmkbar"><div class="chips xq"></div><input class="xs" type="search" placeholder="{esc(T[8])}" aria-label="{esc(T[8])}"></div>'
          f'<div class="tw card"><table class="rt xmt{"" if live else " xstat"}"><thead><tr><th class="l n">#</th><th class="l">{esc(t["pair"])}</th><th>{esc(T[9])}</th><th>{esc(T[10])}</th><th class="hide-sm">{esc(T[11])}</th><th class="hide-sm">{esc(t["spread"])}</th><th>{esc(T[12])}</th><th class="hide-sm">{esc(T[13])}</th></tr></thead>'
          f'<tbody>{static_rows}</tbody></table><button type="button" class="xmore2" hidden>{esc(T[14])}</button></div></section>')
    return (idc + f'<div class="xhero{" one" if not movc else ""}">{volc}{movc}</div>' + (note.group(1) if note else '')
            + f'<div class="xrow2 xrf">{about}<div class="xfgrid">{ftiles}</div></div>' + ('' if cta else f'<div class="xrow2 one">{promo}</div>') + mk)


def xc_reserves_block(lang, xid, name):
    r = (XCH.get('reserves') or {}).get(xid)
    if not r or not r.get('tvl'):
        return ''
    t = XC[lang]
    ch = lambda v: f'<b class="{cls(v)}">{pct(v / 100)}</b>' if v is not None else '<b>—</b>'
    m1 = None
    if r.get('hist') and len(r['hist']) > 5 and r['hist'][-5][1]:
        m1 = (r['tvl'] / r['hist'][-5][1] - 1) * 100
    tiles = (f'<div class="ks"><span>{esc(t["rs_tot"])}</span><b>{usd_h(r["tvl"])}</b></div>'
             f'<div class="ks"><span>{esc(t["rs_7d"])}</span>{ch(r.get("d7"))}</div>'
             f'<div class="ks"><span>{esc(t["rs_30d"])}</span>{ch(r.get("m1") if r.get("m1") is not None else m1)}</div>')
    tot = r['tvl'] or 1
    chains = ''.join(f'<div class="rsrow"><span>{esc(c)}</span><i style="width:{max(2, v / tot * 100):.1f}%"></i><b>{usd_h(v)}</b><small>{pctu(v / tot)}</small></div>' for c, v in (r.get('chains') or []))
    sym2aid = {}
    for i in ORDERED:
        sym2aid.setdefault(A[i]['tk'].upper(), i)
    toks = ''
    for k, (tk, v, sh) in enumerate(r.get('tokens') or []):
        aid = sym2aid.get(tk.upper()) if A.get(sym2aid.get(tk.upper()) or '', {}).get('cat') == 'crypto' else None
        lab = f'<a href="{aurl(lang, aid)}">{icon(A[aid])}{esc(tk)}</a>' if aid else stable_icon(tk) + esc(tk)
        toks += f'<tr><td class="l n">{k + 1}</td><td class="l">{lab}</td><td class="num"><b>{usd_h(v)}</b></td><td class="num">{pctu(sh)}</td></tr>'
    hist = f'<div class="card"><h3>{esc(t["rs_hist"])}</h3>{_xvsvg([(ts, v) for ts, v in r["hist"]])}</div>' if len(r.get('hist') or []) > 4 else ''
    return (f'<section class="section rsv" id="reserves"><h2>{esc(t["rs_h"].format(x=name))}</h2><div class="ktiles">{tiles}</div>'
            f'<div class="rsgrid">' + (f'<div class="card"><h3>{esc(t["rs_ch"])}</h3>{chains}</div>' if chains else '')
            + (f'<div class="card"><h3>{esc(t["rs_tk"])}</h3><table class="mt"><tbody>{toks}</tbody></table></div>' if toks else '') + '</div>' + hist
            + f'<p class="note">{esc(t["rs_src"])} <a href="https://defillama.com/protocol/{esc(r.get("slug") or "")}" target="_blank" rel="nofollow noopener">DefiLlama ↗</a></p></section>')


def xc_facts_block(lang, xid, e):
    pf = (XCH.get('detail', {}).get(xid) or {}).get('prof') or {}
    t = XC[lang]
    rows = []
    if e.get('year'):
        rows.append((t['year'], str(e['year'])))
    if e.get('country'):
        rows.append((t['country'], esc(e['country'])))
    if pf.get('cen') is not None:
        rows.append((t['f_type'], esc(t['f_cex'] if pf['cen'] else t['f_dex'])))
    ap = (XCH.get('detail', {}).get(xid) or {}).get('api') or {}   # counted from the exchange's own API (fresher than CoinGecko)
    if ap.get('coins') or pf.get('coins'):
        rows.append((t['f_coins'], _num(ap.get('coins') or pf['coins'], 0)))
    if ap.get('pairs') or pf.get('pairs'):
        rows.append((t['f_pairs'], _num(ap.get('pairs') or pf['pairs'], 0)))
    soc = pf.get('soc') or {}
    links = []
    if e.get('url'):
        links.append((t['site'], e['url']))
    if soc.get('tw'):
        links.append(('X', 'https://x.com/' + soc['tw'].lstrip('@')))
    for k, n in (('tg', 'Telegram'), ('fb', 'Facebook'), ('rd', 'Reddit')):
        if soc.get(k):
            links.append((n, soc[k]))
    if links:
        rows.append((t['f_soc'], ' · '.join(f'<a href="{esc(u_)}" target="_blank" rel="nofollow noopener">{esc(n)}</a>' for n, u_ in links)))
    # the data rows repeat the tiles above: keep only type + links, and say the rest in one plain paragraph
    rows = [r for r in rows if r[0] in (t['f_type'], t['f_soc'])]
    T2, d = XC2[lang], XCH.get('detail', {}).get(xid) or {}
    btc = (METRICS.get('btc') or {}).get('price') or 0
    sp = XCH.get('spot', [])
    tot = sum(x.get('vol_btc') or 0 for x in sp) or 1
    typ = T2['cen'] if pf.get('cen', True) else T2['dex']
    para = T2['a'].format(x=esc(e['name']), t=typ) + (T2['yr'].format(y=e['year']) if e.get('year') else '') + (T2['cty'].format(c=esc(e['country'])) if e.get('country') else '')
    if e.get('vol_btc') and btc:
        para += T2['b'].format(v=f'<b>{usd(e["vol_btc"] * btc)}</b>', s=pctu(e['vol_btc'] / tot), r=e.get('rank') or '—')
    prs = d.get('pairs') or []
    coins, pairs_n = ap.get('coins') or pf.get('coins'), ap.get('pairs') or pf.get('pairs')
    if coins and pairs_n and prs:
        p0 = prs[0]
        para += T2['c'].format(coins=_num(coins, 0), pairs=_num(pairs_n, 0), p=f'{esc(p0.get("b", ""))}/{esc(p0.get("q", ""))}', pv=usd_h(p0.get('usd')))
    para += '' if lang in ('ja', 'zh') else '.'
    nt = _re.sub(r'<[^>]+>', '', pf.get('notice') or '').strip()
    if nt and not nt.endswith('.'):   # CoinGecko notices are cut at 300 chars: end at the last full sentence
        nt = nt[:nt.rfind('. ') + 1] if '. ' in nt else nt
    # owner 2026-12-22: no English boxes on other-language pages — a short local line, the original text folded under it
    note = ((f'<p class="xnotice">{esc(nt)}</p>' if lang == 'en' else
             f'<details class="xnotice"><summary>{esc(XNOT.get(lang, XNOT["en"]))}</summary><p lang="en">{esc(nt)}</p></details>') if nt else '')
    return (f'<section class="section card xfacts"><h2>{esc(t["f_h"])}</h2>{note}<p>{para}</p>'
            + (('<table class="mt"><tbody>' + ''.join(f'<tr><td class="l muted">{esc(k)}</td><td class="l"><b>{v}</b></td></tr>' for k, v in rows) + '</tbody></table>') if rows else '')
            + '</section>')   # owner 2026-11-20: no coin / pair lists on exchange pages for now (data + description only)


XNOT = dict(uk='CoinGecko показує попередження щодо цієї біржі (оригінал англійською)', ru='CoinGecko показывает предупреждение об этой бирже (оригинал на английском)',
            en='CoinGecko shows a notice for this exchange')


XC_LIVE = ('binance', 'okex', 'gate', 'kucoin', 'mxc', 'bitget', 'huobi', 'kraken', 'gdax')   # api/_xc.js parsers (Bybit blocks US datacenters)
XLV = dict(uk=('Наживо з біржі', 'Дані щохвилини беремо напряму з API {x}.', 'Обсяг за 24 год', 'Торгових пар', 'Оновлено', 'Найбільші пари зараз', 'Пара', 'Ціна', '24 год', 'Обсяг', 'Ростуть на {x}', 'Падають на {x}', 'щойно', 'с тому', 'Не вдалося отримати дані з біржі, спробуємо ще раз за хвилину.'),
           ru=('Вживую с биржи', 'Данные каждую минуту берём напрямую из API {x}.', 'Объём за 24 ч', 'Торговых пар', 'Обновлено', 'Крупнейшие пары сейчас', 'Пара', 'Цена', '24 ч', 'Объём', 'Растут на {x}', 'Падают на {x}', 'только что', 'с назад', 'Не удалось получить данные с биржи, попробуем снова через минуту.'),
           en=('Live from the exchange', 'Every minute, straight from the {x} API.', '24h volume', 'Trading pairs', 'Updated', 'Biggest pairs right now', 'Pair', 'Price', '24h', 'Volume', 'Rising on {x}', 'Falling on {x}', 'just now', 's ago', 'Could not reach the exchange, retrying in a minute.'))


def xc_live_block(lang, xid, name):
    """Owner 2026-12-22 «апі бірж — як годинник»: a live layer from the exchange's own API (api/_xc.js via /api/quote?xc=),
    refreshed every 60 s in the browser; CoinGecko facts and ranking below stay as they are. Filled by app.js «exchange live»."""
    if xid not in XC_LIVE:
        return ''
    t = XLV.get(lang, XLV['en'])
    return (f'<section class="section xlive" data-xc="{xid}" data-l="{esc(json.dumps(t[6:], ensure_ascii=False))}">'
            f'<div class="xlh"><h2>{esc(t[0])}</h2><span class="hllive"><i></i>LIVE</span><small class="muted xlt"></small></div>'
            f'<p class="muted">{esc(t[1].format(x=name))}</p>'

            f'<div class="xlg"><div class="card xltop"><h3>{esc(t[5])}</h3><div class="tw"><table class="rt"><thead><tr><th class="l">{esc(t[6])}</th><th>{esc(t[7])}</th><th>{esc(t[8])}</th><th class="hide-sm">{esc(t[9])}</th></tr></thead><tbody></tbody></table></div></div>'
            f'<div class="xlmv"><div class="card"><h3>{esc(t[10].format(x=name))}</h3><ol class="xlup"></ol></div><div class="card"><h3>{esc(t[11].format(x=name))}</h3><ol class="xldn"></ol></div></div></div></section>')


def xc_topcoins_block(lang, xid, e):
    """CryptoRank-style «top coins on the exchange»: volume per coin summed over its pairs (stablecoins as quotes)."""
    T2, prs = XC2[lang], (XCH.get('detail', {}).get(xid) or {}).get('pairs') or []
    agg, cgs = {}, {}
    stk = {(a.get('tk') or '').upper() for a in A.values() if a['cat'] in ('stock', 'etf')}
    for p in prs:
        b = p.get('b')
        if b and len(b) > 2 and b[-1] == 'B' and b[:-1] in stk:   # Binance tokenized stocks (NVDAB, SOXLB) are not coins
            continue
        if b and p.get('usd'):
            agg[b] = agg.get(b, 0) + p['usd']
            cgs.setdefault(b, p.get('cg'))
    if len(agg) < 3:
        return ''
    tot = sum(agg.values()) or 1
    cg2aid = {a.get('cgid'): i for i, a in A.items() if a.get('cgid')}
    rows = ''
    for n, (b, v) in enumerate(sorted(agg.items(), key=lambda kv: -kv[1])[:15], 1):
        aid = cg2aid.get(cgs.get(b))
        lab = (f'<a href="{aurl(lang, aid)}">{icon(A[aid])}{esc(nm(A[aid], lang))} <small class="muted">{esc(b)}</small></a>' if aid
               else f'<a href="{url(lang, b.lower())}">{stable_icon(b)}{esc(SB[b]["name"])} <small class="muted">{esc(b)}</small></a>' if b in SB
               else stable_icon(b) + esc(b))
        rows += (f'<tr><td class="l n hide-sm">{n}</td><td class="l">{lab}</td><td class="num"><b>{usd_h(v)}</b></td>'
                 f'<td class="num"><span class="xbar"><i style="width:{max(2, round(v / tot * 100))}%"></i></span> {pctu(v / tot)}</td></tr>')
    return (f'<section class="section mkt"><h2>{esc(T2["top"].format(x=e["name"]))}</h2><div class="tw"><table class="mt"><thead><tr><th class="l n hide-sm">#</th>'
            f'<th class="l">{esc(T2["coin"])}</th><th>{esc(XC[lang]["vol"])}</th><th>{esc(T2["shr"])}</th></tr></thead><tbody>{rows}</tbody></table></div></section>')


CMK = _jload('coin_markets.json') or {}
_QG = ('USDT', 'USDC', 'USD', 'EUR', 'BTC')


def _qg(q):
    q = (q or '').upper()
    return q if q in _QG else 'o'


def _qtabs(t, rows_q):
    present = [g for g in _QG if g in rows_q] + (['o'] if 'o' in rows_q else [])
    if len(present) < 2:
        return ''
    return ('<div class="qtabs" role="tablist"><button type="button" role="tab" aria-selected="true" class="on" data-q="">' + esc(t['q_all']) + '</button>'
            + ''.join(f'<button type="button" role="tab" aria-selected="false" data-q="{g}">{esc(t["q_oth"]) if g == "o" else g}</button>' for g in present) + '</div>')


def _pnum(v):
    return _num(v, 6 if v < 1 else 2) if v is not None else '—'


XSP = {e['id']: e for e in XCH.get('derivatives', []) + XCH.get('spot', [])}


def coin_markets_block(lang, aid):
    a = A[aid]
    cg = a.get('cgid')
    if a.get('cat') != 'crypto' or not cg:
        return ''
    t = XC[lang]
    rows = (CMK.get('c', {}).get(cg) or {}).get('m') or []
    src_d = CMK.get('updated', '')
    if not rows:   # fallback: this coin's pairs in the exchange snapshots
        nm_ = {e['id']: e['name'] for e in XCH.get('spot', [])}
        for xid, d in XCH.get('detail', {}).items():
            for pr in d.get('pairs', []):
                if pr.get('cg') == cg and pr.get('usd'):
                    px = pr['last'] if pr.get('q') in ('USD', 'USDT', 'USDC') else a.get('price')
                    rows.append([xid, nm_.get(xid, xid), pr.get('b'), pr.get('q'), px, pr['usd'], pr.get('spread'), pr.get('trust'), ''])
        rows.sort(key=lambda r: -r[5])
        src_d = XCH.get('updated', '')
    # fresher numbers for the exchanges we read directly (Binance, OKX, Gate, KuCoin, MEXC, Bitget): today's API data wins
    rows = [list(r) for r in rows]
    have = {(r[0], r[3]): r for r in rows}
    nm_ = {e['id']: e['name'] for e in XCH.get('spot', [])}
    for xid, d in XCH.get('detail', {}).items():
        if d.get('src') != 'api':
            continue
        for pr in d.get('pairs', []):
            if pr.get('cg') == cg and pr.get('usd'):
                px = pr['last'] if pr.get('q') in ('USD', 'USDT', 'USDC') else None
                r = have.get((xid, pr.get('q')))
                if r:
                    r[4], r[5], r[6] = px or r[4], pr['usd'], pr.get('spread', r[6])
                    if px:
                        r.append('api')
                else:
                    rows.append([xid, nm_.get(xid, xid), pr.get('b'), pr.get('q'), px, pr['usd'], pr.get('spread'), None, '', 'api'])
    # owner 2026-11-20: for now only USDT and USDC pairs (other quote currencies are still being collected)
    rows = [r for r in rows if (r[3] or '').upper() in ('USDT', 'USDC')]
    if len(rows) < 2:
        return ''
    # CoinMarketCap-style order: exchanges with a high trust score first (CoinGecko trust 1–10), then by volume
    sc = {e['id']: e.get('trust') or 0 for e in XCH.get('spot', [])}
    rows.sort(key=lambda r: (sc.get(r[0], 0) < 7, -(r[5] or 0)))
    for r in rows:
        v = sc.get(r[0])
        r[7] = r[7] or ('green' if v and v >= 8 else 'yellow' if v and v >= 5 else 'red' if v else None)
    tot = sum(r[5] for r in rows) or 1
    # owner 2026-12-17 (BTC: Binance 46 761 $ next to Poloniex 59 537 $): prices come from snapshots of different days, so each row keeps only
    # its ratio to the median of its own snapshot and the browser shows ratio × the live price (app.js «markets: live prices»)
    _grp = {}
    for r in rows:
        if r[4]:
            _grp.setdefault(len(r) > 9, []).append(r[4])
    _med = {g: sorted(v)[len(v) // 2] for g, v in _grp.items()}
    tr = ''
    qs = set()
    for k, (xid, xn, b, q, px, vol, spr, trust, _u, *_x) in enumerate(rows[:25]):
        _rt = px / _med[bool(_x)] if px and _med.get(bool(_x)) else None
        if _rt and not 0.9 < _rt < 1.1:   # a dead or mismatched pair: no price rather than a wrong one
            px = _rt = None   # 25 rows: lighter pages (all 20 languages)
        g = _qg(q)
        qs.add(g)
        lg = _xlogo(XSP.get(xid) or {'id': xid, 'name': xn, 'img': ''})
        xl = f'<a class="xn" href="{url(lang, "crypto-exchanges/" + xid)}">{lg}{esc(xn)}</a>' if xc_has(lang, xid) else f'<span class="xn">{lg}{esc(xn)}</span>'
        go = xc_partner(xn)
        if go:
            xl += f' <a class="xgo" href="/go/{go}?from=mk-{aid}&l={lang}" target="_blank" rel="sponsored noopener" title="{esc(t["go"].format(x=xn))}">↗</a>'
        dot = {'green': 'up', 'yellow': 'mid', 'red': 'dn'}.get(trust or '', '')
        tr += (f'<tr data-q="{g}"{" class=xh" if k >= 5 else ""}><td class="l n">{k + 1}</td><td class="l">{xl}</td><td class="l"><b>{esc(b or "")}/{esc(q or "")}</b></td>'
               f'<td class="num"{f' data-r="{_rt:.5f}"' if _rt else ""}>{usd(a["price"] * _rt) if _rt else "—"}</td><td class="num"><b>{usd_h(vol)}</b></td><td class="num hide-sm">{pctu(vol / tot)}</td>'
               f'<td class="num hide-sm">{pctu(spr / 100) if spr is not None else "—"}</td><td class="hide-sm">{f"<i class=tdot title={dot}></i>" if dot else ""}</td></tr>')
    more = f'<button type="button" class="btn ghost mkmore">{esc(t["more"])}</button>' if len(rows) > 5 else ''
    return (f'<section class="section mkt" id="markets" data-aid="{aid}"><h2>{esc(t["mk_h"].format(x=nm(a, lang)))}</h2>{_qtabs(t, qs)}<div class="tw"><table class="mt mkt-t"><thead><tr>'
            f'<th class="l n">#</th><th class="l">{esc(t["name"])}</th><th class="l">{esc(t["pair"])}</th><th>{esc(t["price"])}</th><th>{esc(t["vol"])}</th>'
            f'<th class="hide-sm">{esc(t["share"])}</th><th class="hide-sm">{esc(t["spread"])}</th><th class="hide-sm">{esc(t["trust"])}</th></tr></thead><tbody>{tr}</tbody></table></div>'
            f'{more}<p class="note">{esc(t["mk_src"].format(x=a["tk"], d=src_d))}</p></section>')





# ---------------- famous investors (SEC 13F) ----------------
INVD = {k: v for k, v in ((_jload('investors.json') or {}).get('inv', {})).items()
        if v.get('period') and v['period'] >= (datetime.strptime(UPDATED[:10], '%Y-%m-%d') - timedelta(days=300)).strftime('%Y-%m-%d') and v.get('top')}   # only funds that still file
_TK2AID = {}
# owner 2026-11-23: big crypto holders (companies + people) next to the 13F funds; logos = the company's own stock logo or the fund's site icon
HOLDERS = {k: v for k, v in ((_jload('crypto_holders.json') or {}).get('h', {})).items() if v.get('coin') in A}
INV_DOM = {'buffett': 'brk-b', 'ackman': 'pershingsquareholdings.com', 'dalio': 'bridgewater.com', 'wood': 'arkk', 'klarman': 'baupost.com',
           'li-lu': 'himcap.com', 'gates': 'gatesfoundation.org', 'smith': 'fundsmith.co.uk', 'loeb': 'thirdpoint.com', 'icahn': 'ielp.com',
           'coleman': 'tigerglobal.com', 'einhorn': 'greenlightcapital.com', 'marks': 'oaktreecapital.com'}
INV_MD = {}   # content/investors/<lang>/<id>.md — «who is it and how they invest» analyses (same tone as the asset analyses)
for _l in os.listdir(os.path.join(ROOT, 'content', 'investors')) if os.path.isdir(os.path.join(ROOT, 'content', 'investors')) else []:
    for _f in os.listdir(os.path.join(ROOT, 'content', 'investors', _l)):
        if _f.endswith('.md'):
            INV_MD[(_l, _f[:-3])] = open(os.path.join(ROOT, 'content', 'investors', _l, _f), encoding='utf-8').read().split('---', 2)[-1].strip()


def inv_icon(fid, name, big=False):
    """Fund / company logo: our stock logo when the company is listed, else the fund website's icon (Google favicon service), else initials."""
    key = (HOLDERS.get(fid) or {}).get('aid') or INV_DOM.get(fid) or (HOLDERS.get(fid) or {}).get('dom') or ''
    ini = ''.join(w[0] for w in name.split()[:2]).upper()
    if key in A:
        return icon(A[key], big)
    if os.path.exists(os.path.join(ROOT, 'src', 'invlogos', fid + '.png')):
        return icon({'tk': ini, 'logo': f'/assets/invlogos/{fid}.png'}, big)
    if fid == 'satoshi':
        return icon(A['btc'], big)
    if '.' in key:
        return icon({'tk': ini, 'logo': f'https://www.google.com/s2/favicons?domain={key}&sz=64'}, big)
    h_ = hue(fid)   # no logo anywhere: a styled monogram (gradient + ring) instead of a flat letter circle
    return f'<span class="ic inmono{" lg" if big else ""}" style="background:linear-gradient(135deg,hsl({h_} 55% 48%),hsl({(h_ + 40) % 360} 60% 30%))">{esc(ini)}</span>'


def inv_analysis(lang, fid):
    body = INV_MD.get((lang, fid))
    return f'<section class="section card anl"><h2>👤 {esc(INV2[lang]["about"])}</h2><div class="artbody">{md(body, lang)}</div></section>' if body else ''


def tk2aid(tk):
    if not _TK2AID:
        for i in ORDERED:
            a = A[i]
            if a['cat'] in ('stock', 'etf') and a.get('mkt') in (None, '', 'us'):
                _TK2AID.setdefault((a.get('yahoo') or a['tk']).upper().replace('-', '.'), i)
                _TK2AID.setdefault(a['tk'].upper(), i)
    t = (tk or '').upper()
    return _TK2AID.get(t) or _TK2AID.get(t.replace('/', '.')) or _TK2AID.get(t.replace('.', '-'))


def _qlabel(period, lang):
    return f'Q{(int(period[5:7]) - 1) // 3 + 1} {period[:4]}' if period else ''


def inv_order():
    return sorted(INVD, key=lambda k: -(INVD[k].get('value') or 0))


def _inv_name(row, lang):
    tk, issuer = row[0], row[1]
    aid = tk2aid(tk)
    if aid:
        return f'<a class="asset" href="{aurl(lang, aid)}">{icon(A[aid])}<span><span class="nm">{esc(nm(A[aid], lang))}</span><span class="tk">{esc(tk)}</span></span></a>'
    if tk and os.path.exists(os.path.join(ROOT, 'src', 'invlogos', f'tk-{tk}.png')):   # owner 2026-12-21: real logos instead of initials
        return f'<span class="asset">{icon({"tk": tk, "logo": f"/assets/invlogos/tk-{tk}.png"})}<span><span class="nm">{esc(issuer.title())}</span><span class="tk">{esc(tk)}</span></span></span>'
    return f'<span class="asset"><span class="ic" style="background:hsl({hue(tk or issuer)} 45% 45%)">{esc((tk or issuer)[:2])}</span><span><span class="nm">{esc(issuer.title())}</span><span class="tk">{esc(tk)}</span></span></span>'


def inv_y1(d):
    """Weighted 12-month price change of the fund's current holdings that we have prices for (not the fund's own return)."""
    num = den = 0.0
    for r in d.get('top') or []:
        a = tk2aid(r[0])
        if not a or len(A[a]['p']) < 13 or not A[a]['p'][-13]:
            continue
        num += r[3] * (A[a]['p'][-1] / A[a]['p'][-13] - 1)
        den += r[3]
    return num / den if den >= 0.3 else None


def investors_page(lang, ver):
    t = INV[lang]
    rows = ''
    for k, fid in enumerate(inv_order()):
        d = INVD[fid]
        top = d['top'][0] if d.get('top') else None
        logos = ''.join(icon(A[a]) for a in [x for x in (tk2aid(r[0]) for r in d['top'][:6]) if x][:3])
        y1 = inv_y1(d)
        rows += (f'<tr><td class="l n">{k + 1}</td><td class="l"><a class="asset" href="{url(lang, "investors/" + fid)}">{inv_icon(fid, d["fund"])}'
                 f'<span><span class="nm">{esc(d["name"])}</span><span class="tk">{esc(d["fund"])}</span></span></a><span class="invlogos hide-sm">{logos}</span></td><td class="num"><b>{usd_h(d["value"])}</b></td>'
                 f'<td class="num hide-sm {cls(y1 or 0)}">{pct(y1) if y1 is not None else "—"}</td>'
                 f'<td class="num hide-sm">{d["n"]}</td><td class="l hide-sm">{esc(top[0] or top[1].title()) if top else "—"} <span class="muted">{pctu(top[3]) if top else ""}</span></td>'
                 f'<td class="hide-sm">{esc(_qlabel(d.get("period"), lang))}</td></tr>')
    body = (f'<h1>{esc(t["h1"])}</h1><p class="lead">{esc(t["lead"])}</p><section class="section"><div class="tw"><table class="mt"><thead><tr><th class="l n">#</th>'
            f'<th class="l">{esc(t["c_inv"])}</th><th>{esc(t["c_val"])}</th><th class="hide-sm" title="{esc(INV2[lang]["y1n"])}">{esc(INV2[lang]["y1"])}</th><th class="hide-sm">{esc(t["c_n"])}</th><th class="l hide-sm">{esc(t["c_top"])}</th><th class="hide-sm">{esc(t["c_per"])}</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div><p class="note">{esc(t["note"])}</p></section>' + holders_block(lang))
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": t['h1'],
          "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": INVD[f]['name'], "url": SITE + url(lang, 'investors/' + f)} for k, f in enumerate(inv_order())]}
    body = _tidy_body(lang, body) + track_cta(lang)
    return shell(lang, 'investors', t['h1'] + ' | ' + BRAND, t['lead'], body, {}, ver, [ld])


def investor_page(lang, fid, ver):
    t, d = INV[lang], INVD[fid]
    q = _qlabel(d.get('period'), lang)
    topn = ', '.join((r[0] or r[1].title()) + f' {pctu(r[3])}' for r in d['top'][:3])
    f = dict(name=d['name'], fund=d['fund'], n=d['n'], v=usd(d['value']), q=q, top=topn)
    rows = ''
    for k, r in enumerate(d['top']):
        chg = r[5]
        ch = (f'<span class="pill up">{esc(t["new"])}</span>' if chg == 'new' else f'<span class="{cls(chg)}">{pct(chg)}</span>' if isinstance(chg, (int, float)) and abs(chg) > 0.0005 else '—')
        rows += (f'<tr{" class=\"inv-more\" hidden" if k >= 10 else ""}><td class="l n">{k + 1}</td><td class="l">{_inv_name(r, lang)}</td><td class="num"><b>{pctu(r[3])}</b><div class="wbar"><i style="width:{min(100, r[3] * 100 / max(d["top"][0][3], 0.0001)):.1f}%"></i></div></td>'
                 f'<td class="num">{usd_h(r[2])}</td><td class="num hide-sm">{_num(r[4], 0)}</td><td class="num">{ch}</td></tr>')
    sold = ''.join(f'<tr><td class="l">{_inv_name(r, lang)}</td><td class="num muted">{usd_h(r[2])}</td></tr>' for r in d.get('sold') or [])
    w10 = sum(r[3] for r in d['top'][:10])
    y1 = inv_y1(d)
    bio = (INV_BIO.get(fid) or (None, None, None))[{'en': 0, 'uk': 1, 'ru': 2}[lang]] if lang in ('en', 'uk', 'ru') else None
    fids = [a for a in dict.fromkeys(tk2aid(r[0]) for r in d['top'][:20]) if a]
    others = ''.join(f'<a class="chip" href="{url(lang, "investors/" + o)}">{esc(INVD[o]["name"])}</a>' for o in inv_order() if o != fid)
    follow = (f'<button type="button" class="btn" id="invfollow" data-n="{esc(d["name"])}" data-ids="{esc(",".join(fids))}" data-cfg="{esc(json.dumps(dict(done=INV2[lang]["done"], open=INV2[lang]["open"], u=url(lang, "watchlist")), ensure_ascii=False))}">{esc(INV2[lang]["follow"])}</button>')
    tiles = (f'<div class="ktiles obtiles smtiles"><div class="ks"><span>{esc(t["c_val"])}</span><b>{usd_h(d["value"])}</b></div><div class="ks"><span>{esc(t["c_n"])}</span><b>{d["n"]}</b></div>'
             f'<div class="ks"><span>{esc(t["c_per"])}</span><b>{esc(q)}</b></div><div class="ks"><span>Top 10</span><b>{pctu(w10)}</b></div>'
             + (f'<div class="ks" title="{esc(INV2[lang]["y1n"])}"><span>{esc(INV2[lang]["y1"])}</span><b class="{cls(y1)}">{pct(y1)}</b></div>' if y1 is not None else '') + '</div>')
    top_logos = ''.join(icon(A[a]) for a in fids[:5] if a in A)
    # owner 2026-12-21 («тухло і не в стилі»): one hero card (logo, name, lead, follow, tiles, top holdings logos), then the holdings, then «who is it»
    body = (f'<nav class="crumbs"><a href="{url(lang, "investors")}">{esc(t["nav"])}</a> / {esc(d["name"])}</nav>'
            f'<section class="invhero"><div class="invh1"><div class="ahead">{inv_icon(fid, d["fund"], True)}<div><h1>{esc(t["p_h1"].format(**f))}</h1>'
            f'<span class="invfund">{esc(d["fund"])}<span class="invtop">{top_logos}</span></span></div></div>{follow}</div>'
            f'<p class="lead">{esc(t["p_lead"].format(**f))}</p>{tiles}</section>'
            f'<section class="section"><h2>{esc(t["top10"].format(w=pctu(w10)))}</h2><div class="tw"><table class="mt"><thead><tr><th class="l n">#</th><th class="l">{esc(t["c_stock"])}</th>'
            f'<th>{esc(t["c_w"])}</th><th>{esc(t["c_val"])}</th><th class="hide-sm">{esc(t["c_sh"])}</th><th>{esc(t["c_chg"])}</th></tr></thead><tbody>{rows}</tbody></table></div>'
            + (f'<button type="button" class="seasmore" onclick="this.previousElementSibling.querySelectorAll(\'.inv-more\').forEach(r=>r.hidden=false);this.remove()">▾ {len(d["top"])}</button>' if len(d['top']) > 10 else '') + '</section>'
            + (inv_analysis(lang, fid) or (f'<section class="card invbio"><h2>{esc(INV2[lang]["about"])}</h2><p>{esc(bio)}</p></section>' if bio else ''))
            + (f'<section class="section"><h2>{esc(t["sold"])}</h2><div class="tw"><table class="mt"><tbody>{sold}</tbody></table></div></section>' if sold else '')
            + f'<p class="note">{esc(t["note"])} {esc(t["src"].format(d=d.get("filed", "")))} <a href="https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={d["cik"]}&type=13F-HR" target="_blank" rel="nofollow noopener">SEC ↗</a></p>'
            f'{track_cta(lang)}<section class="section"><h2>{esc(t["nav"])}</h2><div class="chips">{others}</div></section>')
    ld = {"@context": "https://schema.org", "@type": "Person", "name": d['name'], "worksFor": {"@type": "Organization", "name": d['fund']}}
    body = _re.sub(r'(<h2[^>]*>)\s*(?:[\U0001F000-\U0001FAFF\u2600-\u27BF][\uFE0F\u200D]?)+\s*', r'\1', body)
    return shell(lang, 'investors/' + fid, t['p_title'].format(**f) + ' | ' + BRAND, t['p_lead'].format(**f), body, {}, ver, [ld])


def _hdate(h, lang):
    if h['d'] == 'est':
        return HOLD[lang]['est']
    d_ = h['d']
    if _re.fullmatch(r'\d{4}-\d{2}-\d{2}', d_):   # owner 2026-12-21: «29.11.2026», not «2026-11-29»
        d_ = '.'.join(reversed(d_.split('-')))
    return f'{HOLD[lang]["asof"]} {d_}'


def _hsup(h):
    a = A[h['coin']]
    tot = a.get('supply') or a.get('circ')
    return pctu(h['amt'] / tot) if tot else '—'


def _hpnl(h, lang, cls_=''):
    """Unrealized P&L cell of a big holder: amt × (price − avg); live in app.js via data-pnl."""
    t2 = HOLD2[lang]
    if h.get('mined'):
        return f'<span class="muted">{esc(t2["mined"])}</span>'
    if not h.get('avg'):
        return f'<span class="muted">{esc(t2["nd"])}</span>'
    pr = METRICS[h['coin']]['price'] or 0
    g = h['amt'] * (pr - h['avg'])
    r = pr / h['avg'] - 1
    sg = '+' if g >= 0 else '−'
    return (f'<span class="pnl {cls(r)}" data-pnl="{h["amt"]}" data-hc="{h["coin"]}" data-avg="{h["avg"]}"><b>{sg}{_re.sub(r"<[^>]+>", "", usd_h(abs(g)))}</b> '
            f'<em>{pct(r)}</em></span>')


def holders_block(lang):
    """/investors/: who holds the most bitcoin / ether — live value (amount × live price in app.js via data-hq)."""
    if not HOLDERS:
        return ''
    t = HOLD[lang]
    order = sorted(HOLDERS, key=lambda k: -HOLDERS[k]['amt'] * (METRICS[HOLDERS[k]['coin']]['price'] or 0))
    rows = ''
    for k, fid in enumerate(order):
        h = HOLDERS[fid]
        c = A[h['coin']]
        v = h['amt'] * (METRICS[h['coin']]['price'] or 0)
        rows += (f'<tr><td class="l n">{k + 1}</td><td class="l"><a class="asset" href="{url(lang, "investors/" + fid)}">{inv_icon(fid, h["name"])}'
                 f'<span><span class="nm">{esc(h["name"])}</span><span class="tk">{esc(h["who"] or t[h["k"]])}</span></span></a></td>'
                 f'<td class="num"><b>{_num(h["amt"], 0)}</b> {icon(c)}<span class="muted"> {esc(c["tk"])}</span></td>'
                 f'<td class="num"><b data-hq="{h["amt"]}" data-hc="{h["coin"]}">{usd_h(v)}</b></td>'
                 f'<td class="num hide-sm">{price(h["avg"]) + (" <small class=muted>(" + esc(HOLD2[lang]["est"]) + ")</small>" if h.get("avg_est") else "") if h.get("avg") else "—"}</td>'
                 f'<td class="num">{_hpnl(h, lang)}</td><td class="num hide-sm">{_hsup(h)}</td>'
                 f'<td class="hide-sm muted">{esc(_hdate(h, lang))}</td></tr>')
    return (f'<section class="section"><h2>{esc(t["h"])}</h2><p class="muted">{esc(t["lead"])}</p><div class="tw"><table class="mt holdt"><thead><tr><th class="l n">#</th>'
            f'<th class="l">{esc(INV[lang]["c_inv"])}</th><th>{esc(t["c_amt"])}</th><th>{esc(t["c_val"])}</th><th class="hide-sm">{esc(HOLD2[lang]["avg"])}</th><th>{esc(HOLD2[lang]["pnl"])}</th><th class="hide-sm">{esc(t["c_sup"])}</th><th class="hide-sm"></th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div></section>')


def re_strip(x):
    return _re.sub(r'<[^>]+>', '', x)


def holder_pnl(lang, h):
    """Holder page: balance now, invested, unrealized P&L (owner 2026-12-04, Arkham-style card); live via data-pnl / data-hq."""
    t2 = HOLD2[lang]
    if not h.get('avg'):
        return ''
    c = A[h['coin']]
    pr = METRICS[h['coin']]['price'] or 0
    inv, v = h['amt'] * h['avg'], h['amt'] * pr
    r = pr / h['avg'] - 1
    w = max(min(v / inv, 2), 0) / 2 * 100 if inv else 0
    d = (h.get('avg_d') or '') + (f', {t2["est"]}' if h.get('avg_est') else '')
    src = h.get('avg_src') or ''
    return (f'<section class="section card hpnl"><h2>{esc(t2["h"])}</h2><div class="hpnlg">'
            f'<div><span>{esc(HOLD[lang]["c_val"])}</span><b data-hq="{h["amt"]}" data-hc="{h["coin"]}">{usd_h(v)}</b></div>'
            f'<div><span>{esc(t2["inv"])}</span><b>{big_usd(inv)}</b></div>'
            f'<div><span>{esc(t2["pnl"])}</span>{_hpnl(h, lang)}</div>'
            f'<div><span>{esc(t2["avg"])}</span><b>{price(h["avg"])}</b><small class="muted">{esc(c["tk"])} <i data-p="{h["coin"]}">{price(pr)}</i></small></div></div>'
            f'<div class="hpbar"><i class="{cls(r)}" data-pnlw="{h["amt"]}" data-avg="{h["avg"]}" data-hc="{h["coin"]}" style="width:{w:.1f}%"></i><b style="left:50%"></b></div>'
            f'<p class="muted small">{esc(t2["be"].format(tk=c["tk"], p=re_strip(price(h["avg"]))))}. {esc(t2["note"].format(d=d))}'
            + (f' <a href="{esc(src)}" target="_blank" rel="nofollow noopener">{esc(_up.urlparse(src).netloc)} ↗</a>' if src else '') + '</p></section>')


def holder_page(lang, fid, ver):
    t, h = HOLD[lang], HOLDERS[fid]
    c = A[h['coin']]
    v = h['amt'] * (METRICS[h['coin']]['price'] or 0)
    f = dict(name=h['name'], coin=nm(c, lang), amt=_num(h['amt'], 0), v=_re.sub(r'<[^>]+>', '', usd_h(v)), sup=_hsup(h), d=_hdate(h, lang))
    st = h.get('aid') if h.get('aid') in A else None
    others = ''.join(f'<a class="chip" href="{url(lang, "investors/" + o)}">{inv_icon(o, HOLDERS[o]["name"])} {esc(HOLDERS[o]["name"])}</a>' for o in HOLDERS if o != fid)
    body = (f'<nav class="crumbs"><a href="{url(lang, "investors")}">{esc(INV[lang]["nav"])}</a> / {esc(h["name"])}</nav>'
            f'<div class="ahead">{inv_icon(fid, h["name"], True)}<div><h1>{esc(t["h1"].format(**f))}</h1>' + (f'<div class="muted">{esc(h["who"])}</div>' if h['who'] else '') + '</div></div>'
            f'<p class="lead">{esc(t["p_lead"].format(**f))}</p>'
            f'<div class="ktiles obtiles smtiles"><div class="ks"><span>{esc(t["c_amt"])}</span><b>{_num(h["amt"], 0)} {esc(c["tk"])}</b></div>'
            f'<div class="ks"><span>{esc(t["c_val"])}</span><b data-hq="{h["amt"]}" data-hc="{h["coin"]}">{usd_h(v)}</b></div>'
            f'<div class="ks"><span>{esc(t["c_sup"])}</span><b>{_hsup(h)}</b></div><div class="ks"><span>{esc(c["tk"])}</span><b data-p="{h["coin"]}">{price(METRICS[h["coin"]]["price"])}</b></div></div>'
            f'<p class="chips"><a class="chip" href="{aurl(lang, h["coin"])}">{icon(c)} {esc(t["coin"].format(**f))} →</a>'
            + (f'<a class="chip" href="{aurl(lang, st)}">{icon(A[st])} {esc(t["stock"].format(name=h["name"]))} →</a>' if st else '') + '</p>'
            + holder_pnl(lang, h)
            + inv_analysis(lang, fid)
            + f'<p class="note">{esc(t["src"])}: <a href="{esc(h["src"])}" target="_blank" rel="nofollow noopener">{esc(_up.urlparse(h["src"]).netloc)} ↗</a>. {esc(INV[lang]["note"].split(". ")[-1])}</p>'
            f'<section class="section"><h2>🏦 {esc(t["h"])}</h2><div class="chips">{others}</div></section>')
    ld = {"@context": "https://schema.org", "@type": "Person" if h['k'] == 'pe' else "Organization", "name": h['name']}
    return shell(lang, 'investors/' + fid, t['title'].format(**f) + ' | ' + BRAND, t['p_lead'].format(**f), body, {}, ver, [ld])


# ---------------- Telegram price alerts ----------------
GOOGLE_CLIENT_ID = '930815987991-42dlv5pn1onokham9bcq0dqbo4pstpc3.apps.googleusercontent.com'   # public OAuth client id from Google Cloud (also Vercel env GOOGLE_CLIENT_ID): shows «Sign in with Google» on /me/
AUTH_EMAIL = True    # True once Vercel env BREVO_KEY (+ AUTH_FROM) is set: shows «sign in by e-mail» on /me/ (api/_auth.js)
ALERTS_ON = False   # owner 2026-12-08: Telegram price alerts switched off (GitHub ran the checker only ~3×/day) — hides the 🔔 buttons
TG_BOT = 'WhatIfStack_bot'   # bot username without @ (set when the owner creates it in @BotFather); empty = no alert button


def alert_src(aid):
    a = A.get(aid) or {}
    if not _re.fullmatch(r'[a-z0-9][a-z0-9_-]{0,29}', aid):
        return None
    if a.get('cat') == 'crypto' and a.get('cgid'):
        return ['c', a['cgid'], a['tk']]
    y = a.get('yahoo') or ''
    if a.get('cat') in ('stock', 'etf') and not a.get('mkt') and y and '.' not in y:
        return ['y', y, a['tk']]
    if aid in ('gold', 'silver'):
        return ['y', 'GC=F' if aid == 'gold' else 'SI=F', nm(a, 'en')]
    return None


def alert_btn(lang, aid):
    if not ALERTS_ON or not TG_BOT or not alert_src(aid):
        return ''
    t = AL[lang]
    cfg = dict(bot=TG_BOT, aid=aid, lang=lang, t=dict(t, h=t['h'].format(tk=A[aid]['tk']), note=t['note'].format(bot=TG_BOT)))
    return f'<button class="alb" type="button" data-alert="{esc(json.dumps(cfg, ensure_ascii=False))}">{esc(t["btn"])}</button>'


# ---------------- per-stock metric pages: /<id>/market-cap|revenue|earnings/ ----------------
SM_TOP = 1500


def sm_hist(aid):
    st = stock_stats(A[aid])
    ys = st.get('hy') or []
    if len(ys) < 2:
        return None
    fc = st.get('fcy') or st.get('ccy')
    rv = [to_usd(v, fc) if v is not None else None for v in st.get('hr') or []]
    ni = [to_usd(v, fc) if v is not None else None for v in st.get('hn') or []]
    return dict(y=ys, rev=rv, ni=ni, fc=fc)


def sm_ok(aid, kind):
    if aid not in A or A[aid]['cat'] != 'stock':
        return False
    wr = world_rank(aid)
    if not wr or wr > SM_TOP:
        return False
    if kind == 'market-cap':
        return True
    h = sm_hist(aid)
    key = 'rev' if kind == 'revenue' else 'ni'
    return bool(h) and sum(1 for v in h[key] if v is not None) >= 2


def _sm_bars(labels, vals, w=640, h=190):
    vv = [v or 0 for v in vals]
    mx = max([abs(v) for v in vv] + [1])
    n = len(vv)
    bw = w / max(n, 1)
    base = h - 22 if min(vv) >= 0 else (h - 22) / 2
    sc = (h - 34) / mx if min(vv) >= 0 else (h - 40) / 2 / mx
    out = ''
    for k, (lb, v) in enumerate(zip(labels, vv)):
        x = k * bw + bw * 0.18
        bh = abs(v) * sc
        y = base - bh if v >= 0 else base
        out += (f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw * 0.64:.1f}" height="{max(bh, 1):.1f}" rx="4" class="{"up" if v >= 0 else "dn"}"/>'
                f'<text x="{x + bw * 0.32:.1f}" y="{h - 6}" text-anchor="middle">{lb}</text>')
    return f'<svg class="smbars" viewBox="0 0 {w} {h}" role="img" aria-hidden="true">{out}</svg>'


def _sm_links(lang, aid, cur=None):
    t = SM[lang]
    return '<div class="smnav">' + ''.join(
        f'<a class="chip{" on" if k == cur else ""}" href="{url(lang, aid + "/" + k)}">{esc(t["nav"][k])}</a>' for k in SM_KINDS if sm_ok(aid, k)) + '</div>'


def sm_page(lang, aid, kind, ver):
    t, a = SM[lang], A[aid]
    name, tk = nm(a, lang), a['tk']
    P = a
    u = lc_universe()[aid]
    wr = world_rank(aid)
    st = stock_stats(a)
    mon = mlabel(UPDATED[:7], lang, True)
    rows, chart, extra, note = '', '', '', t['fx'] if (st.get('fcy') or st.get('ccy') or 'USD') != 'USD' else ''
    if kind == 'market-cap':
        mc = u['mcap']
        p = P['p']
        s0 = ym2i(P['start'])
        last = len(p) - 1
        est = [(i, mc * p[i] / p[last]) for i in range(max(0, last - 120), last + 1) if p[i]]
        yc = year_chg(aid)
        f = dict(name=name, tk=tk, v=usd(mc), m=mon, r=wr, g=pct(yc) if yc is not None else '—')
        ans = t['mc_a'].format(**f) + (' ' + t['mc_a1'].format(**f) if yc is not None else '')
        ye = {}
        for i in range(len(p)):
            y, m = divmod(s0 + i, 12)
            if p[i]:
                ye[y] = mc * p[i] / p[last]
        yrs = sorted(ye)[-12:]
        for k, y in enumerate(reversed(yrs)):
            prev = ye.get(y - 1)
            ch = ye[y] / prev - 1 if prev else None
            rows += f'<tr><td class="l">{y}</td><td class="num"><b>{usd_h(ye[y])}</b></td><td class="num {cls(ch or 0)}">{pct(ch) if ch is not None else "—"}</td></tr>'
        chart = f'<section class="section card"><h2>{esc(t["chart_mc"])}</h2>{_xvsvg([(i, v) for i, v in est])}</section>'
        note = t['est']
        tiles = [(t['nav']['market-cap'], usd_h(mc)), (t['rank'], f'#{wr}'), (t['y1'], f'<span class="{cls(yc or 0)}">{f["g"]}</span>'), (t['price'], price(METRICS[aid]['price']) if aid in METRICS else '—')]
        title, h1, desc = t['mc_t'].format(**f), t['mc_h1'].format(**f), t['mc_d'].format(**f)
    else:
        h = sm_hist(aid)
        key = 'rev' if kind == 'revenue' else 'ni'
        pairs = [(y, v) for y, v in zip(h['y'], h[key]) if v is not None]
        y, v = pairs[-1]
        pv = pairs[-2][1] if len(pairs) > 1 else None
        g = (v / pv - 1) if pv and pv > 0 and v is not None else None
        f = dict(name=name, tk=tk, v=usd(v) if v >= 0 else '−' + usd(-v), y=y, g=pct(g) if g is not None else '—', m=mon, r=wr)
        pre = 'rv' if kind == 'revenue' else 'ea'
        ans = t[pre + '_a'].format(**f)
        if kind == 'revenue' and u.get('rev'):
            ans += ' ' + t['rv_ttm'].format(v=usd(u['rev']))
        if kind == 'earnings':
            rv = dict(zip(h['y'], h['rev'])).get(y)
            if rv:
                ans += ' ' + t['ea_m'].format(v=pctu(v / rv))
        for k, (yy, vv) in enumerate(reversed(pairs)):
            pr_ = dict(pairs).get(yy - 1)
            ch = vv / pr_ - 1 if pr_ and pr_ > 0 else None
            mg = ''
            if kind == 'earnings':
                rv = dict(zip(h['y'], h['rev'])).get(yy)
                mg = f'<td class="num hide-sm">{pctu(vv / rv) if rv else "—"}</td>'
            rows += (f'<tr><td class="l">{yy}</td><td class="num"><b class="{"" if vv >= 0 else "dn"}">{usd_h(vv)}</b></td>'
                     f'<td class="num {cls(ch or 0)}">{pct(ch) if ch is not None else "—"}</td>{mg}</tr>')
        chart = f'<section class="section card"><h2>{esc(t["chart_rv" if kind == "revenue" else "chart_ea"])}</h2>{_sm_bars([str(x) for x, _ in pairs], [x for _, x in pairs])}</section>'
        tiles = [(f'{t["nav"][kind]} {y}', usd_h(v)), (t['chg'], f'<span class="{cls(g or 0)}">{f["g"]}</span>'), (t['rank'], f'#{wr}'),
                 (t['nav']['market-cap'], usd_h(u['mcap']))]
        title, h1, desc = t[pre + '_t'].format(**f), t[pre + '_h1'].format(**f), t[pre + '_d'].format(**f)
    th = f'<th class="l">{esc(t["year"])}</th><th>{esc(t["val"])}</th><th>{esc(t["chg"])}</th>' + (f'<th class="hide-sm">{esc(t["margin"])}</th>' if kind == 'earnings' else '')
    tl = '<div class="ktiles obtiles smtiles">' + ''.join(f'<div class="ks"><span>{esc(k)}</span><b>{v}</b></div>' for k, v in tiles) + '</div>'
    body = (f'<nav class="crumbs"><a href="{url(lang, "largest-companies")}">{esc(LC[lang]["nav"])}</a> / <a href="{url(lang, aid)}">{esc(name)}</a> / {esc(t["nav"][kind])}</nav>'
            f'<div class="ahead">{icon(a, True)}<div><h1>{esc(h1)}</h1></div></div>{_sm_links(lang, aid, kind)}<p class="lead">{esc(ans)}</p>{tl}{chart}'
            f'<section class="section"><h2>{esc(t["table"])}</h2><div class="tw"><table class="mt"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="note">{esc(note)} {esc(t["src"].format(d=st.get("d") or UPDATED[:10]))}</p></section>'
            f'<section class="section"><div class="hgrid"><a class="card hcard" href="{url(lang, aid)}"><span>📈</span><b>{esc(t["more"].format(name=name))}</b></a>'
            f'<a class="card hcard" href="{url(lang, "largest-companies")}"><span>🌍</span><b>{esc(t["peers"])}</b></a></div></section>')
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": h1 + '?', "acceptedAnswer": {"@type": "Answer", "text": ans}}]}
    return shell(lang, f'{aid}/{kind}', title + ' | ' + BRAND, desc, body, dict(asset=aid), ver, [ld])


# ---------------- stablecoins + gold tokens: /stablecoins/ hub and one page per token (/<tk>/) ----------------
def st_ids():
    """Stablecoin page ids (lower-case ticker), biggest first; skip anything that clashes with a normal asset page."""
    return [k.lower() for k, v in sorted(SB.items(), key=lambda kv: -(kv[1].get('mcap') or 0)) if v.get('price') and k.lower() not in A]


def st_logo(v, tk):
    return (f'<span class="ic xl"><img src="{esc(v["logo"])}" alt="{esc(tk)}" width="48" height="48" referrerpolicy="no-referrer" '
            f'onerror="this.parentNode.textContent=\'{esc(tk[:1])}\'"></span>' if v.get('logo') else f'<span class="ic xl">{esc(tk[:1])}</span>')


def st_pairs(tk):
    """Pairs with this token as the base, from the exchanges we read directly (today's data), biggest first."""
    nm_ = {e['id']: e['name'] for e in XCH.get('spot', [])}
    rows = []
    for xid, d in XCH.get('detail', {}).items():
        for pr in d.get('pairs', []):
            if pr.get('b') == tk and pr.get('usd'):
                rows.append((xid, nm_.get(xid, xid), pr['q'], pr.get('last'), pr['usd'], pr.get('spread')))
    return sorted(rows, key=lambda r: -r[4])[:30]


def st_page(lang, sid, ver):
    T, K, L = STX[lang], MKT[lang], MLEAD[lang]
    tk = sid.upper()
    v = SB[tk]
    gold = bool(v.get('gold'))
    name, pr, ch, mc, vol, c7 = v['name'], v['price'], v.get('chg'), v.get('mcap'), v.get('vol'), v.get('c7')
    ml = L['p'].format(name=esc(name), price=f'<b>{price(pr)}</b>', chg=f'<span class="{cls(ch)}">{pct(ch)}</span>')
    if c7 is not None:
        ml += L['w'].format(c7=f'<span class="{cls(c7)}">{pct(c7)}</span>')
    if mc and v.get('rank'):
        ml += L['m'].format(mcap=f'<b>{fbig(mc)}</b>', rank=v['rank']) + (L['v'].format(vol=f'<b>{fbig(vol)}</b>') if vol else '')
    ml += '' if lang in ('ja', 'zh') else '.'
    ref = (METRICS.get('gold') or {}).get('price') if gold else 1.0
    dev = (pr / ref - 1) if ref else None
    tiles = (f'<div class="ks"><span>{esc(TR[lang]["ui"]["price"])}</span><b>{price(pr)}</b><small class="{cls(ch)}">{pct(ch)}</small></div>'
             + (f'<div class="ks"><span>{esc(T["peg"])}{" (" + esc(TR[lang]["gold"]) + ")" if gold else " ($1)"}</span><b class="{cls(dev) if abs(dev or 0) > 0.003 else ""}">{pct(dev)}</b></div>' if dev is not None else '')
             + (f'<div class="ks"><span>{esc(K["mcap"])}</span><b>{fbig(mc)}</b><small>#{v["rank"]}</small></div>' if mc else '')
             + (f'<div class="ks"><span>{esc(K["vol"])}</span><b>{fbig(vol)}</b></div>' if vol else '')
             + (f'<div class="ks"><span>{esc(T["circ"])}</span><b>{_num(v["circ"], 0)} {esc(tk)}</b></div>' if v.get('circ') else ''))
    chart = (f'<section class="section card"><h2>{esc(K["k7"])}</h2><div class="stspark">{spark(v["s7"], 640, 120, 0 if gold else 0.005, smooth=True)}</div></section>' if v.get('s7') else '')
    rows = st_pairs(tk)
    mk = ''.join(f'<tr><td class="l"><a href="{url(lang, "crypto-exchanges/" + x)}">{esc(n)}</a></td><td class="l">{esc(tk)}/{esc(q)}</td>'
                 f'<td class="num">{_num(l, 4) if l else "—"}</td><td class="num"><b>{usd_h(u)}</b></td><td class="num hide-sm">{pctu((sp or 0) / 100) if sp is not None else "—"}</td></tr>'
                 for x, n, q, l, u, sp in rows)
    t = XC[lang]
    mkt = (f'<section class="section mkt" id="markets"><h2>{esc(T["where"])}</h2><div class="tw"><table class="mt"><thead><tr><th class="l">{esc(t["name"])}</th>'
           f'<th class="l">{esc(t["pair"])}</th><th>{esc(t["price"])}</th><th>{esc(t["vol"])}</th><th class="hide-sm">{esc(t["spread"])}</th></tr></thead><tbody>{mk}</tbody></table></div></section>' if mk else '')
    own = DESC.get(lang, {}).get(sid)   # written for this coin by the descriptions task (20 languages)
    about = (f'<section class="section card"><h2>{esc(T["what"])}</h2>{f"<p>{esc(own)}</p>" if own else ""}'
             f'<p>{esc((T["about_gold"] if gold else T["about_usd"]).format(name=name, tk=tk))}</p><p class="muted">{esc(T["risk"])}</p></section>')
    cv = f'<p><a class="btn ghost" href="{url(lang, "converter")}">{esc(TR[lang]["x"].get("cv_nav") or "Converter")} →</a></p>' if sid in SBA else ''
    others = ''.join(f'<a class="chip" href="{url(lang, o)}">{esc(SB[o.upper()]["name"])} <small>{esc(o.upper())}</small></a>' for o in st_ids() if o != sid)[:6000]
    body = (f'<nav class="crumbs"><a href="{url(lang, "crypto")}">{esc(TR[lang]["ui"]["crypto"])}</a> / <a href="{url(lang, "stablecoins")}">{esc(T["nav"])}</a> / {esc(name)}</nav>'
            f'<div class="ahead">{st_logo(v, tk)}<div><h1>{esc(name)} ({esc(tk)})</h1></div></div><p class="lead" style="margin-top:10px">{ml}</p>'
            f'<section class="section"><div class="ktiles">{tiles}</div></section>{chart}{mkt}{about}{cv}'
            f'<section class="section"><h2>{esc(T["others"])}</h2><div class="chips">{others}</div></section><p class="note">{esc(T["note"])}</p>')
    title = f'{name} ({tk}) {esc(TR[lang]["ui"]["price"]).lower()}: {price(pr)} | {BRAND}'
    desc = _re.sub('<[^>]+>', '', ml)[:300]
    ld = {"@context": "https://schema.org", "@type": "FinancialProduct", "name": f'{name} ({tk})', "category": "Stablecoin"}
    return sid, shell(lang, sid, title, desc, body, {'_sec': 'crypto'}, ver, [ld])


def st_hub(lang, ver):
    T, K = STX[lang], MKT[lang]
    ids = st_ids()
    rows = ''
    for n, sid in enumerate(ids, 1):
        v = SB[sid.upper()]
        ref = (METRICS.get('gold') or {}).get('price') if v.get('gold') else 1.0
        dev = v['price'] / ref - 1 if ref else None
        rows += (f'<tr><td class="l n hide-sm">{n}</td><td class="l"><a class="asset" href="{url(lang, sid)}">{stable_icon(sid.upper()) or st_logo(v, sid.upper()).replace(" xl", "")}<span><span class="nm">{esc(v["name"])}</span>'
                 f'<span class="tk">{esc(sid.upper())}</span></span></a></td><td class="num">{price(v["price"])}</td><td class="num hide-sm">{pct(dev) if dev is not None else "—"}</td>'
                 f'<td class="num {cls(v.get("c7"))} hide-sm">{pct(v.get("c7")) if v.get("c7") is not None else "—"}</td><td class="num">{fbig(v["mcap"]) if v.get("mcap") else "—"}</td>'
                 f'<td class="num hide-md">{fbig(v["vol"]) if v.get("vol") else "—"}</td><td class="hide-sm">{spark(v.get("s7"), band=0 if v.get("gold") else 0.005)}</td></tr>')
    head = (f'<tr><th class="l n hide-sm">#</th><th class="l">{esc(TR[lang]["ui"]["name"])}</th><th>{esc(TR[lang]["ui"]["price"])}</th><th class="hide-sm">{esc(T["peg"])}</th>'
            f'<th class="hide-sm">{esc(K["d7"])}</th><th>{esc(K["mcap"])}</th><th class="hide-md">{esc(K["vol"])}</th><th class="hide-sm">{esc(K["k7"])}</th></tr>')
    tot = sum(SB[i.upper()].get('mcap') or 0 for i in ids if not SB[i.upper()].get('gold'))
    lead = T['d'].format(n=len(ids)) + f' {esc(K["mcap"])}: <b>{fbig(tot)}</b>.'
    body = (f'<nav class="crumbs"><a href="{url(lang, "crypto")}">{esc(TR[lang]["ui"]["crypto"])}</a> / {esc(T["nav"])}</nav><h1>{esc(T["h1"])}</h1>'
            f'<p class="lead">{lead}</p><section class="section"><div class="tw"><table class="mt"><thead>{head}</thead><tbody>{rows}</tbody></table></div></section>'
            f'<section class="section card"><p>{esc(T["risk"])}</p></section><p class="note">{esc(T["note"])}</p>')
    return 'stablecoins', shell(lang, 'stablecoins', f'{T["h1"]} | {BRAND}', T['d'].format(n=len(ids)), body, {'_sec': 'crypto'}, ver)


def st_pages(lang, ver):
    if not SB:
        return []
    return [st_hub(lang, ver)] + [st_page(lang, i, ver) for i in st_ids()]


def xc_pages(lang, ver):
    if not xc_has(lang):
        return []
    out = [xc_spot_page(lang, ver), xc_spot_page(lang, ver, 2), xc_der_page(lang, ver)]
    if True:   # exchange pages in every language
        out += [xc_detail_page(lang, x, ver) for x in XCH.get('detail', {}) if any(e['id'] == x for e in XCH['spot'])]
    return out


PARTNER_EMAIL = 'partners@whatifstack.com'   # forwarded to the owner's mailbox (set up by the owner in DNS/email forwarding)
PARTNER_NAV = {'uk': 'Партнерам і рекламодавцям', 'en': 'For partners & advertisers', 'es': 'Para socios y anunciantes', 'pt': 'Para parceiros e anunciantes',
               'de': 'Für Partner & Werbekunden', 'fr': 'Partenaires & annonceurs', 'it': 'Per partner e inserzionisti', 'pl': 'Dla partnerów i reklamodawców',
               'tr': 'Ortaklar ve reklam verenler', 'nl': 'Voor partners & adverteerders', 'ru': 'Партнёрам и рекламодателям', 'id': 'Untuk mitra & pengiklan',
               'vi': 'Dành cho đối tác & nhà quảng cáo', 'th': 'สำหรับพาร์ทเนอร์และผู้ลงโฆษณา', 'hi': 'पार्टनर और विज्ञापनदाताओं के लिए', 'ja': 'パートナー・広告主の方へ',
               'ko': '파트너·광고주 안내', 'zh': '合作与广告', 'ar': 'للشركاء والمعلنين', 'fil': 'Para sa partners at advertisers'}
PARTNER_TXT = {
 'en': dict(h1='Partner with WhatIfStack', lead='WhatIfStack explains crypto, stocks and gold in plain language with real numbers — in 20 languages. We work with exchanges, brokers, wallets and fintech products that are licensed for the audiences we send them.',
            what='What we offer', offer=['Referral / affiliate integration: buy buttons on asset pages, exchange and broker rankings, comparison tables (always labelled "partner link").',
                                         'Native offer cards on the home page and asset pages (one card per page, clearly marked).',
                                         'Sponsored articles and guides marked as sponsored, written to our editorial policy.',
                                         'Telegram, X, Instagram, Threads, Bluesky and Facebook posts.'],
            not_='What we do not do', no=['Sell positions in rankings — rankings use public data (CoinGecko, Yahoo Finance).',
                                           'Promise profit, run "free money" campaigns or advise how to bypass regional restrictions.',
                                           'Work with unlicensed brokers or projects that look like scams.'],
            reach='Reach', facts='{pages} pages in 20 languages · {assets} assets (crypto, stocks, ETFs, metals) · {stocks} company pages · daily market news and analyses',
            contact='Contact', cta='Write to us: {mail} — tell us the product, regions and the model (CPA, revenue share, sponsorship). We reply within 2 working days.'),
 'uk': dict(h1='Партнерство з WhatIfStack', lead='WhatIfStack пояснює крипту, акції й золото простою мовою з реальними цифрами — 20 мовами. Ми працюємо з біржами, брокерами, гаманцями й фінтех-продуктами, які мають ліцензію для аудиторії, яку ми до них приводимо.',
            what='Що ми пропонуємо', offer=['Реферальна / партнерська інтеграція: кнопки «Купити» на сторінках активів, рейтинги бірж і брокерів, порівняльні таблиці (завжди з позначкою «партнерське посилання»).',
                                           'Нативні картки-офери на головній і сторінках активів (одна картка на сторінку, з чіткою позначкою).',
                                           'Спонсорські статті й гайди з позначкою «спонсорський матеріал», за нашою редакційною політикою.',
                                           'Пости в Telegram, X, Instagram, Threads, Bluesky і Facebook.'],
            not_='Чого ми не робимо', no=['Не продаємо місця в рейтингах — вони рахуються з відкритих даних (CoinGecko, Yahoo Finance).',
                                          'Не обіцяємо прибутку, не робимо кампаній «гроші за просто так» і не радимо, як обійти регіональні обмеження.',
                                          'Не працюємо з неліцензованими брокерами й проєктами, схожими на шахрайство.'],
            reach='Охоплення', facts='{pages} сторінок 20 мовами · {assets} активів (крипта, акції, ETF, метали) · {stocks} сторінок компаній · щоденні новини ринку й розбори',
            contact='Контакт', cta='Пишіть нам: {mail} — розкажіть про продукт, регіони й модель (CPA, revenue share, спонсорство). Відповідаємо протягом 2 робочих днів.'),
}


# Directories and catalogues that list WhatIfStack (add a row when a listing goes live)
LISTED = [('PolyMart — crypto tools directory', 'https://polymart.app/crypto'),
          ('Indie Hackers', 'https://www.indiehackers.com/product/whatifstack')]
LISTED_H = {'en': 'Find WhatIfStack on', 'uk': 'WhatIfStack на інших сайтах'}


def partners_page(lang, ver, npages):
    t = PARTNER_TXT[lang]
    mail = f'<a href="mailto:{PARTNER_EMAIL}">{PARTNER_EMAIL}</a>'
    li = lambda xs: '<ul>' + ''.join(f'<li>{esc(x)}</li>' for x in xs) + '</ul>'
    nst = sum(1 for a in A.values() if a['cat'] == 'stock')
    body = (f'<h1>{esc(t["h1"])}</h1><p class="lead">{esc(t["lead"])}</p>'
            f'<section class="section card"><h2>{esc(t["reach"])}</h2><p>{esc(t["facts"].format(pages=_num(npages, 0) + "+", assets=_num(len(A), 0), stocks=_num(nst, 0)))}</p></section>'
            f'<section class="section card"><h2>{esc(t["what"])}</h2>{li(t["offer"])}</section>'
            f'<section class="section card"><h2>{esc(t["not_"])}</h2>{li(t["no"])}</section>'
            f'<section class="section card"><h2>{esc(t["contact"])}</h2><p>{esc(t["cta"]).replace(esc("{mail}"), mail)}</p></section>'
            f'<section class="section card listed"><h2>{esc(LISTED_H.get(lang, LISTED_H["en"]))}</h2><ul>'
            + ''.join(f'<li><a href="{u}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n, u in LISTED) + '</ul></section>')
    return shell(lang, 'partners', f'{t["h1"]} | {BRAND}', t['lead'], body, {}, ver)

def stock_peers(aid, k=8):
    a = A[aid]
    st = stock_stats(a)
    if not st or a['cat'] != 'stock':
        return []
    me = STOCKINFO.get(a.get('yahoo') or '', {}).get('mcap') or 0
    def sim(key):
        return [i for i, b in A.items() if i != aid and b['cat'] == 'stock' and stock_stats(b).get(key) and stock_stats(b).get(key) == st.get(key)]
    pool = sim('ind') if st.get('ind') else []
    if len(pool) < 4 and st.get('sec'):
        pool = list(dict.fromkeys(pool + sim('sec')))
    mc = lambda i: STOCKINFO.get(A[i].get('yahoo') or '', {}).get('mcap') or 0
    pool.sort(key=lambda i: abs(math.log10((mc(i) or 1e6) / (me or 1e9))))
    return pool[:k]


def tg_card(lang, src):
    """'Join our Telegram channel' card; clicks counted by /go/tgchannel with the placement in `from`."""
    t = TGJ[lang]
    return (f'<a class="offer section tgj" href="/go/tgchannel?from={src}&l={lang}" target="_blank" rel="noopener">'
            f'<span class="ofi" aria-hidden="true">✈️</span><span class="oft"><b>{esc(t["t"])}</b><span>{esc(t["d"])}</span></span>'
            f'<span class="btn">{esc(t["cta"])}</span></a>')


def offer_card(lang, src):
    """One native partner offer (Telegram Wallet bonus); clicks counted by /go/ with the placement in `from`."""
    o = OFFER_TGW[lang]
    alt = {}   # owner 2026-11-26: visitors from a country with a featured bonus (data/bonuses.json feat + tz) see that offer instead (swapped in app.js)
    for cc, C in (BONUS.get('countries') or {}).items():
        it = next((i for i in C.get('items', []) if i['id'] == C.get('feat')), None)
        bn = it and (it.get('banner', {}).get(lang) or it.get('banner', {}).get('en'))
        if bn and C.get('tz'):
            alt[cc] = dict(z=C['tz'], h=f'/go/{it["go"]}?from={src}-{cc}&l={lang}', u=it.get('until') or '', **bn)
    da = f' data-alt="{esc(json.dumps(alt, ensure_ascii=False, separators=(",", ":")))}"' if alt else ''
    return (f'<a class="offer section" href="/go/tgwallet?from={src}&l={lang}" target="_blank" rel="sponsored noopener"{da}>'
            f'<span class="ofi" aria-hidden="true">🎁</span><span class="oft"><b>{esc(o["t"])}</b><span>{esc(o["d"])}</span><small>{esc(o["note"])}</small></span>'
            f'<span class="btn">{esc(o["cta"])}</span></a>')

def page_ok(aid, lang):
    """Quality gate (owner 2026-11-21, Google «scaled content abuse»): an asset page is indexable only when it is complete in
    this language — a description written for it (or the source text for English), price history, and key numbers for stocks.
    Incomplete pages stay open for people but get noindex and stay out of the sitemap; they join automatically once filled."""
    a = A.get(aid)
    if not a or aid not in METRICS:
        return False
    d = DESC.get(lang, {}).get(aid) or PROFILES.get(lang, {}).get(aid)
    if not d and lang == 'en':
        src = ((COININFO.get(a.get('cgid') or '', {}) if a['cat'] == 'crypto' else STOCKINFO.get(a.get('yahoo') or '', {})).get('ds') or {}).get('en')
        d = src and len(src) > 120
    # owner 2026-11-24: a fresh listing (SpaceX, Anthropic…) is what people search right now — a stock whose history simply
    # starts within the last 12 months is a new IPO, not missing data, so 1 month of prices is enough for it
    new_ipo = a['cat'] == 'stock' and a.get('start') and ym2i(a['start']) >= END_I - 12
    if not d or a.get('src') == 'cg-spot' or len(a.get('p') or []) < (2 if a['cat'] == 'crypto' else 1 if new_ipo else 6):
        return False
    return a['cat'] != 'stock' or bool(STOCKSTATS.get(a.get('yahoo') or ''))



INDEX_TOP = None


_DRIP = None
DRIP_EXTRA = {}


def drip_ok(aid):
    """Owner 2026-12-22: analyses are written 3× faster, but Google gets new Ukrainian analysis pages at an even pace —
    every analysis that existed on 2026-12-22 (data/drip.json «base») stays indexable; newer ones open per_day a day (until hold_from, see below),
    oldest first (by their front-matter date). Pages stay live for people; a held page is noindex,follow and out of the
    sitemap until its day comes, then joins by itself (static build or the live api/page.py render)."""
    global _DRIP
    if _DRIP is None:
        try:
            _DRIP = json.load(open(os.path.join(ROOT, 'data', 'drip.json')))
            _DRIP['base'] = set(_DRIP['base'])
        except (OSError, ValueError):
            _DRIP = {}
    if not _DRIP or aid in _DRIP['base']:
        return True
    cand = {i: str(m.get('date', ''))[:10] for i, m in PROFILES.get('uk', {}).items() if m.get('kind') == 'analysis' and i not in _DRIP['base']}
    for i, d in (DRIP_EXTRA or {}).items():   # analyses written after the deploy (api/page.py feed index: id → date)
        if i not in _DRIP['base']:
            cand.setdefault(i, str(d)[:10])
    new = sorted((d, i) for i, d in cand.items())
    k = next((n for n, (_, i) in enumerate(new) if i == aid), None)
    if k is None:
        return True
    import datetime as _dt
    day = _dt.date.fromisoformat(_DRIP['start']) + _dt.timedelta(days=k // max(1, int(_DRIP.get('per_day', 60))))
    # Owner 2027-01-01: «аналізи робити і зберігати, просто не подавати кожного дня … потім подамо пакетами».
    # hold_from = date from which no more analyses open to Google; the ones opened before stay open.
    # Remove hold_from (or move it) to release the next batch.
    if _DRIP.get('hold_from') and day >= _dt.date.fromisoformat(_DRIP['hold_from']):
        return False
    return _dt.date.today() >= day


def index_ok(aid, lang):
    """Index slim-down (owner «так» 2026-12-08: Google demoted the whole domain, even «whatifstack crypto», after we showed it 114k
    mostly templated pages). Google sees an asset page only when it is complete (page_ok) AND it either has a full written analysis in
    this language, or it is a top-1000 asset in uk/en. Every page stays open for people; links, menus and URLs are unchanged —
    the rest is noindex,follow and out of the sitemap/hreflang, and joins automatically once an analysis is written."""
    global INDEX_TOP
    if not page_ok(aid, lang):
        return False
    if (PROFILES.get(lang, {}).get(aid) or {}).get('kind') == 'analysis':
        return lang != 'uk' or drip_ok(aid)
    if lang != 'en':   # 2026-12-14: uk asset pages need a written analysis (Google = uk only); en keeps the top-1000 rule for Bing
        return False
    if INDEX_TOP is None:
        INDEX_TOP = set(ranked('crypto')[:500] + ranked('stock')[:500] + [i for i in A if A[i]['cat'] in ('etf', 'metal', 'cmd')])
    return aid in INDEX_TOP


def thin_page(p):
    """Templated pair pages hidden from Google (same decision): converters, X-vs-Y, «market cap of» pairs, categories under 10 assets."""
    if not isinstance(p, str):
        return False
    if p.startswith('converter/') or (p.startswith('compare/') and '-vs-' in p) or p.count('/') == 2 and p.startswith('market-cap-of/'):
        return True
    return p.startswith('categories/') and len(CAT_IDS.get(p.split('/', 1)[1], [])) < 10


def noidx(html):
    return html.replace('<link rel="canonical"', '<meta name="robots" content="noindex, follow"><link rel="canonical"', 1)


# asset page header v2 (owner 2026-12-17, CryptoRank-style «все чітко і ясно»): icon + title + rank, big live price with the change,
# a range bar (24 h live for Binance coins, 52 weeks for stocks, 1 year of monthly closes otherwise) and a section bar under it.
AHX = {'uk': ('Ціна {tk}', '24 год', '52 тижні', 'Рік', 'Мін.', 'Макс.', 'Огляд', 'Графік', 'Ринки', 'Аналіз', 'Калькулятор'),
       'en': ('{tk} price', '24h', '52 weeks', '1 year', 'Low', 'High', 'Overview', 'Chart', 'Markets', 'Analysis', 'Calculator'),
       'ru': ('Цена {tk}', '24 ч', '52 недели', 'Год', 'Мин.', 'Макс.', 'Обзор', 'График', 'Рынки', 'Анализ', 'Калькулятор'),
       'es': ('Precio de {tk}', '24 h', '52 semanas', '1 año', 'Mín.', 'Máx.', 'Resumen', 'Gráfico', 'Mercados', 'Análisis', 'Calculadora'),
       'pt': ('Preço de {tk}', '24 h', '52 semanas', '1 ano', 'Mín.', 'Máx.', 'Visão geral', 'Gráfico', 'Mercados', 'Análise', 'Calculadora'),
       'de': ('{tk} Kurs', '24 Std.', '52 Wochen', '1 Jahr', 'Tief', 'Hoch', 'Überblick', 'Chart', 'Märkte', 'Analyse', 'Rechner'),
       'fr': ('Prix {tk}', '24 h', '52 semaines', '1 an', 'Bas', 'Haut', 'Aperçu', 'Graphique', 'Marchés', 'Analyse', 'Calculateur'),
       'it': ('Prezzo {tk}', '24 ore', '52 settimane', '1 anno', 'Min.', 'Max.', 'Panoramica', 'Grafico', 'Mercati', 'Analisi', 'Calcolatore'),
       'pl': ('Cena {tk}', '24 h', '52 tygodnie', '1 rok', 'Min.', 'Maks.', 'Przegląd', 'Wykres', 'Rynki', 'Analiza', 'Kalkulator'),
       'tr': ('{tk} fiyatı', '24 sa', '52 hafta', '1 yıl', 'Düşük', 'Yüksek', 'Genel bakış', 'Grafik', 'Piyasalar', 'Analiz', 'Hesaplayıcı'),
       'nl': ('{tk} koers', '24 u', '52 weken', '1 jaar', 'Laag', 'Hoog', 'Overzicht', 'Grafiek', 'Markten', 'Analyse', 'Calculator'),
       'id': ('Harga {tk}', '24 jam', '52 minggu', '1 tahun', 'Terendah', 'Tertinggi', 'Ikhtisar', 'Grafik', 'Pasar', 'Analisis', 'Kalkulator'),
       'vi': ('Giá {tk}', '24 giờ', '52 tuần', '1 năm', 'Thấp', 'Cao', 'Tổng quan', 'Biểu đồ', 'Thị trường', 'Phân tích', 'Máy tính'),
       'th': ('ราคา {tk}', '24 ชม.', '52 สัปดาห์', '1 ปี', 'ต่ำสุด', 'สูงสุด', 'ภาพรวม', 'กราฟ', 'ตลาด', 'บทวิเคราะห์', 'เครื่องคำนวณ'),
       'hi': ('{tk} की कीमत', '24 घंटे', '52 सप्ताह', '1 वर्ष', 'न्यूनतम', 'अधिकतम', 'अवलोकन', 'चार्ट', 'बाज़ार', 'विश्लेषण', 'कैलकुलेटर'),
       'ja': ('{tk} の価格', '24時間', '52週', '1年', '安値', '高値', '概要', 'チャート', '市場', '分析', '計算機'),
       'ko': ('{tk} 가격', '24시간', '52주', '1년', '최저', '최고', '개요', '차트', '시장', '분석', '계산기'),
       'zh': ('{tk} 价格', '24小时', '52周', '1年', '最低', '最高', '概览', '图表', '市场', '分析', '计算器'),
       'ar': ('سعر {tk}', '24 ساعة', '52 أسبوعًا', 'سنة', 'الأدنى', 'الأعلى', 'نظرة عامة', 'الرسم البياني', 'الأسواق', 'التحليل', 'الحاسبة'),
       'fil': ('Presyo ng {tk}', '24 oras', '52 linggo', '1 taon', 'Pinakamababa', 'Pinakamataas', 'Buod', 'Tsart', 'Mga merkado', 'Pagsusuri', 'Calculator')}
_SRANK = None


def stock_rank(aid):
    global _SRANK
    if _SRANK is None:
        try:
            _SRANK = {i: k + 1 for k, i in enumerate(lc_ids('mcap'))}
        except Exception:
            _SRANK = {}
    return _SRANK.get(aid)


def asset_head(lang, aid, a, m, n, tk, badges):
    t = AHX.get(lang, AHX['en'])
    pr = m['price']
    rk = a.get('rank') if a['cat'] == 'crypto' else stock_rank(aid) if a['cat'] == 'stock' else None
    st = STOCKSTATS.get(a.get('yahoo') or '') if a['cat'] == 'stock' else None
    if st and st.get('l52') and st.get('h52'):
        lab, lo, hi, live = t[2], min(st['l52'], pr), max(st['h52'], pr), ''
    else:
        ps = [v for v in (a.get('p') or [])[-13:] if v] + [pr]
        lab, lo, hi, live = t[3], min(ps), max(ps), ''
        if a['cat'] == 'crypto' and (a.get('binance') or a.get('src') in ('yahoo', 'binance')):
            live = f' data-r24="{esc(t[1])}"'          # switches to the 24 h high/low once the Binance stream sends it (app.js)
    if lo is not None and hi > lo:
        bar = (f'<div class="ahr"{live} data-rg="{aid}" data-lo="{lo:.6g}" data-hi="{hi:.6g}"><div class="ahrh"><span>{esc(t[4])}</span><b>{esc(lab)}</b><span>{esc(t[5])}</span></div>'
               f'<div class="srng"><i style="left:{(pr - lo) / (hi - lo) * 100:.1f}%"></i></div><div class="ahrv"><span class="rlo">{price(lo)}</span><span class="rhi">{price(hi)}</span></div></div>')
    elif live:
        bar = (f'<div class="ahr"{live} data-rg="{aid}" hidden><div class="ahrh"><span>{esc(t[4])}</span><b>{esc(lab)}</b><span>{esc(t[5])}</span></div>'
               f'<div class="srng"><i style="left:50%"></i></div><div class="ahrv"><span class="rlo">—</span><span class="rhi">—</span></div></div>')
    else:
        bar = ''
    pf = esc(json.dumps(dict(code=hccy(lang)[0], rate=hccy(lang)[1], me=url(lang, 'me'), t={k: PF[lang][k] for k in ('addpf', 'added', 'open', 'cancel', 'qty_or_sum')}, d=ME[lang]['date']), ensure_ascii=False))
    tabs = [('#top', t[6]), ('#chart-live', t[7])]
    if has_analysis(aid, lang):
        tabs.append(('#analysis', t[9]))
    tabs.append(('#calc', t[10]))
    nav = '<nav class="atabs" aria-label="sections">' + ''.join(f'<a href="{h}"{" class=on" if k == 0 else ""}>{esc(x)}</a>' for k, (h, x) in enumerate(tabs)) + '</nav>'
    return (f'<header class="ahead2" id="top"><div class="ahid">{icon(a, True)}<div><h1>{esc(AP[lang]["h1"].format(name=n, tk=tk))}</h1>'
            f'<div class="ahb">' + (f'<span class="badge rk">№ {rk}</span> ' if rk else '') + f'{badges}</div>'
            f'<div class="aha"><button class="star big" data-s="{aid}" title="{esc(ME[lang]["star"])}">☆</button><button class="addpf" type="button" data-add="{aid}" data-cfg="{pf}">＋ {esc(PF[lang]["addpf"])}</button>{alert_btn(lang, aid)}</div></div></div>'
            f'<div class="ahp price ahp2"><small class="muted">{esc(t[0].format(tk=tk))}</small><span class="v" data-p="{aid}">{price(pr)}</span>'
            f'<div class="ahc"><span class="pill {cls(m["chg"])}" data-c="{aid}">{pct(m["chg"])}</span><span class="ahd {cls(m["chg"])}" data-dc="{aid}"></span><span class="muted">{esc(t[1])}</span></div>{local_price(a, lang)}<span id="buyslot" data-id="{aid}"></span></div>'
            f'{bar}</header>{nav}')


def asset(aid, lang, ver):
    S, u = TR[lang], TR[lang]['ui']
    a, m = A[aid], METRICS[aid]
    n, tk = nm(a, lang), a['tk']
    since = default_since(aid)
    r = simulate(aid, ym2i(since))
    since_l = mlabel(i2ym(r['frm']), lang, long=True)
    upd = mlabel(END, lang, long=True)
    b1 = next(bench(aid))
    s5 = END_I - 60
    ra5 = simulate(aid, max(s5, ym2i(a['start'])))
    rb5 = simulate(b1, max(s5, ym2i(A[b1]['start'])))
    s0 = ym2i(a['start'])
    stats = []
    for yrs, key in ((1, 'p1'), (3, 'p3'), (5, 'p5'), (10, 'p10')):
        st = END_I - yrs * 12
        if st >= s0:
            stats.append((S[key], simulate(aid, st)))
    rows = stats + [(S['p_since'].format(since=mlabel(i2ym(s0), lang)), simulate(aid, s0))]
    show = stats if len(stats) >= 2 else rows[-4:]
    X = S['x']
    lumps = []
    for yrs, key in ((1, 'p1'), (3, 'p3'), (5, 'p5'), (10, 'p10')):
        st = END_I - yrs * 12
        if st >= s0 and st - s0 < len(A[aid]['p']):
            k = A[aid]['p'][-1] / A[aid]['p'][st - s0]
            lumps.append((S[key], 1000 * k, k - 1))
    lump_cards = ''.join(f'<div class="card stat"><div class="k">{X["lump"].format(p=lab)}</div><div class="v">{usd_h(v)}</div>'
                         f'<div class="s {cls(r)}">{pct(r)}</div></div>' for lab, v, r in lumps)
    stat_cards = ''.join(
        f'<div class="card stat"><div class="k">{S["stat"].format(p=lab)}</div><div class="v">{usd_h(x["val"])}</div>'
        f'<div class="s {cls(x["roi"])}">{pct(x["roi"])} <span class="muted">· {S["invested_lc"]} {usd_h(x["inv"])}</span></div></div>' for lab, x in show)
    # owner 2026-12-02: a clear visual scale instead of 8 grey cards — bars «invested» vs «now» per period + $1,000 lump-sum bars
    mxv = max([x['val'] for _, x in show] + [x['inv'] for _, x in show] + [1])
    dbars = ''.join(f'<div class="dcol"><div class="dtop"><b>{usd_h(x["val"])}</b><span class="{cls(x["roi"])}">{pct(x["roi"])}</span></div>'
                    f'<div class="dbars"><i class="inv" style="height:{(x["inv"] / mxv) ** .5 * 100:.1f}%" title="{esc(S["invested_lc"])}"></i><i class="val {cls(x["roi"])}" style="height:{(x["val"] / mxv) ** .5 * 100:.1f}%"></i></div>'
                    f'<div class="dlab">{esc(lab)}</div></div>' for lab, x in show)
    # owner 2026-12-02 (2nd pass): the column chart only when there are 4 full periods (10+ years); younger assets get plain cards
    #   «put in → have now» with one bar each; the $1,000 lump sums are simple chips (the marker bars confused people)
    if len(show) == 4:
        dmain = f'<div class="dgrid">{dbars}</div>'
    else:
        dmain = '<div class="dcards">' + ''.join(
            f'<div class="dcard"><div class="dcl">{esc(lab)}</div><div class="dcv {cls(x["roi"])}">{usd_h(x["val"])}</div>'
            f'<div class="dci muted">{esc(S["invested_lc"])} {usd_h(x["inv"])}</div>'
            f'<div class="dcb"><i class="{cls(x["roi"])}" style="width:{min(100, x["val"] / max(x["val"], x["inv"]) * 100):.1f}%"></i></div>'
            f'<span class="dcp {cls(x["roi"])}">{pct(x["roi"])}</span></div>' for lab, x in show) + '</div>'
    lchips = ''.join(f'<div class="lchip"><small class="muted">{esc(X["lump"].format(p=lab))}</small><b>{usd_h(v)}</b><span class="{cls(r)}">{pct(r)}</span></div>' for lab, v, r in lumps)
    dviz = (f'<section class="card dviz section"><div class="dhd"><h2>{S["stat"].format(p="").strip(" ·")}</h2>'
            + (f'<span class="dleg"><i class="inv"></i>{esc(S["invested_lc"])} <i class="val good"></i>{esc(S["now"])}</span>' if len(show) == 4 else '') + '</div>'
            f'{dmain}' + (f'<div class="lchips">{lchips}</div>' if lchips else '') + '</section>')
    ptable = (f'<table class="rt"><tr><th>{S["period"]}</th><th>{u["invested"]}</th><th>{S["now"]}</th><th>{S["result"]}</th></tr>' +
              ''.join(f'<tr><td class="a">{lab}</td><td>{usd_h(x["inv"])}</td><td>{usd_h(x["val"])}</td><td class="{cls(x["roi"])}">{pct(x["roi"])}</td></tr>' for lab, x in rows) +
              '</table>')
    f = dict(name=n, tk=tk, since=since_l, inv=usd(r['inv']), val=usd(r['val']), roi=pct(r['roi']), n=len(A) - 1, upd=upd,
             bench=nm(A[b1], lang), ra=pct(ra5['roi']), rb=pct(rb5['roi']), r1=pct(m['r1']), r5=pct(m['r5']), ten=TEN)
    _apf = dict(f, price=price(m['price']), ten=_re.sub(r'<[^>]+>', '', TEN))
    title, desc = AP[lang]['title'].format(**_apf), AP[lang]['desc'].format(**_apf)
    if lang == 'ja' and a['cat'] not in ('stock', 'etf'):   # 株価 = share price; coins and metals have a 価格
        title, desc = title.replace('株価', '価格'), desc.replace('株価', '価格')
    if m.get('price') and ' — ' in title:   # a live number in the snippet: «Bitcoin (BTC): price, chart and news — $64,215»
        title = title.rsplit(' — ', 1)[0] + MCALC[lang] + ' — ' + _re.sub(r'<[^>]+>', '', usd(m['price']) if 1 <= m['price'] < 1e6 else price(m['price']))
    if (PROFILES.get(lang, {}).get(aid) or {}).get('kind') == 'analysis' and lang in ANW:
        w = ANW[lang]
        for sep, ins in (('）', '）' + w + ('・' if lang == 'ja' else '、')), ('), ', '), ' + w + ', '), (': ', ': ' + w + ', '),
                         (') ', ') ' + w + ('، ' if lang == 'ar' else ' ' if lang == 'th' else ', '))):
            if sep in title:
                title = title.replace(sep, ins, 1)
                break
    fe = dict(f, name=esc(n), inv=usd_h(r['inv']), val=usd_h(r['val']), roi=f'<span class="{cls(r["roi"])}">{pct(r["roi"])}</span>')
    faq = [(S['q1'].format(**f), S['a1'].format(**f)), (S['q2'].format(**f), S['a2'].format(**f)),
           (S['q4'].format(**f), S['a4'].format(**f)), (S['q3'], S['a3'])]
    if m['r1'] is None or m['r5'] is None:
        faq.pop(2)
    faq = stock_faq(lang, aid) + faq
    if lumps:
        lab, v, r5_ = lumps[min(2, len(lumps) - 1)]
        faq.insert(1, (X['q5'].format(name=n, p=lab), X['a5'].format(name=n, p=lab, v=usd(v), roi=pct(r5_))))
    sim = similar_ids(lang, aid)
    cat = S['cat_' + a['cat']]
    crumbs = f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / {esc(cat)} / {esc(n)}</nav>'
    badges = f'<span class="badge">{esc(tk)}</span> <span class="badge">{esc(cat)}</span>' + (cat_chips(lang, aid) or (f' <span class="badge">{esc(a["sector"])}</span>' if a.get('sector') else ''))
    head = crumbs + asset_head(lang, aid, a, m, n, tk, badges)
    if (a.get('yahoo') or '').endswith('=F') and a['tk'] not in ('XAU', 'XAG'):
        head += f'<p class="note">{esc(CMD_NOTE[lang])}</p>'
    w = S['w']
    loc = TV_LOC.get(lang, 'en')
    tvs = tv_symbol(a)
    if tvs and tvs.startswith('GT:'):   # DEX-only coin: GeckoTerminal's chart (TradingView charting library) of its most liquid pool
        net, pool = tvs[3:].split('/', 1)
        tv = (f'<section class="card tvcard" id="chart-live"><div class="charthead"><h2>{w["live_chart"]} · {esc(tk)}</h2><span class="livebadge"><i></i>{w["live"]}</span>'
              f'<a class="tvref" href="https://www.geckoterminal.com/{esc(net)}/pools/{esc(pool)}" target="_blank" rel="noopener">GeckoTerminal ↗</a></div>'
              f'<iframe class="gtchart" loading="lazy" title="{esc(tk)} chart" src="https://www.geckoterminal.com/{esc(net)}/pools/{esc(pool)}?embed=1&info=0&swaps=0&grayscale=0&light_chart=0" '
              f'style="width:100%;height:480px;border:0;border-radius:12px" allow="clipboard-write"></iframe></section>')
        tech_news = ''
    elif tvs and not tv_embeddable(tvs):   # TradingView cannot show it (would fall back to Apple): our own chart from exchange / Yahoo data
        tv = own_chart(lang, a, aid)
        tech_news = ''
    elif tvs:
        tv = (f'<section class="card tvcard" id="chart-live"><div class="charthead"><h2>{w["live_chart"]} · {esc(tk)}</h2><span class="livebadge"><i></i>{w["live"]}</span><a class="tvref" href="https://www.tradingview.com/chart/?symbol={_up.quote(tvs)}&share_your_love=AleksDu" target="_blank" rel="sponsored noopener" title="TradingView">TradingView ↗</a></div>'
              + tvw('advanced-chart', dict(autosize=True, symbol=tv_symbol(a), interval='D', range='12M', timezone='Etc/UTC', theme='light', style='1', locale=loc,
                                           allow_symbol_change=False, hide_side_toolbar=False, withdateranges=True, save_image=False), 480) + '</section>')
        tech_news = ''   # owner 2026-12-21: TradingView technical analysis + news timeline removed (heavy, confusing); our news stay at the top
        if a['cat'] in ('stock', 'etf'):
            tech_news += (f'<section class="card section"><h2>{X["fund"]} · {esc(tk)}</h2>'
                          + tvw('financials', dict(isTransparent=True, displayMode='regular', width='100%', height='100%', colorTheme='light', symbol=tv_symbol(a), locale=loc), 520)
                          + '</section>')
    else:   # no free live chart for this symbol -> our own monthly chart
        tv, tech_news = own_chart(lang, a, aid), ''
    dca_lead = f'<p class="lead" style="margin-top:10px">{S["a_lead"].format(**fe)}</p>'
    cr = a['cat'] == 'crypto'
    if cr:   # CoinMarketCap-style: the first sentence is the market (price, 24h/7d, market cap and rank, volume); DCA moves to its cards
        L, (mc, vol, c7, _s7) = MLEAD[lang], mkt_of(aid)
        ml = L['p'].format(name=esc(nm(a, lang)), price=f'<b data-p="{aid}">{price(METRICS[aid]["price"])}</b>', chg=f'<span class="{cls(METRICS[aid]["chg"])}" data-c="{aid}">{pct(METRICS[aid]["chg"])}</span>')
        if c7 is not None:
            ml += L['w'].format(c7=f'<span class="{cls(c7)}">{pct(c7)}</span>')
        if mc and a.get('rank'):
            ml += L['m'].format(mcap=f'<b>{fbig(mc)}</b>', rank=a['rank']) + (L['v'].format(vol=f'<b>{fbig(vol)}</b>') if vol else '')
        lead_top = f'<p class="lead" style="margin-top:10px">{ml}{"" if lang in ("ja", "zh") else "."}</p>'
    else:
        lead_top = dca_lead
    # owner 2026-12-21 (quality pass): removed here — markets/pairs table, DCA bars (dviz), 2nd DCA lead, offer card (Inzhur), Telegram card, embed;
    # whales moved to the end; 2026-12-21 later: the market/DCA lead sentence and the top «What's happening» news box removed (news list stays lower)
    body = (f'{head}<div class="chartside section">{tv}{side_block(lang, aid)}</div>{qconv(lang, aid)}{mco_asset_block(lang, aid)}{stock_block(lang, aid)}{analysis_block(lang, aid)}{'' if cr or analysis_block(lang, aid) else xoffer_ph(lang)}{long_block(lang, aid)}{seas_block(lang, aid)}{calc_block(lang)}{tech_news}{(whale_box(lang, hl_coin(aid)) if hl_coin(aid) else '') if cr else ''}'
            f'<div class="cols2 section"><section class="card"><h2>{S["a_periods"].format(**fe)}</h2>{ptable}</section>'
            f'<section class="card faq"><h2>{S["faq"]}</h2>' + ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(x)}</p></details>' for q, x in faq) + '</section></div>'
            + (f'<section class="section">{table_block(lang, peers, esc(KS[lang]["peers"]), interactive=False)}</section>' if (peers := stock_peers(aid)) else '') +
            f'<section class="section">{table_block(lang, sim, S["a_similar"] + ": " + esc(cat), interactive=False)}</section>'
            + hot_more(lang, aid)   # owner 2026-12-23: the asset's news list at the very bottom
            + f'<p class="note">{esc(S["about"].format(**f))}</p>')
    jsonld = [{"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": S['loc'],
               "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in faq]},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": BRAND, "item": SITE + url(lang)},
                  {"@type": "ListItem", "position": 2, "name": n, "item": SITE + url(lang, aid)}]}]
    sel = [aid] + list(bench(aid))[:2]
    page = shell(lang, aid, title, desc, body, dict(sel=sel, since=since, asset=aid), ver, jsonld)
    return page if index_ok(aid, lang) else noidx(page)



# ---------------- hubs, tools ----------------
# ---------------- habits -> money ----------------
HSLUG = {'coffee': 'coffee', 'cig': 'cigarettes', 'delivery': 'food-delivery', 'subs': 'subscriptions', 'save': 'save-daily'}
HASSETS = [i for i in ('spy', 'qqq', 'btc', 'gold') if i in A]
HICON = {'coffee': '☕', 'cig': '🚬', 'delivery': '🍔', 'subs': '📺', 'save': '🐷'}
CCY_SYM = {'USD': '$', 'EUR': '€', 'UAH': '₴', 'PLN': 'zł', 'BRL': 'R$', 'TRY': '₺', 'RUB': '₽', 'IDR': 'Rp', 'VND': '₫', 'THB': '฿',
           'INR': '₹', 'JPY': '¥', 'KRW': '₩', 'CNY': '¥', 'AED': 'AED', 'PHP': '₱'}
CCY_SUFFIX = {'PLN', 'UAH', 'RUB', 'VND', 'AED'}


def hccy(lang):
    c = LOCAL_CCY.get(lang, 'usd')
    code = c[3:] if c.startswith('fx:') else 'USD'
    rate = 1.0 if code == 'USD' else FX.get('rates', {}).get(code)
    return (code, rate) if rate else ('USD', 1.0)


def money(v, code):
    s = f"{v:,.0f}" if abs(v) >= 100 else f"{v:,.2f}"
    sym = CCY_SYM.get(code, code)
    return f"{s} {sym}" if code in CCY_SUFFIX else f"{sym}{s}"


def hsim(lang, sc, years, aid, price=None, times=None, per=None):
    code, rate = hccy(lang)
    t0, p0 = HUNITS[sc]
    price = HPRICE[lang][HSCEN.index(sc)] if price is None else price
    times, per = times or t0, per or p0
    daily_usd = price * times / {'d': 1, 'w': 7, 'm': 30.4375}[per] / rate
    r = simulate(aid, END_I - years * 12, daily_usd)
    return dict(inv=r['inv'] * rate, val=r['val'] * rate, roi=r['roi'], code=code)


def habit_page(lang, sc, ver):
    S, h = TR[lang], HB[lang]
    phrase, h1, d = h[sc]
    code, rate = hccy(lang)
    t0, p0 = HUNITS[sc]
    price = HPRICE[lang][HSCEN.index(sc)]
    yl = {1: S['p1'], 3: S['p3'], 5: S['p5'], 10: S['p10']}
    r = hsim(lang, sc, 10, 'spy')
    sent = h['res'].format(y=yl[10], habit=phrase[:1].upper() + phrase[1:] if h['res'].startswith('{habit}') else phrase, spent=money(r['inv'], code), asset=nm(A['spy'], lang), val=money(r['val'], code), roi=pct(r['roi']))
    per_l = h['per'].split('|')
    per_opts = ''.join(f'<option value="{v}"{" selected" if v == p0 else ""}>{esc(t)}</option>' for v, t in zip('dwm', per_l))
    aseg = ''.join(f'<button data-v="{i}"{" class=on" if i == "spy" else ""}>{esc(nm(A[i], lang))}</button>' for i in HASSETS)
    yseg = ''.join(f'<button data-v="{y}"{" class=on" if y == 10 else ""}>{esc(yl[y])}</button>' for y in (1, 3, 5, 10))
    rows = ''
    for i in HASSETS:
        x = hsim(lang, sc, 10, i)
        rows += (f'<tr data-a="{i}"><td class="name"><a href="{aurl(lang, i)}">{icon(A[i])}{esc(nm(A[i], lang))}</a></td>'
                 f'<td class="mono">{money(x["inv"], code)}</td><td class="mono"><b>{money(x["val"], code)}</b></td><td class="mono {cls(x["roi"])}">{pct(x["roi"])}</td></tr>')
    u = S['ui']
    calc = (f'<div class="card hcalc" id="hcalc" data-sc="{sc}">'
            f'<div class="hrow"><label class="f">{h["price"]}<div class="inp"><input id="hp" type="number" min="0" step="any" value="{price:g}"><span class="muted">{CCY_SYM.get(code, code)}</span></div></label>'
            f'<label class="f">{h["times"]}<div class="inp"><input id="ht" type="number" min="0" step="any" value="{t0}" style="max-width:70px"><select id="hper">{per_opts}</select></div></label></div>'
            f'<div class="hrow"><div class="f">{h["inv"]}<div class="seg" id="has">{aseg}</div></div><div class="f">{h["yrs"]}<div class="seg" id="hy">{yseg}</div></div></div>'
            f'<div class="hres"><div class="v good" id="hval">{money(r["val"], code)}</div><p id="hsent">{esc(sent)}</p></div>'
            f'<h2>{h["tbl"]}</h2><div class="tw"><table class="mt"><thead><tr><th style="text-align:left">{u["name"]}</th><th>{u["invested"]}</th><th>{u["value"]}</th><th>%</th></tr></thead><tbody id="htb">{rows}</tbody></table></div>'
            f'<p class="muted" style="font-size:13px">{h["note"]}</p></div>')
    others = ''.join(f'<a class="card hcard" href="{url(lang, "habits/" + HSLUG[k])}"><span>{HICON[k]}</span><b>{esc(HB[lang][k][1])}</b></a>' for k in HSCEN if k != sc)
    body = (f'<div class="crumbs"><a href="{url(lang, "habits")}">{h["nav"]}</a></div><h1>{HICON[sc]} {esc(h1)}</h1><p class="lead">{esc(d)}</p>{calc}'
            f'<section class="section"><h2>{h["other"]}</h2><div class="hgrid">{others}</div></section>'
            f'<section class="banner section"><div><b>{esc(h["cta"])}</b></div><a class="btn" href="{url(lang, "compare")}">{esc(h["cta"])} →</a></section>')
    cfg = dict(habit=dict(sc=sc, code=code, rate=rate, res=h['res'], phrase=phrase, yl={str(k): v for k, v in yl.items()}, assets=HASSETS))
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": h1, "acceptedAnswer": {"@type": "Answer", "text": sent}}]}
    return shell(lang, 'habits/' + HSLUG[sc], f'{h1} | {BRAND}', d, body, cfg, ver, [faq])


def tools_menu(lang):
    t = TT[lang]
    S = TR[lang]
    items = [('learn', '🎓 ' + LRN[lang]['nav']), ('compare', S['nav_cmp']), ('converter', HCONV[lang]), ('largest-companies', LC[lang]['nav']), ('world-assets', WA[lang]['nav']),
             ('memes', MEM[lang]['nav']), ('categories', TG[lang]['nav']), ('bitcoin-halving', t['v_nav']), ('calculators', CH[lang][0])]
    if INVD:
        items.insert(3, ('investors', INV[lang]['nav']))
    items.insert(1, ('trading', '🐋 ' + TRD[lang]['nav']))
    items.insert(3, ('market-cap-of', '⚖️ ' + MCO[lang]['hub_h1'].rstrip('…. ')))
    items.insert(4, ('fear-and-greed', '😨 ' + TR[lang]['w']['fng']))
    if lang == 'uk':
        items.append(('ovdp', '🇺🇦 ОВДП і акції з України'))
    if lang in CONN:
        items.append(('ai/connect', CONN[lang]['nav']))
    return items


def calc_hub_items(lang):
    t = TT[lang]
    it = [('compound-interest', '📈', IC[lang]['nav']), ('habits', '☕', HB[lang]['nav']), ('millionaire', '🎯', t['g_nav'])]
    if CPI['c']:
        it.append(('inflation', '🎈', t['i_nav']))
    it += [('dividends', '💸', DV[lang]['nav']), ('average-price', '⚖️', AV[lang]['nav']), ('ath', '📉', t['a_h1'].split(':')[0].split('?')[0]),
           ('compare', '⇅', TR[lang]['nav_cmp']), ('converter', '🔁', HCONV[lang])]
    if lang in OV:
        it.append(('ovdp', '🏛️', OV[lang]['nav']))
    if lang in TAX:
        it.append(('taxes', '🧾', TAX[lang]['h1']))
    it.append(('widgets', '🧩', EMB[lang]['nav']))
    return [x for x in it if has_page(lang, x[0])]


CAB = {'uk': dict(h1='Мій кабінет', lead='Усі твої гроші в одному місці: акції, ETF, золото, крипта, ОВДП і депозити. Додай один раз, і щодня бачиш, скільки вони коштують і скільки ти заробив.',
                 all='Усі мої гроші', earned='Заробив за весь час', empty='Тут буде вся сума твоїх вкладень. Почни з одного запису, це займе хвилину.',
                 add='Додати', a_pf='Акцію, крипту чи золото', a_pf_d='Купівля, кількість і ціна', a_ov='ОВДП', a_ov_d='Сума, дохідність і дата погашення', a_dep='Депозит', a_dep_d='Банк, ставка і строк',
                 k=dict(stock='Акції', etf='ETF', gold='Золото', crypto='Крипта', ovdp='ОВДП', dep='Депозити'),
                 st_h='Щоденні бали', st_dn='{n} д.', st_d='Заходь щодня і збирай бали. Пропустив день, і відлік почнеться з першого дня.', st_day='День {n} з 7', st_pts='балів', st_best='Найдовша серія: {n} дн.', st_today='Сьогодні +{v}', st_toast='+{v} балів · день {n} з 7',
                 more='Ще', nav_pf='Портфель', nav_wl='Обране', nav_pl='Регулярні покупки', nav_ob='ОВДП і депозити', plans='Мої регулярні покупки'),
       'ru': dict(h1='Мой кабинет', lead='Все твои деньги в одном месте: акции, ETF, золото, крипта, ОВГЗ и депозиты. Добавь один раз и каждый день видишь, сколько они стоят и сколько ты заработал.',
                  all='Все мои деньги', earned='Заработал за всё время', empty='Здесь будет вся сумма твоих вложений. Начни с одной записи, это займёт минуту.',
                  add='Добавить', a_pf='Акцию, крипту или золото', a_pf_d='Покупка, количество и цена', a_ov='ОВГЗ', a_ov_d='Сумма, доходность и дата погашения', a_dep='Депозит', a_dep_d='Банк, ставка и срок',
                  k=dict(stock='Акции', etf='ETF', gold='Золото', crypto='Крипта', ovdp='ОВГЗ', dep='Депозиты'),
                  st_h='Ежедневные баллы', st_dn='{n} д.', st_d='Заходи каждый день и собирай баллы. Пропустил день, и отсчёт начнётся с первого дня.', st_day='День {n} из 7', st_pts='баллов', st_best='Самая длинная серия: {n} дн.', st_today='Сегодня +{v}', st_toast='+{v} баллов · день {n} из 7',
                  more='Ещё', nav_pf='Портфель', nav_wl='Избранное', nav_pl='Регулярные покупки', nav_ob='ОВГЗ и депозиты', plans='Мои регулярные покупки'),
       'en': dict(h1='My account', lead='All your money in one place: stocks, ETFs, gold, crypto, bonds and deposits. Add it once and see every day what it is worth and what you have earned.',
                  all='All my money', earned='Earned so far', empty='Your total will show here. Start with one entry, it takes a minute.',
                  add='Add', a_pf='Stock, crypto or gold', a_pf_d='Purchase, amount and price', a_ov='Bond', a_ov_d='Amount, yield and maturity', a_dep='Deposit', a_dep_d='Bank, rate and term',
                  k=dict(stock='Stocks', etf='ETF', gold='Gold', crypto='Crypto', ovdp='Bonds', dep='Deposits'),
                  st_h='Daily points', st_dn='Day {n}', st_d='Come back every day to collect points. Miss a day and you start again from day one.', st_day='Day {n} of 7', st_pts='points', st_best='Longest streak: {n} days', st_today='Today +{v}', st_toast='+{v} points · day {n} of 7',
                  more='More', nav_pf='Portfolio', nav_wl='Watchlist', nav_pl='Regular buys', nav_ob='Bonds and deposits', plans='My regular buys')}
STREAK = [10, 15, 20, 25, 30, 40, 50]   # owner 2026-12-21: day 1 = 10 … day 7 = 50, then again; a missed day resets


DEPK = {'uk': dict(h='Мої ОВДП і депозити', d='Додай облігації та депозити: банк, сума, ставка і дати. Побачиш, скільки вже нараховано, скільки буде в кінці і коли прийдуть гроші. Для депозитів дохід рахуємо після податку 23%.',
                  ovdp='ОВДП', dep='Депозит', dname='Депозит', dname_ph='напр. Депозит на рік', bank='Банк', dend='Дата закінчення', dadd='Додати депозит', total='Усього вкладено', net='після податку'),
        'ru': dict(h='Мои ОВГЗ и депозиты', d='Добавь облигации и депозиты: банк, сумма, ставка и даты. Увидишь, сколько уже начислено, сколько будет в конце и когда придут деньги. Для депозитов доход считаем после налога 23%.',
                   ovdp='ОВГЗ', dep='Депозит', dname='Депозит', dname_ph='напр. Депозит на год', bank='Банк', dend='Дата окончания', dadd='Добавить депозит', total='Всего вложено', net='после налога'),
        'en': dict(h='My bonds and deposits', d='Add bonds and bank deposits: bank, amount, rate and dates. See what has accrued, what you get at the end and when the money arrives. Deposit income is shown after the 23% Ukrainian tax.',
                   ovdp='Bonds', dep='Deposit', dname='Deposit', dname_ph='e.g. 1-year deposit', bank='Bank', dend='End date', dadd='Add deposit', total='Total invested', net='after tax')}


CALC_DESC = {'uk': {'compound-interest': 'Скільки виросте сума з поповненнями, податком та інфляцією', 'compare': 'Скільки зібрав би, якби регулярно купував акції, крипту чи золото',
                     'deposits-ukraine': 'Найкращі ставки банків і чистий дохід після податку', 'ovdp': 'Скільки заробиш на ОВДП у гривні, доларах чи євро',
                     'millionaire': 'Скільки відкладати щомісяця, щоб зібрати мільйон', 'habits': 'Скільки зібрав би, якби не витрачав на каву чи сигарети',
                     'inflation': 'Скільки втрачають гроші, що лежать без діла', 'dividends': 'Скільки принесуть дивіденди і як вони ростуть з роками',
                     'average-price': 'Середня ціна, якщо купував частинами', 'ath': 'Наскільки монета зараз нижче свого рекорду',
                     'converter': 'Перевести крипту, акції чи золото в гривні й долари', 'taxes': 'Скільки податку з крипти й акцій у твоїй країні',
                     'widgets': 'Живі ціни й калькулятор для свого сайту', 'bonuses': 'Чесні бонуси банків і бірж за реєстрацію',
                     'ovdp/brokers': 'Порівняння банків і брокерів: комісії, валюти, випуски', 'me': 'Записуй свої ОВДП і депозити, бач дохід і дати виплат',
                     'buy-stocks-ukraine': 'Як українцю купити акції США і світу: крок за кроком', 'stocks-ukraine': 'Акції українських компаній: ціни і графіки'},
             'ru': {'compound-interest': 'Сколько вырастет сумма с пополнениями, налогом и инфляцией', 'compare': 'Сколько бы у тебя было, если бы регулярно покупал акции, крипту или золото',
                    'deposits-ukraine': 'Лучшие ставки банков и чистый доход после налога', 'ovdp': 'Сколько заработаешь на ОВГЗ в гривне, долларах или евро',
                    'millionaire': 'Сколько откладывать в месяц, чтобы собрать миллион', 'habits': 'Сколько собрал бы без трат на кофе или сигареты',
                    'inflation': 'Сколько теряют деньги без дела', 'dividends': 'Сколько принесут дивиденды и как они растут',
                    'average-price': 'Средняя цена при покупке частями', 'ath': 'Насколько монета сейчас ниже своего рекорда',
                    'converter': 'Перевести крипту, акции или золото в гривны и доллары', 'taxes': 'Сколько налога с крипты и акций в твоей стране',
                    'widgets': 'Живые цены и калькулятор для своего сайта', 'bonuses': 'Честные бонусы банков и бирж за регистрацию',
                    'ovdp/brokers': 'Сравнение банков и брокеров: комиссии, валюты, выпуски', 'me': 'Записывай свои ОВГЗ и депозиты, смотри доход и даты выплат'}}


TCTA = {'uk': ('Веди всі свої вкладення в одному місці', 'Додай свої ОВДП, депозити, акції, ETF, золото і крипту один раз, і щодня бачиш, скільки вже заробив і коли прийдуть гроші. Безкоштовно.',
                ('ОВДП', 'Депозити', 'Акції', 'ETF', 'Золото', 'Крипта'), 'Відкрити мій кабінет', 'Увійти через Google', 'щоб дані були на телефоні й комп’ютері'),
        'ru': ('Веди все свои вложения в одном месте', 'Добавь свои ОВГЗ, депозиты, акции, ETF, золото и крипту один раз, и каждый день видишь, сколько уже заработал и когда придут деньги. Бесплатно.',
               ('ОВГЗ', 'Депозиты', 'Акции', 'ETF', 'Золото', 'Крипта'), 'Открыть мой кабинет', 'Войти через Google', 'чтобы данные были на телефоне и компьютере'),
        'en': ('Track all your investments in one place', 'Add your stocks, ETFs, gold, crypto, bonds and deposits once and see every day how much you have earned. Free.',
               ('Stocks', 'ETF', 'Gold', 'Crypto', 'Bonds', 'Deposits'), 'Open my portfolio', 'Sign in with Google', 'to keep it on your phone and computer')}


def track_cta(lang):
    """Personal cabinet invite under the calculator (owner 2026-12-21: «мотивувати людей заводити лічні кабінети»)."""
    if lang not in TCTA:   # no English box on a Polish/German page (owner 2026-12-22): only where the text is written
        return ''
    t = TCTA[lang]
    chips = ''.join(f'<span>{esc(c)}</span>' for c in t[2])
    return (f'<section class="section tcta"><div class="tcta-t"><h2>{esc(t[0])}</h2><p>{esc(t[1])}</p><div class="tcta-c">{chips}</div></div>'
            f'<div class="tcta-b"><a class="btn" href="{url(lang, "me")}">{esc(t[3])}</a>'
            f'<button type="button" class="btn ghost" onclick="var b=document.getElementById(\'acctb\');if(b){{scrollTo({{top:0,behavior:\'smooth\'}});setTimeout(function(){{b.click()}},350)}}else location.href=\'{url(lang, "me")}\'">{esc(t[4])}</button>'
            f'<small>{esc(t[5])}</small></div></section>')


CALC_GROUPS = [('save', ('compound-interest', 'millionaire', 'habits', 'dividends', 'inflation')),
               ('uah', ('deposits-ukraine', 'ovdp', 'ovdp/brokers', 'bonuses', 'taxes')),
               ('mkt', ('compare', 'average-price', 'ath', 'converter', 'widgets'))]
CALC_GH = {'uk': {'save': 'Скільки я накопичу?', 'uah': 'Куди покласти гривні?', 'mkt': 'Акції та крипта', 'h': 'Усі калькулятори', 'here': 'ти тут'},
           'ru': {'save': 'Сколько я накоплю?', 'uah': 'Куда положить гривны?', 'mkt': 'Акции и крипта', 'h': 'Все калькуляторы', 'here': 'ты здесь'},
           'en': {'save': 'How much will I save?', 'uah': 'Where to keep cash?' if False else 'Bonds, deposits and taxes', 'mkt': 'Stocks and crypto', 'h': 'All calculators', 'here': 'you are here'},
           'es': {'save': '¿Cuánto ahorraré?', 'uah': 'Impuestos y bonos', 'mkt': 'Acciones y cripto', 'h': 'Todas las calculadoras', 'here': ''},
           'pt': {'save': 'Quanto vou juntar?', 'uah': 'Impostos e bónus', 'mkt': 'Ações e cripto', 'h': 'Todas as calculadoras', 'here': ''},
           'de': {'save': 'Wie viel spare ich an?', 'uah': 'Steuern und Boni', 'mkt': 'Aktien und Krypto', 'h': 'Alle Rechner', 'here': ''},
           'fr': {'save': 'Combien vais-je épargner ?', 'uah': 'Impôts et bonus', 'mkt': 'Actions et crypto', 'h': 'Tous les calculateurs', 'here': ''},
           'it': {'save': 'Quanto metterò da parte?', 'uah': 'Tasse e bonus', 'mkt': 'Azioni e cripto', 'h': 'Tutti i calcolatori', 'here': ''},
           'pl': {'save': 'Ile odłożę?', 'uah': 'Podatki i bonusy', 'mkt': 'Akcje i krypto', 'h': 'Wszystkie kalkulatory', 'here': ''},
           'tr': {'save': 'Ne kadar biriktiririm?', 'uah': 'Vergiler ve bonuslar', 'mkt': 'Hisseler ve kripto', 'h': 'Tüm hesaplayıcılar', 'here': ''},
           'nl': {'save': 'Hoeveel spaar ik?', 'uah': 'Belastingen en bonussen', 'mkt': 'Aandelen en crypto', 'h': 'Alle rekenhulpen', 'here': ''},
           'id': {'save': 'Berapa yang akan saya kumpulkan?', 'uah': 'Pajak dan bonus', 'mkt': 'Saham dan kripto', 'h': 'Semua kalkulator', 'here': ''},
           'vi': {'save': 'Tôi sẽ tích lũy được bao nhiêu?', 'uah': 'Thuế và tiền thưởng', 'mkt': 'Cổ phiếu và tiền mã hóa', 'h': 'Tất cả công cụ tính', 'here': ''},
           'th': {'save': 'ฉันจะเก็บเงินได้เท่าไร', 'uah': 'ภาษีและโบนัส', 'mkt': 'หุ้นและคริปโต', 'h': 'เครื่องคำนวณทั้งหมด', 'here': ''},
           'hi': {'save': 'मैं कितना बचाऊँगा?', 'uah': 'टैक्स और बोनस', 'mkt': 'शेयर और क्रिप्टो', 'h': 'सभी कैलकुलेटर', 'here': ''},
           'ja': {'save': 'いくら貯まる?', 'uah': '税金とボーナス', 'mkt': '株と暗号資産', 'h': 'すべての計算ツール', 'here': ''},
           'ko': {'save': '얼마나 모을 수 있을까?', 'uah': '세금과 보너스', 'mkt': '주식과 암호화폐', 'h': '모든 계산기', 'here': ''},
           'zh': {'save': '我能攒多少?', 'uah': '税务与奖励', 'mkt': '股票与加密货币', 'h': '全部计算器', 'here': ''},
           'ar': {'save': 'كم سأدّخر؟', 'uah': 'الضرائب والمكافآت', 'mkt': 'الأسهم والعملات المشفرة', 'h': 'كل الحاسبات', 'here': ''},
           'fil': {'save': 'Magkano ang maiipon ko?', 'uah': 'Buwis at bonus', 'mkt': 'Stocks at crypto', 'h': 'Lahat ng calculator', 'here': ''}}


def calc_groups(lang, cur=None, h2=True, extra=''):
    """All calculators in 3 groups by the visitor's question (owner 2026-12-21: «щоб було зрозуміліше»); the current page is highlighted.
    Same block on the hub and under every calculator."""
    g = CALC_GH.get(lang, CALC_GH['en'])
    d = CALC_DESC.get(lang, {})
    lab = {k: lb for k, _ic, lb in calc_hub_items(lang)}
    if lang in DEP:
        lab['deposits-ukraine'] = DEP[lang]['nav']
    if lang in OBT:
        lab['ovdp/brokers'] = OBT[lang]['nav']
    if lang in BON:
        lab['bonuses'] = BON[lang]['nav']
    cols = ''
    for gid, keys in CALC_GROUPS:
        rows = ''
        for k in keys:
            if k not in lab or not has_page(lang, k):
                continue
            on = k == cur
            rows += (f'<a class="clrow{" on" if on else ""}" href="{url(lang, k)}"{" aria-current=page" if on else ""}><b>{esc(_noemo(lab[k]))}</b>'
                     f'{f"<span>{esc(d[k])}</span>" if k in d else ""}<i>{"•" if on else "→"}</i></a>')
        if gid == 'uah':
            rows += extra
        if rows:
            cols += f'<div class="cgrp"><h3>{esc(g[gid])}</h3>{rows}</div>'
    return f'<section class="section cgroups">{f"<h2>{esc(g[chr(104)])}</h2>" if h2 else ""}<div class="cgcols">{cols}</div></section>'


def calc_list(lang, skip=()):
    """Tidy list «what else it calculates» (owner 2026-12-21): title + one line, two columns, no emoji."""
    d = CALC_DESC.get(lang, {})
    items = [(k, lb) for k, _ic, lb in calc_hub_items(lang) if k not in skip]
    if lang in ('uk', 'ru') and has_page(lang, 'deposits-ukraine') and 'deposits-ukraine' not in skip:
        items.insert(2, ('deposits-ukraine', DEP[lang]['nav']))
    return '<div class="clist">' + ''.join(f'<a class="clrow" href="{url(lang, k)}"><b>{esc(_noemo(lb))}</b>{f"<span>{esc(d[k])}</span>" if k in d else ""}<i>→</i></a>' for k, lb in items) + '</div>'


def calc_hub_page(lang, ver):
    nav, h1, lead = CH[lang]
    cards = ''.join(f'<a class="card hcard" href="{url(lang, k)}"><span>{ic}</span><b>{esc(lb)}</b></a>' for k, ic, lb in calc_hub_items(lang))
    body = f'<h1>{esc(h1)}</h1><p class="lead">{esc(lead)}</p>{calc_groups(lang, h2=False)}'   # owner 2026-12-21: 3 groups by question
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": h1,
          "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": lb, "url": SITE + url(lang, key)} for k, (key, _, lb) in enumerate(calc_hub_items(lang))]}
    return shell(lang, 'calculators', f'{h1} | {BRAND}', lead, body, {}, ver, [ld])


def xc_menu(lang):
    items = [('exchanges', EX[lang]['h1'].split(':')[0].split('：')[0].split('？')[0])]
    # owner 2026-11-20: the exchange ranking and derivatives lists are hidden from the menu until they look right
    # (pages stay reachable, noindex; exchange detail pages stay, linked from «where it trades»)
    return items


def nice(v):
    """Round to a friendly number (1, 2, 5 x 10^n)."""
    if v <= 0:
        return 0
    e = 10 ** math.floor(math.log10(v))
    return min((1, 2, 5, 10), key=lambda k: abs(k * e - v)) * e


def cagr(aid, years=10):
    a = A.get(aid)
    if not a or len(a['p']) < years * 12 + 1:
        return None
    return (a['p'][-1] / a['p'][-1 - years * 12]) ** (1 / years) - 1


GASSETS = [i for i in ('spy', 'qqq', 'gold') if cagr(i)]   # no Bitcoin: extrapolating its past 10-year return for decades would be misleading


def fv(p0, pmt, r, n_years):
    rm, n = (1 + r) ** (1 / 12) - 1, n_years * 12
    if abs(rm) < 1e-12:
        return p0 + pmt * n
    g = (1 + rm) ** n
    return p0 * g + pmt * (g - 1) / rm


def need_pmt(goal, p0, r, n_years):
    rm, n = (1 + r) ** (1 / 12) - 1, n_years * 12
    if abs(rm) < 1e-12:
        return max(0, (goal - p0) / n)
    g = (1 + rm) ** n
    return max(0, (goal - p0 * g) * rm / (g - 1))


def pct0(v):
    return f"{v * 100:.1f}%"


def rate_seg(lang, default='spy'):
    t = TT[lang]
    b = ''.join(f'<button data-r="{cagr(i):.4f}"{" class=on" if i == default else ""} data-a="{i}">{esc(nm(A[i], lang))} · {pct0(cagr(i))}</button>' for i in GASSETS)
    return (f'<div class="f">{t["g_ret"]}<div class="seg" id="gseg">{b}<button data-r="custom">{t["g_custom"]}</button></div></div>'
            f'<label class="f" id="gcw" hidden>%<div class="inp"><input id="gr" type="number" step="0.1" value="{cagr(default) * 100:.1f}"></div></label>')


def calc_page(lang, slug, ver):
    S, t, u = TR[lang], TT[lang], TR[lang]['ui']
    code, rate = hccy(lang)
    sym = CCY_SYM.get(code, code)
    inp = lambda i, lab, v: f'<label class="f">{lab}<div class="inp"><input id="{i}" type="number" min="0" step="any" value="{v:.0f}"><span class="muted">{sym}</span></div></label>'
    yrs = lambda v: f'<label class="f">{t["g_years"]}<div class="inp"><input id="gy" type="number" min="1" max="60" step="1" value="{v}"></div></label>'
    r0 = cagr('spy')
    cfg = dict(calc=dict(kind=slug, code=code, yr=t['yr'], names={i: nm(A[i], lang) for i in GASSETS}))
    if slug == 'millionaire':
        goal, p0, n = nice(1e6 * rate), 0, 20
        pmt = need_pmt(goal, p0, r0, n)
        sent = t['g_res'].format(goal=money(goal, code), n=n, yr=t['yr'], pmt=money(pmt, code), asset=nm(A['spy'], lang), r=pct0(r0))
        h1, d, cfg['calc']['res'] = t['g_h1'], t['g_d'], t['g_res']
        form = (f'<div class="hrow">{inp("gg", t["g_goal"], goal)}{yrs(n)}{inp("gp", t["g_have"], p0)}</div><div class="hrow">{rate_seg(lang)}</div>'
                f'<div class="hres"><div class="muted">{t["g_need"]}</div><div class="v good" id="gv">{money(pmt, code)}</div><p id="gsent">{esc(sent)}</p></div>')
    else:
        p0, pmt, n = nice(1000 * rate), nice(100 * rate), 20
        v = fv(p0, pmt, r0, n)
        inv = p0 + pmt * n * 12
        sent = t['c_res'].format(n=n, yr=t['yr'], fv=money(v, code), inv=money(inv, code), gain=money(v - inv, code))
        h1, d, cfg['calc']['res'] = t['c_h1'], t['c_d'], t['c_res']
        form = (f'<div class="hrow">{inp("gp", t["c_init"], p0)}{inp("gm", t["c_month"], pmt)}{yrs(n)}</div><div class="hrow">{rate_seg(lang)}</div>'
                f'<div class="hres"><div class="v good" id="gv">{money(v, code)}</div><p id="gsent">{esc(sent)}</p></div>')
    chart = (f'<div class="gbar" id="gbar"><i class="a" style="width:50%"></i><i class="b" style="width:50%"></i></div>'
             f'<div class="glg"><span><i class="a"></i>{t["g_inv"]}</span><span><i class="b"></i>{t["g_gain"]}</span></div>')
    other = 'compound-interest' if slug == 'millionaire' else 'millionaire'
    body = (f'<h1>{esc(h1)}</h1><p class="lead">{esc(d)}</p><div class="card hcalc" id="gcalc">{form}{chart}<p class="muted" style="font-size:13px">{t["g_note"]}</p></div>'
            f'<section class="section"><div class="hgrid"><a class="card hcard" href="{url(lang, other)}"><span>{"📈" if other == "compound-interest" else "🎯"}</span><b>{esc(t["c_h1"] if other == "compound-interest" else t["g_h1"])}</b></a>'
            f'<a class="card hcard" href="{url(lang, "habits")}"><span>☕</span><b>{esc(HB[lang]["h1"])}</b></a><a class="card hcard" href="{url(lang, "compare")}"><span>⇅</span><b>{esc(S["cmp_h1"])}</b></a></div></section>')
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": h1, "acceptedAnswer": {"@type": "Answer", "text": sent}}]}
    return shell(lang, slug, f'{h1} | {BRAND}', d, body, cfg, ver, [faq])


CPI_LANG = {'uk': 'UKR', 'en': 'USA', 'es': 'ESP', 'pt': 'BRA', 'de': 'DEU', 'fr': 'FRA', 'it': 'ITA', 'pl': 'POL', 'tr': 'TUR', 'nl': 'NLD',
            'ru': 'RUS', 'id': 'IDN', 'vi': 'VNM', 'th': 'THA', 'hi': 'IND', 'ja': 'JPN', 'ko': 'KOR', 'zh': 'CHN', 'ar': 'ARE', 'fil': 'PHL'}
CPI_CCY = {'USA': ('US', 'USD'), 'UKR': ('UA', 'UAH'), 'ESP': ('ES', 'EUR'), 'BRA': ('BR', 'BRL'), 'DEU': ('DE', 'EUR'), 'FRA': ('FR', 'EUR'),
           'ITA': ('IT', 'EUR'), 'POL': ('PL', 'PLN'), 'TUR': ('TR', 'TRY'), 'NLD': ('NL', 'EUR'), 'RUS': ('RU', 'RUB'), 'IDN': ('ID', 'IDR'),
           'VNM': ('VN', 'VND'), 'THA': ('TH', 'THB'), 'IND': ('IN', 'INR'), 'JPN': ('JP', 'JPY'), 'KOR': ('KR', 'KRW'), 'CHN': ('CN', 'CNY'),
           'ARE': ('AE', 'AED'), 'PHL': ('PH', 'PHP'), 'GBR': ('GB', 'GBP'), 'MEX': ('MX', 'MXN'), 'ARG': ('AR', 'ARS'), 'KAZ': ('KZ', 'KZT'),
           'CAN': ('CA', 'CAD'), 'AUS': ('AU', 'AUD')}


def infl(c, y0, amt):
    d = CPI['c'].get(c, {})
    if not d:
        return None
    last = max(int(y) for y in d)
    f = 1.0
    for y in range(y0 + 1, last + 1):
        f *= 1 + d.get(str(y), 0) / 100
    return dict(now=amt * f, f=f, last=last)


def inflation_page(lang, ver):
    t = TT[lang]
    c = CPI_LANG.get(lang, 'USA')
    c = c if c in CPI['c'] else 'USA' if 'USA' in CPI['c'] else next(k for k in CPI['c'] if k in CPI_CCY)
    code = CPI_CCY[c][1]
    rate = 1.0 if code == 'USD' else FX.get('rates', {}).get(code, 1.0)
    amt = 100 if rate < 100 else 10000 if rate < 5000 else 100000
    y0 = 2010
    r = infl(c, y0, amt)
    sent = t['i_res'].format(amt=money(amt, code), y0=y0, now=money(r['now'], code), pct=pct0(r['f'] - 1), lost=pct0(1 - 1 / r['f']))
    opts = ''.join(f'<option value="{k}"{" selected" if k == c else ""} data-cc="{CPI_CCY[k][0]}" data-ccy="{CPI_CCY[k][1]}">{CPI_CCY[k][1]} · {k}</option>' for k in CPI['c'] if k in CPI_CCY)
    years = ''.join(f'<option{" selected" if y == y0 else ""}>{y}</option>' for y in range(r['last'] - 1, 1969, -1))
    body = (f'<h1>{esc(t["i_h1"])}</h1><p class="lead">{esc(t["i_d"])}</p><div class="card hcalc" id="icalc">'
            f'<div class="hrow"><label class="f">{t["i_country"]}<div class="inp"><select id="ic">{opts}</select></div></label>'
            f'<label class="f">{t["i_amount"]}<div class="inp"><input id="ia" type="number" min="0" step="any" value="{amt}"><span class="muted" id="isym">{CCY_SYM.get(code, code)}</span></div></label>'
            f'<label class="f">{t["i_year"]}<div class="inp"><select id="iy">{years}</select></div></label></div>'
            f'<div class="hres"><div class="v bad" id="iv">{money(r["now"], code)}</div><p id="is">{esc(sent)}</p></div>'
            f'<p class="muted" style="font-size:13px" id="isrc">{t["i_src"].format(y=r["last"])}</p></div>'
            f'<section class="section"><div class="hgrid"><a class="card hcard" href="{url(lang, "compound-interest")}"><span>📈</span><b>{esc(t["c_h1"])}</b></a>'
            f'<a class="card hcard" href="{url(lang, "millionaire")}"><span>🎯</span><b>{esc(t["g_h1"])}</b></a><a class="card hcard" href="{url(lang, "habits")}"><span>☕</span><b>{esc(HB[lang]["h1"])}</b></a></div></section>')
    cfg = dict(infl=dict(res=t['i_res'], src=t['i_src'], c={k: v for k, v in CPI['c'].items() if k in CPI_CCY}))
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": t['i_h1'], "acceptedAnswer": {"@type": "Answer", "text": sent}}]}
    return shell(lang, 'inflation', f'{t["i_h1"]} | {BRAND}', t['i_d'], body, cfg, ver, [faq])


_ATHV = {}


def ath_usd(aid):
    """Record price in USD for the tables' «to the record» column (same rule as /ath/: crypto = CoinGecko record when sane, others = rec_high)."""
    if aid not in _ATHV:
        a, v = A[aid], None
        if a['cat'] == 'crypto':
            if a.get('p') and ath_ok(a):
                v = a['ath']
        elif len(a.get('p') or []) >= 12:
            v = rec_high(aid)[0]
        _ATHV[aid] = v
    return _ATHV[aid]


def to_rec_td(aid, extra=''):
    v, pr = ath_usd(aid), (METRICS.get(aid) or {}).get('price')
    if not v or not pr:
        return f'<td class="num torec{extra}">—</td>'
    g = v / pr - 1
    return f'<td class="num torec{extra}">{"🏆" if g <= 0.005 else pct(g)}</td>'


def ath_ok(a):
    ath = a.get('ath')
    return bool(ath) and ath >= max(a['p']) * 0.8 and a.get('price', a['p'][-1]) <= ath * 1.05


def btc_crashes():
    a = A['btc']
    p, s0 = a['p'], ym2i(a['start'])
    out, peak_i, i = [], 0, 1
    while i < len(p):
        if p[i] >= p[peak_i]:
            peak_i = i
            i += 1
            continue
        # in a drawdown from peak_i: find bottom and recovery
        j, bot = i, i
        while j < len(p) and p[j] < p[peak_i]:
            if p[j] < p[bot]:
                bot = j
            j += 1
        dd = p[bot] / p[peak_i] - 1
        if dd <= -0.4:
            out.append(dict(peak=i2ym(s0 + peak_i), pp=p[peak_i], bot=i2ym(s0 + bot), bp=p[bot], dd=dd, rec=(j - peak_i) if j < len(p) else None))
        if j >= len(p):
            break
        peak_i, i = j, j + 1
    return out


def ath_card(lang, i, pr, rh, rd, kind=''):
    t = TT[lang]
    a = A[i]
    fill = max(2, min(100, pr / rh * 100))
    return (f'<a class="athc {kind}" href="{aurl(lang, i)}"><div class="athh">{icon(a, True)}<div><b>{esc(nm(a, lang))}</b><small class="muted">{esc(a["tk"])} · {t["a_from"]}</small></div></div>'
            f'<div class="athv bad">{pct(pr / rh - 1)}</div>'
            f'<div class="athbarx"><i style="width:{fill:.1f}%"></i><em>🏆</em></div>'
            f'<div class="athf"><span class="athb">{t["a_back"]} <b>{pct(rh / pr - 1)}</b></span><small class="muted">{t["a_ath"]} {price(rh)}{" · " + esc(rd) if rd else ""}</small></div></a>')


def ath_fallers(lang):
    """lead cards on /ath/ (owner 2026-12-02 v2: logos, record bar, glow): bitcoin + the large coin and the large company furthest below their record."""
    out = ''
    b = A.get('btc')
    if b and ath_ok(b) and 'btc' in METRICS:
        out += ath_card(lang, 'btc', METRICS['btc']['price'], b['ath'], b.get('athd') or '', 'btc')
    cr = [i for i in ORDERED if A[i]['cat'] == 'crypto' and not A[i].get('stable') and ath_ok(A[i]) and i != 'btc'][:50]
    st = sorted([i for i in A if A[i]['cat'] == 'stock' and _mc(i)], key=lambda i: -_mc(i))[:50]
    for grp in (cr, st):
        best = None
        for i in grp:
            pr = METRICS[i]['price'] if i in METRICS else None
            rh, rd = ((A[i]['ath'], A[i].get('athd') or '') if A[i]['cat'] == 'crypto' else rec_high(i))
            if pr and rh and pr < rh and (best is None or pr / rh < best[1]):
                best = (i, pr / rh, rh, rd, pr)
        if best:
            out += ath_card(lang, best[0], best[4], best[2], best[3], 'fall')
    return out


def ath_page(lang, ver):
    t, u = TT[lang], TR[lang]['ui']
    ids = [i for i in ORDERED if A[i]['cat'] == 'crypto' and A[i].get('rank') and ath_ok(A[i])]
    ids.sort(key=lambda i: A[i]['rank'])
    rows = ''
    for i in ids[:100]:
        a = A[i]
        pr = a.get('price', a['p'][-1])
        dd, back = pr / a['ath'] - 1, a['ath'] / pr - 1
        rows += (f'<tr><td class="rank">{a["rank"]}</td><td class="name"><a href="{aurl(lang, i)}">{icon(a)}<b>{esc(nm(a, lang))}</b> <span class="muted">{esc(a["tk"])}</span></a></td>'
                 f'<td class="mono" data-p="{i}">{price(pr)}</td><td class="mono {cls(dd)}"><b>{pct(dd)}</b></td><td class="mono hide-sm">{price(a["ath"])}</td>'
                 f'<td class="hide-sm">{esc(a.get("athd") or "")}</td><td class="mono good">{pct(back)}</td></tr>')
    table = (f'<div class="tw"><table class="mt"><thead><tr><th>#</th><th style="text-align:left">{u["name"]}</th><th>{u["price"]}</th><th>{t["a_from"]}</th>'
             f'<th class="hide-sm">{t["a_ath"]}</th><th class="hide-sm">{t["a_date"]}</th><th>{t["a_back"]}</th></tr></thead><tbody>{rows}</tbody></table></div>')
    cr = ''
    for c in reversed(btc_crashes()):
        cr += (f'<tr><td>{mlabel(c["peak"], lang)}</td><td class="mono">{price(c["pp"])}</td><td>{mlabel(c["bot"], lang)}</td><td class="mono">{price(c["bp"])}</td>'
               f'<td class="mono bad"><b>{pct(c["dd"])}</b></td><td>{(str(c["rec"]) + " " + t["h_mo"]) if c["rec"] else t["h_not"]}</td></tr>')
    hist = (f'<section class="card section"><h2>{t["h_hist"]}</h2><div class="tw"><table class="mt"><thead><tr><th style="text-align:left">{t["h_peak"]}</th><th></th>'
            f'<th style="text-align:left">{t["h_bottom"]}</th><th></th><th>{t["h_drop"]}</th><th>{t["h_rec"]}</th></tr></thead><tbody>{cr}</tbody></table></div>'
            f'<p class="muted" style="font-size:13px">{t["h_note"]}</p></section>')
    t2 = TT[lang]
    lead = (f'<div class="athlead">{ath_fallers(lang)}'
            f'<a class="athc halv" href="{url(lang, "bitcoin-halving")}"><div class="athh"><span class="hv">⏳</span><div><b>{t2["v_nav"]}</b><small class="muted">Bitcoin</small></div></div>'
            f'<div class="athv">⛏️ ×½</div><div class="athf"><span class="athb">{t2["v_next"]} →</span></div></a></div>')
    tabs = ''.join(f'<button type="button" data-k="{k}"{" class=on" if k == "crypto" else ""}>{esc(u[k])}</button>' for k in ('crypto', 'stock', 'etf', 'metal', 'all'))
    bar = (f'<div class="athbar"><div class="seg" id="athk">{tabs}</div><input id="athq" type="search" placeholder="{esc(u["filter"])}" autocomplete="off"></div>'
           f'<p class="muted" id="athn" data-nothing="{esc(u["nothing"])}" data-shown="{esc(u["shown"])}"></p>')
    ah1, ad = ATHX[lang][0], ATHX[lang][1].format(n=f'{len(ORDERED) - 3:,}'.replace(',', ' '))   # owner 2026-12-02: all assets, not only crypto
    # owner 2026-12-02: no Polymarket block on top — the biggest fallers instead (in the lead cards), Polymarket at the bottom
    # owner 2026-12-02: at the bottom the assets AT their record now (not the bitcoin-crashes table)
    near = []
    for i in A:
        if A[i]['cat'] not in ('crypto', 'stock', 'etf', 'metal') or i not in METRICS or A[i].get('stable'):
            continue
        pr = METRICS[i]['price']
        rh, rd = ((A[i].get('ath'), A[i].get('athd') or '') if A[i]['cat'] == 'crypto' and ath_ok(A[i]) else (None, '')) if A[i]['cat'] == 'crypto' else rec_high(i)
        if pr and rh and pr >= rh * 0.97:
            near.append((_mc(i) or 0, i, pr, max(rh, pr), rd))
    near.sort(reverse=True)
    nrows = ''.join(f'<tr><td class="name"><a href="{aurl(lang, i)}">{icon(A[i])}<b>{esc(nm(A[i], lang))}</b> <span class="muted">{esc(A[i]["tk"])}</span></a></td>'
                    f'<td class="mono" data-p="{i}">{price(pr)}</td><td class="mono hide-sm">{price(rh)}</td><td class="hide-sm">{esc(rd)}</td>'
                    f'<td class="mono {"good" if pr >= rh else ""}"><b>{"🏆" if pr >= rh else pct(pr / rh - 1)}</b></td></tr>' for _, i, pr, rh, rd in near[:25])
    hist = (f'<section class="card section"><h2>🏆 {esc(ATHN[lang][0])}</h2><p class="muted" style="font-size:13px">{esc(ATHN[lang][1])}</p>'
            f'<div class="tw"><table class="mt"><thead><tr><th style="text-align:left">{u["name"]}</th><th>{u["price"]}</th><th class="hide-sm">{t["a_ath"]}</th><th class="hide-sm">{t["a_date"]}</th><th>{t["a_from"]}</th></tr></thead>'
            f'<tbody>{nrows}</tbody></table></div></section>') if nrows else hist
    body = f'<h1>{esc(ah1)}</h1><p class="lead">{esc(ad)}</p>{lead}<section class="section" id="athx">{bar}{table}<div id="athp"></div></section>{hist}{poly_block(lang)}'
    body += calc_groups(lang, 'ath') + track_cta(lang)   # owner 2026-12-21: same bottom as every calculator
    return shell(lang, 'ath', f'{ah1} | {BRAND}', ad[:158], body, {}, ver)


HALVINGS = [(210000, '2012-11-28', 50, 25), (420000, '2016-07-09', 25, 12.5), (630000, '2020-05-11', 12.5, 6.25), (840000, '2024-04-20', 6.25, 3.125)]
NEXT_H = 1050000


def _dc(v, lang):
    """12.5 → 12,5 for languages with a decimal comma."""
    return f'{v:g}'.replace('.', NUMFMT.get(lang, NUMFMT['en'])[1])


def halving_page(lang, ver):
    import datetime as _dt
    t = TT[lang]
    base = _dt.datetime(2024, 4, 20, 0, 9, tzinfo=_dt.timezone.utc)
    upd = _dt.datetime.strptime(UPDATED, '%Y-%m-%d').replace(tzinfo=_dt.timezone.utc)
    h_now = 840000 + int((upd - base).total_seconds() / 600)
    est = upd + _dt.timedelta(seconds=(NEXT_H - h_now) * 600)
    b = A.get('btc')
    rows = ''
    for blk, dt, r0, r1 in HALVINGS:
        ym = dt[:7]
        p0 = p1 = None
        if b:
            s0 = ym2i(b['start'])
            k = ym2i(ym) - s0
            if 0 <= k < len(b['p']):
                p0 = b['p'][k]
                if k + 12 < len(b['p']):
                    p1 = b['p'][k + 12]
        rows += (f'<tr><td>{dt}</td><td class="mono">{_thn(f'{blk:,}', lang)}</td><td class="mono">{_dc(r0, lang)} → {_dc(r1, lang)}</td><td class="mono">{price(p0) if p0 else "—"}</td>'
                 f'<td class="mono">{price(p1) if p1 else "—"}</td><td class="mono {cls(p1 / p0 - 1) if p0 and p1 else ""}">{pct(p1 / p0 - 1) if p0 and p1 else "—"}</td></tr>')
    dhm = t['v_dhm'].split('|')
    body = (f'<h1>{esc(t["v_h1"])}</h1><p class="lead">{esc(t["v_d"])}</p>'
            f'<div class="card hv" id="hv" data-next="{NEXT_H}" data-h="{h_now}" data-u="{upd.isoformat()}"><div class="muted">{t["v_next"]} · #{_thn(f'{NEXT_H:,}', lang)}</div>'
            f'<div class="cd"><div><b id="hd">—</b><span>{dhm[0]}</span></div><div><b id="hh">—</b><span>{dhm[1]}</span></div><div><b id="hm">—</b><span>{dhm[2]}</span></div></div>'
            f'<div class="hvs"><span>{t["v_left"]}: <b id="hleft">{_thn(f'{NEXT_H - h_now:,}', lang)}</b></span><span>{t["v_est"]}: <b id="hest">{mlabel(est.strftime("%Y-%m"), lang, long=True)}</b></span>'
            f'<span>{t["v_reward"].format(a=_dc(3.125, lang), b=_dc(1.5625, lang))}</span></div><div class="gbar"><i class="a" id="hprog" style="width:{(h_now - 840000) / 2100:.1f}%"></i></div></div>'
            f'<section class="card section"><h2>{t["v_past"]}</h2><div class="tw"><table class="mt"><thead><tr><th style="text-align:left">{ {"uk": "Дата", "ru": "Дата"}.get(lang, "Date")}</th><th>#</th><th>BTC</th>'
            f'<th>{t["v_price"]}</th><th>{t["v_after"]}</th><th>%</th></tr></thead><tbody>{rows}</tbody></table></div><p class="muted" style="font-size:13px">{t["h_note"]}</p></section>'
            f'{poly_block(lang)}<section class="card section faq"><h2>{t["v_what"]}</h2><p>{esc(t["v_text"])}</p></section>'
            f'<section class="section"><div class="hgrid"><a class="card hcard" href="{url(lang, "ath")}"><span>📉</span><b>{esc(t["a_h1"])}</b></a>'
            f'<a class="card hcard" href="{aurl(lang, "btc")}"><span>₿</span><b>Bitcoin DCA</b></a></div></section>')
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": t['v_h1'], "acceptedAnswer": {"@type": "Answer", "text": f'{t["v_est"]}: {mlabel(est.strftime("%Y-%m"), lang, long=True)} (#{NEXT_H:,})'}},
        {"@type": "Question", "name": t['v_what'], "acceptedAnswer": {"@type": "Answer", "text": t['v_text']}}]}
    return shell(lang, 'bitcoin-halving', f'{t["v_h1"]} | {BRAND}', t['v_d'], body, {}, ver, [faq])


PARTNERS = {   # (name, /go/ id, tags, colour); real referral URLs are in api/_partners.js
    'cex': [('Binance', 'binance', 'Spot · Futures · Earn · P2P', '#F0B90B'),
            ('OKX', 'okx', 'Spot · Futures · Earn · Web3 wallet', '#000000'),
            ('Bybit', 'bybit', 'Spot · Futures · Copy trading · Gold', '#17181E'),
            ('Kraken', 'kraken', 'Spot · Stocks · Staking · US, UK & EU', '#7132F5'),
            ('Gate', 'gate', 'Spot · Futures · Altcoins', '#2354E6'),
            ('BingX', 'bingx', 'Spot · Futures · Copy trading', '#2A5BFF'),
            ('MEXC', 'mexc', 'Spot · Futures · New listings', '#1972E2'),
            ('KuCoin', 'kucoin', 'Spot · Futures · Trading bots · Earn', '#23AF91')],
    'dex': [('OKX Wallet', 'okx-wallet', 'Multichain wallet · DEX swaps', '#000000'),
            ('Hyperliquid', 'hyperliquid', 'On-chain perpetuals · Order book', '#0F3B36'),
            ('GMGN', 'gmgn', 'Memecoin trading · Wallet tracking', '#18C46B'),
            ('Telegram Wallet', 'tgwallet', 'Crypto inside Telegram · New users: up to $50 bonus in gold', '#2AABEE'),
            ('FG Wallet', 'fgwallet', 'USDT (TRC-20) wallet · No TRX needed for fees', '#1B7F5F')],
    'brk': [('Freedom24', 'freedom24', 'Stocks & ETFs · EU residents (CySEC) · Recurring investment plan', '#2E7D32')],
}
BRK_H = {'uk': 'Брокер для акцій і ETF', 'en': 'Broker for stocks and ETFs', 'es': 'Bróker para acciones y ETF', 'pt': 'Corretora para ações e ETFs',
         'de': 'Broker für Aktien und ETFs', 'fr': 'Courtier pour actions et ETF', 'it': 'Broker per azioni ed ETF', 'pl': 'Broker do akcji i ETF',
         'tr': 'Hisse ve ETF için aracı kurum', 'nl': 'Broker voor aandelen en ETF’s', 'ru': 'Брокер для акций и ETF', 'id': 'Broker untuk saham dan ETF',
         'vi': 'Môi giới cổ phiếu và ETF', 'th': 'โบรกเกอร์หุ้นและ ETF', 'hi': 'शेयर और ETF के लिए ब्रोकर', 'ja': '株式・ETFの証券会社',
         'ko': '주식·ETF 증권사', 'zh': '股票和 ETF 券商', 'ar': 'وسيط للأسهم وصناديق ETF', 'fil': 'Broker para sa stocks at ETF'}
POLY = '/go/polymarket'
XDOM = {'binance': 'binance.com', 'okx': 'okx.com', 'kucoin': 'kucoin.com', 'bybit': 'bybit.com', 'gate': 'gate.com', 'bingx': 'bingx.com', 'mexc': 'mexc.com', 'okx-wallet': 'okx.com',
        'hyperliquid': 'hyperliquid.xyz', 'gmgn': 'gmgn.ai', 'freedom24': 'freedom24.com', 'kraken': 'kraken.com', 'fgwallet': 'fgwallet.io', 'tgwallet': 'wallet.tg'}


def xlogo(u, n, c, cls_='xl'):
    d = XDOM.get(u)
    img = (f'<img src="https://www.google.com/s2/favicons?domain={d}&sz=64" alt="" width="28" height="28" loading="lazy" '
           f'onerror="this.remove()">' if d else '')
    return f'<span class="{cls_} xlogo" style="background:{c}">{n[0]}{img}</span>'


def poly_block(lang, q='crypto'):
    e = EX[lang]
    return (f'<section class="card section pm" data-tag="{q}" hidden><div class="charthead"><h2>🔮 {e["pm_h"]}</h2>'
            f'<a class="calc" href="{POLY}?from=pm-block&l={lang}" target="_blank" rel="sponsored nofollow noopener">{e["pm_go"]} →</a></div>'
            f'<p class="muted" style="margin:0 0 10px">{e["pm_d"]}</p><div class="pml"></div><p class="muted" style="font-size:12px;margin:8px 0 0">{e["pm_note"]}</p></section>')


def exchanges_page(lang, ver):
    e = EX[lang]
    def cards(k):
        return ''.join(f'<a class="card xcard" href="/go/{u}?from=exchanges&l={lang}" target="_blank" rel="sponsored nofollow noopener">{xlogo(u, n, c)}'
                       f'<div><b>{n}</b><small>{t}</small></div><span class="btn">{e["go"]}</span></a>' for n, u, t, c in PARTNERS[k])
    x = EXT[lang]
    FEES = {'binance': ('0.10% / 0.10%', 'Auto-Invest'), 'okx': ('0.08% / 0.10%', 'Recurring Buy'), 'bybit': ('0.10% / 0.10%', 'Auto-Invest'), 'kraken': ('0.40% / 0.80%', 'Recurring Buy (1%)'), 'gate': ('0.10–0.20%', 'Auto-Invest'),
            'bingx': ('0.10% / 0.10%', 'Recurring Buy'), 'mexc': ('0% / 0.05%', 'Spot DCA'), 'kucoin': ('0.10% / 0.10%', 'Auto-Invest')}
    trows = ''.join(f'<tr><td class="l">{xlogo(u, n, c, "xl sm")}<b>{n}</b></td><td class="num">{FEES[u][0]}</td>'
                    f'<td>✓ {FEES[u][1]}</td><td class="hide-sm muted">{t}</td>'
                    f'<td><a class="btn" href="/go/{u}?from=exchanges-table&l={lang}" target="_blank" rel="sponsored nofollow noopener">{e["go"]}</a></td></tr>'
                    for n, u, t, c in PARTNERS['cex'] if u in FEES)
    table = (f'<div class="tw"><table class="mt xt"><thead><tr><th class="l"></th><th>{esc(x["fee"])}</th><th>{esc(x["dca"])}</th><th class="hide-sm">{esc(x["feat"])}</th><th></th></tr></thead>'
             f'<tbody>{trows}</tbody></table></div><p class="muted" style="font-size:13px">{esc(x["note2"])} {esc(x["src"])}.</p>')
    body = (f'<h1>{esc(e["h1"])}</h1><p class="lead">{esc(e["d"])}</p>'
            f'<section class="section card"><h2>{e["cex"]}</h2>{table}</section>'
            f'<section class="section"><h2>{esc(BRK_H[lang])}</h2><div class="xgrid">{cards("brk")}</div></section>'
            f'<section class="section"><h2>{e["dex"]}</h2><div class="xgrid">{cards("dex")}</div></section>'
            f'<p class="muted" style="font-size:13px">{e["note"]}</p>{poly_block(lang)}')
    return shell(lang, 'exchanges', f'{e["h1"]} | {BRAND}', e['d'], body, {}, ver)


NEWS_TAGS = ['movers', 'bitcoin', 'ethereum', 'etf', 'regulation', 'defi', 'stablecoins', 'solana', 'xrp', 'markets', 'hacks', 'ai']


def news_tl(lang):
    return dict(zip(NEWS_TAGS, [HOT[lang][0]] + NW[lang]['tags'].split('|') + [AIS[lang]['nav']]))


def _alist(m):
    v = m.get('assets', [])
    return [x.strip() for x in (v if isinstance(v, list) else str(v).split(','))]


def hot_items(lang, aid):
    """News about this asset: it must be the story's main asset (first in `assets`), not a benchmark mentioned in passing."""
    return [(k, m) for k, m in news_items(lang) if _alist(m)[:1] == [aid]][:20]


def hot_block(lang, aid):
    items = hot_items(lang, aid)[:1]
    if not items:
        return ''
    tl = news_tl(lang)
    return (f'<section class="section hot"><h2>{esc(HOT[lang][1].format(name=nm(A[aid], lang)))}</h2><div class="card nlist own">'
            + ''.join(news_row(lang, k, m, tl) for k, m in items) + '</div></section>')


def hot_more(lang, aid):
    # 2026-12-23: the top «What's happening» box (hot_block) is gone, so this list starts with the newest brief (was [1:], hid it)
    items = hot_items(lang, aid)
    if not items:
        return ''
    tl = news_tl(lang)
    return (f'<section class="section hotmore"><h2>{esc(NW[lang]["own"])} · {esc(A[aid]["tk"])}</h2><div class="card nlist own nscroll">'
            + ''.join(news_row(lang, k, m, tl) for k, m in items) + '</div></section>')


def own_news_rows(lang, aid):
    """Our own briefs about the asset, shown on top of the external headlines (one news block instead of two)."""
    items = hot_items(lang, aid)[1:4]
    if not items:
        return ''
    tl = news_tl(lang)
    return '<div class="nlist own nmerge">' + ''.join(news_row(lang, k, m, tl) for k, m in items) + '</div>'


def news_items(lang):
    # owner 2026-12-16 («новини не виходять»): an updated brief rises to the top by its update time, not by its first date
    return sorted(NEWS.get(lang, {}).items(), key=lambda kv: max(str(kv[1].get('date', '')), str(kv[1].get('updated') or '')), reverse=True)


def news_row(lang, slug, m, tl, thumb=False):
    tags = ''.join(f' <i class="badge">{esc(tl.get(t, t))}</i>' for t in (x.strip() for x in m.get('tags', '').split(',')) if t)
    g = ' '.join(x.strip() for x in m.get('tags', '').split(',') if x.strip())
    cv = cover('news', lang, slug) if thumb else None
    return (f'<a class="nrow{" nth" if cv else ""}" data-g="{esc(g)}" href="{url(lang, "news/" + slug)}">'
            + (f'<img class="nthumb" src="{cv}" alt="" width="160" height="84" loading="lazy">' if cv else '') +
            f'<span class="ntx"><b>{esc(m.get("title", ""))}</b>'
            f'<span class="muted">WhatIfStack · <time data-t="{esc(m.get("date", ""))}">{esc(m.get("date", "")[:16])}</time>{tags}</span></span></a>')


def track_block(lang, ids):
    return whale_for(lang, ids) + _track_block(lang, ids) + xoffer_ph(lang)


GFAV_LANG = {'zh': 'zh-CN', 'fil': 'tl'}


def gfav(lang, cls=''):
    """Google «Add to favorites» (Preferred Sources) button (owner 2026-12-13: «as many places as possible»): footer of every page, asset About card, «Track it» block. Google translates the label; app.js loads the script lazily."""
    return f'<div class="gfav {cls}" google-favorites-btn data-lang="{GFAV_LANG.get(lang, lang)}"></div>'


def _track_block(lang, ids):
    """«Track it on WhatIfStack» under news and articles: star + add-to-portfolio per asset, links to the watchlist, portfolio and Telegram (owner 2026-11-20)."""
    k, q = TRK[lang], PF2[lang]
    ids = [i for i in dict.fromkeys(ids or []) if i in A][:4]
    rows = ''.join(f'<div class="trow">{icon(A[i])}<a href="{aurl(lang, i)}"><b>{esc(nm(A[i], lang))}</b> <span class="muted">{esc(A[i]["tk"])}</span></a>'
                   f'<span class="trbtn"><button class="star" type="button" data-s="{i}" title="{esc(k["wl"])}" aria-label="{esc(k["wl"])}">☆</button>'
                   f'<a class="btn ghost sm" href="{url(lang, "me")}?add={i}">＋ {esc(k["pf"])}</a></span></div>' for i in ids)
    return (f'<section class="card trk"><h2>{esc(k["h"])}</h2><p class="muted">{esc(k["d"])}</p>{rows}'
            f'<div class="trkb"><a class="btn" href="{url(lang, "watchlist")}">★ {esc(q["wl"])}</a><a class="btn ghost" href="{url(lang, "me")}">{esc(q["nav_pf"])}</a>'
            f'<a class="btn ghost" href="https://t.me/WhatIfStack" target="_blank" rel="noopener">{esc(k["tg"])}</a></div>'
            # owner 2026-12-13: Google «Add to favorites» (Preferred Sources) button, Google translates it itself; script loaded lazily by app.js
            f'{gfav(lang)}</section>')


NEWS_HERO = {'uk': ('Новини ринків: лише гарячі й корисні теми',
                     'Крипта, акції й золото, розкладені по темах. Тільки те, що рухає ціни і що варто знати сьогодні, з цифрами та джерелами.')}


def news_page(lang, ver):
    n = NW[lang]
    tl = news_tl(lang)
    chips = f'<button class="on" data-t="">{esc(n["n_all"])}</button>' + ''.join(f'<button data-t="{k}">{esc(v)}</button>' for k, v in tl.items())
    # owner 2026-11-23: 10 news a page with a numbered pager (like the stock tables); other outlets' headlines removed
    own = news_items(lang)[:150]
    own_html = (f'<section class="section"><h2>{esc(n["own"])}</h2><div class="card nlist own" data-per="10">' + ''.join(news_row(lang, k, m, tl, True) for k, m in own) + '</div></section>') if own else ''
    h1, lead = NEWS_HERO.get(lang, (n['n_h1'], n['n_d']))   # owner 2026-12-21: own visible H1/lead; <title> and meta description stay as before
    body = (f'<h1>{esc(h1)}</h1><p class="lead">{esc(lead)}</p><div class="seg nchips" id="ntags">{chips}</div>{own_html}{track_block(lang, [])}'
            f'{poly_block(lang)}')
    cfg = dict(news=dict(tags=tl))
    return shell(lang, 'news', f'{n["n_h1"]} | {BRAND}', n['n_d'], body, cfg, ver)


def news_article(lang, slug, ver):
    S, n = TR[lang], NW[lang]
    m = NEWS[lang][slug]
    tl = news_tl(lang)
    title, desc = m.get('title', ''), m.get('description', '')
    tags = ''.join(f'<span class="badge">{esc(tl.get(t, t))}</span> ' for t in (x.strip() for x in m.get('tags', '').split(',')) if t)
    cards = ''.join(sc_block('card', [i], lang) for i in m['assets'][:3])
    rel = [(k, x) for k, x in news_items(lang) if k != slug][:6]
    rel_html = ''.join(news_row(lang, k, x, tl) for k, x in rel)
    w = S['w']
    about = url(lang if lang in ABOUT else 'en', 'about')
    cv = cover('news', lang, slug)
    body = (f'<nav class="crumbs"><a href="{url(lang, "news")}">{n["n_nav"]}</a></nav><article class="art"><h1>{esc(title)}</h1>'
            f'<div class="muted byline"><time data-t="{esc(m.get("date", ""))}">{esc(m.get("date", ""))}</time> · {tags}</div>'
            + read_time(lang, m['body'])
            + (f'<img class="cover" src="{cv}" alt="" width="1200" height="630">' if cv else '') +
            f'<p class="lead">{esc(desc)}</p><div class="postcards">{cards}</div><div class="artbody">{fold_sources(md(m["body"], lang), lang)}</div>{track_block(lang, m["assets"])}{nl_block(lang, 'news')}{ed_line(lang)}</article>'
            f'{poll_block(lang)}'
            + (f'<section class="section"><h2>{esc(n["own"])}</h2><div class="card nlist own">{rel_html}</div></section>' if rel else ''))
    d = m.get('date', '').replace(' ', 'T')
    jsonld = [{"@context": "https://schema.org", "@type": "NewsArticle", "headline": title, "description": desc, "inLanguage": S['loc'],
               "datePublished": d, "dateModified": d, "mainEntityOfPage": SITE + url(lang, 'news/' + slug), "image": [SITE + (cv or '/assets/og.jpg')],
               "author": {"@type": "Organization", "name": "WhatIfStack Research", "url": SITE + about}, "editor": author_ld(lang),
               "publisher": {"@type": "Organization", "name": BRAND, "logo": {"@type": "ImageObject", "url": SITE + '/assets/icon-512.png'}}}]
    return shell(lang, 'news/' + slug, f'{title} | {BRAND}', desc, body, {'_og': cv} if cv else {}, ver, jsonld)


ABOUT = {
 'en': ('About WhatIfStack and our methodology', [
   ('Who we are', 'WhatIfStack is an independent markets site for ordinary investors. We show in plain language what regular (DCA) investing in crypto, stocks, ETFs and gold would have returned, with real prices, in 20 languages.'),
   ('Where the data comes from', 'Crypto prices: Binance public market data and CoinGecko (names, logos, market cap, all-time highs). Stocks, ETFs and metals: Yahoo Finance. Fear & Greed index: alternative.me. Exchange rates: open.er-api.com. Inflation: World Bank consumer price data. Prediction odds: Polymarket. Prices update daily, live crypto prices stream from Binance.'),
   ('How we calculate', 'DCA results use monthly closing prices: each month we buy the daily amount times the number of days in that month at the month’s close. Stock and ETF prices are adjusted for splits and include reinvested dividends. Fees and taxes are not included. Historical returns do not guarantee future results.'),
   ('How our articles are made', 'Articles are written by the WhatIfStack Research team with the help of AI tools. Every news fact is taken from the sources linked at the end of the article; numbers come from our own data and update automatically. We do not give buy or sell recommendations.'),
   ('Partner links', 'Some links to exchanges and services are partner (referral) links: we may earn a commission when you sign up, at no extra cost to you. This never changes the data or the rankings.')]),
 'uk': ('Про WhatIfStack і методологію', [
   ('Хто ми', 'WhatIfStack — незалежний сайт про ринки для звичайних інвесторів. Ми простою мовою показуємо, що дали б регулярні (DCA) інвестиції в крипту, акції, ETF і золото, на реальних цінах і 20 мовами.'),
   ('Звідки дані', 'Ціни крипти: публічні дані Binance і CoinGecko (назви, логотипи, капіталізація, історичні максимуми). Акції, ETF і метали: Yahoo Finance. Індекс страху й жадібності: alternative.me. Курси валют: open.er-api.com. Інфляція: дані Світового банку про споживчі ціни. Ймовірності прогнозів: Polymarket. Ціни оновлюються щодня, живі ціни крипти — з Binance.'),
   ('Як ми рахуємо', 'Результати DCA рахуються за місячними цінами закриття: щомісяця купуємо денну суму, помножену на кількість днів місяця, за ціною закриття місяця. Ціни акцій і ETF скориговані на спліти й враховують реінвестовані дивіденди. Комісії й податки не враховуються. Минулі результати не гарантують майбутніх.'),
   ('Як створюються статті', 'Статті пише команда WhatIfStack Research за допомогою інструментів штучного інтелекту. Кожен факт із новин взято з джерел, посилання на які є в кінці статті; цифри — з наших власних даних і оновлюються автоматично. Ми не даємо порад купувати чи продавати.'),
   ('Партнерські посилання', 'Частина посилань на біржі й сервіси — партнерські (реферальні): ми можемо отримати комісію, якщо ти зареєструєшся, для тебе це нічого не коштує. Це ніколи не впливає на дані чи рейтинги.')]),
}


def author_page(lang, ver):
    l = lang if lang in AUTHOR['bio'] else 'en'
    nm, role = AUTHOR['name'][l], AUTHOR['role'][l]
    photo = AUTHOR.get('photo') or '/assets/author/aleksdu.jpg'
    photo = photo if os.path.exists(os.path.join(ROOT, 'src', photo.replace('/assets/', '', 1))) else ''
    av = (f'<img class="auph" src="{photo}" alt="{esc(nm)}" width="132" height="132">' if photo
          else f'<span class="auph aui">{"".join(w[0] for w in nm.split()[:2])}</span>')
    links = author_social(lang) or ('<p class="chips">' + ''.join(f'<a class="chip" href="{u}" target="_blank" rel="me noopener">{esc(t)} ↗</a>' for t, u in AUTHOR['links']) + '</p>')
    body = (f'<article class="art"><div class="auhead">{av}<div><h1>{esc(nm)} ({AUTHOR["nick"]})</h1><p class="muted">{esc(role)}</p></div></div>'
            f'<div class="artbody">' + ''.join(f'<p>{esc(x)}</p>' for x in AUTHOR['bio'][l][:3]) + links + ''.join(f'<p>{esc(x)}</p>' for x in AUTHOR['bio'][l][3:]) +
            f'<p><a href="{url(lang if lang in ABOUT else "en", "about")}">{esc(ABOUT[lang if lang in ABOUT else "en"][0])} →</a> · <a href="{pol_url(lang)}">{esc(ACT[lang]["pol"])} →</a></p></div></article>')
    per = dict(author_ld(lang), **{"@context": "https://schema.org", "description": AUTHOR['bio'][l][0], "worksFor": {"@type": "Organization", "name": BRAND, "url": SITE + '/'}})
    if photo:
        per['image'] = SITE + photo
    pp = {"@context": "https://schema.org", "@type": "ProfilePage", "mainEntity": per}
    return shell(lang, 'author/' + AUTHOR['id'], f'{nm} ({AUTHOR["nick"]}) — {role} | {BRAND}', AUTHOR['bio'][l][0][:158], body, {}, ver, [pp])


def about_page(lang, ver):
    h1, secs = ABOUT[lang]
    l_ = lang if lang in AUTHOR['bio'] else 'en'
    fnd = f'<h2>{esc({"uk": "Хто стоїть за сайтом", "ru": "Кто стоит за сайтом"}.get(l_, "Who is behind the site"))}</h2><p>{esc(AUTHOR["bio"][l_][0])} <a href="{author_url(lang)}" rel="author">→</a></p>'
    body = f'<article class="art"><h1>{esc(h1)}</h1><div class="artbody">' + ''.join(f'<h2>{esc(h)}</h2><p>{esc(t)}</p>' for h, t in secs[:1]) + fnd + ''.join(f'<h2>{esc(h)}</h2><p>{esc(t)}</p>' for h, t in secs[1:]) + f'<p><a href="{pol_url(lang)}">{esc(ACT[lang]["pol"])} →</a></p><p class="muted" style="font-size:13px">Flags: <a href="https://github.com/jdecked/twemoji" rel="nofollow noopener" target="_blank">Twemoji</a> (CC-BY 4.0)</p></div></article>'
    org = {"@context": "https://schema.org", "@type": "Organization", "name": BRAND, "url": SITE + '/', "logo": SITE + '/assets/icon-512.png', "sameAs": [u for _, u in SOCIAL]}
    return shell(lang, 'about', f'{h1} | {BRAND}', secs[0][1], body, {}, ver, [org])


AI_STOCKS = [i for i in ('nvda', 'msft', 'goog', 'meta', 'amzn', 'avgo', 'tsm', 'amd', 'orcl', 'pltr', 'mu', 'anet', 'smci', 'dell', 'crwv', 'smh', 'soxx') if i in A]
AI_CRYPTO = [i for i in ('tao', 'near', 'render', 'fet', 'wld', 'icp', 'virtual', 'grt', 'ar', 'arkm', 'theta', 'io', 'kaito') if i in A]
AI_BASKET_S = [i for i in ('nvda', 'msft', 'goog', 'meta', 'avgo', 'tsm', 'amd') if i in A]
AI_BASKET_C = [i for i in ('near', 'fet', 'render', 'icp', 'grt', 'ar') if i in A]


def basket(ids, years, daily=AMOUNT):
    st = END_I - years * 12
    ok = [i for i in ids if ym2i(A[i]['start']) <= st]
    if not ok:
        return None
    rs = [simulate(i, st, daily / len(ok)) for i in ok]
    inv, val = sum(r['inv'] for r in rs), sum(r['val'] for r in rs)
    return dict(inv=inv, val=val, roi=val / inv - 1, ids=ok)


def ai_page(lang, ver):
    S, t = TR[lang], AIS[lang]
    yl = {1: S['p1'], 3: S['p3'], 5: S['p5']}
    cards, sents = '', []
    for key, ids, y in (('basket_s', AI_BASKET_S, 5), ('basket_c', AI_BASKET_C, 3)):
        b = basket(ids, y)
        if not b:
            continue
        spy = simulate('spy', END_I - y * 12)
        names = ', '.join(A[i]['tk'] for i in b['ids'])
        sent = t['res'].format(names=names, y=yl[y], inv=usd(b['inv']), val=usd(b['val']), roi=pct(b['roi']), spy=f'{usd(spy["val"])} ({pct(spy["roi"])})')
        sents.append(sent)
        cards += (f'<div class="card bk"><div class="k">{esc(t[key])} · {esc(yl[y])}</div><div class="v {cls(b["roi"])}">{pct(b["roi"])}</div>'
                  f'<div class="s">{esc(sent)}</div></div>')
    for aid in ('nvda', 'tao'):
        if aid in A:
            cards += hl_card(lang, aid, nm(A[aid], lang), 'r5' if METRICS[aid]['r5'] is not None else 'r1', S['sub5'] if METRICS[aid]['r5'] is not None else S['sub1'])
    tl = dict(zip(NEWS_TAGS, NW[lang]['tags'].split('|') + [t['nav']]))
    news = [(k, m) for k, m in news_items(lang) if 'ai' in [x.strip() for x in m.get('tags', '').split(',')]][:8]
    news_html = (f'<section class="section"><h2>{esc(t["news"])}</h2><div class="card nlist own">' + ''.join(news_row(lang, k, m, tl) for k, m in news) + '</div></section>') if news else ''
    bl = lang if lang in BLOG_LANGS else 'en'
    posts = sorted([(k, m) for k, m in POSTS.get(bl, {}).items() if m.get('category') == 'ai'], key=lambda kv: kv[1].get('date', ''), reverse=True)[:8]
    posts_html = (f'<section class="section"><h2>{esc(t["posts"])}</h2><div class="posts">' + ''.join(
        f'<a class="card post" href="{url(bl, "blog/" + k)}"><div class="muted">{esc(m.get("date", ""))}</div><h3>{esc(post_meta_title(m, bl))}</h3></a>' for k, m in posts) + '</div></section>') if posts else ''
    body = (f'<h1>{esc(t["h1"])}</h1><p class="lead">{esc(t["d"])}</p><div class="hl">{cards}</div>'
            f'<section class="section">{table_block(lang, AI_STOCKS, t["stocks"], interactive=False)}</section>'
            f'<section class="section">{table_block(lang, AI_CRYPTO, t["crypto"], interactive=False)}</section>{news_html}{posts_html}{poll_block(lang)}{poly_block(lang)}')
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": t['h1'], "acceptedAnswer": {"@type": "Answer", "text": ' '.join(sents)}}]}
    return shell(lang, 'ai', f'{t["h1"]} | {BRAND}', t['d'], body, {}, ver, [faq])



# /ai/connect/ — WhatIfStack inside Claude and ChatGPT (owner 2026-12-19: «і на сайті, і заявки в ШІ»): the MCP connector at
# /mcp/ (api/mcp.js), how to add it, what it can do, ready questions that open in Claude / ChatGPT. uk, en, ru.
MCP_URL = SITE + '/mcp/'
CONN = {
    'uk': dict(nav='WhatIfStack у Claude і ChatGPT', h1='WhatIfStack у Claude і ChatGPT',
               d='Підключіть WhatIfStack до свого ШІ-помічника: Claude чи ChatGPT відповідатимуть на питання про ринки нашими живими цифрами — ціни, «що було б, якби», порівняння, аналізи, ОВДП і депозити. Безкоштовно, без реєстрації.',
               url='Адреса конектора', copy='Копіювати', copied='Скопійовано',
               claude='Як додати в Claude', claude_s=['Відкрийте Claude → «Налаштування» → «Конектори».', 'Натисніть «Додати власний конектор» (Add custom connector).', 'Назва — WhatIfStack, адреса — ця, що вище. Збережіть.', 'У новому чаті увімкніть WhatIfStack у меню інструментів і питайте.'],
               claude_n='Найпростіше підключити з каталогу Claude кнопкою вище. Вручну власні конектори додаються на платних планах Claude.',
               gpt='Як додати в ChatGPT', gpt_s=['Відкрийте chatgpt.com → «Плагіни» (або «Налаштування» → «Застосунки» → «Додаткові» → увімкніть режим розробника).', 'Натисніть «+» → «Додати власний MCP-сервер» (Add custom MCP server).', 'Назва — WhatIfStack, адреса — ця, що вище, без авторизації.', 'У чаті оберіть WhatIfStack в інструментах або напишіть @WhatIfStack.'],
               gpt_n='Власні MCP-сервери в ChatGPT доступні на платних планах; назви пунктів меню можуть трохи відрізнятися.',
               can='Що вміє WhatIfStack у чаті', tools=['Ціна зараз: криптовалюти, акції 49 ринків, ETF, золото', '«Що було б, якби»: разова сума або щомісяця з будь-якої дати', 'Порівняння двох активів за роки', 'Наші аналізи компаній і монет простою мовою', 'Настрій ринку: індекс страху і жадібності', 'Україна: ОВДП, найкращі депозити, податки з інвестицій'],
               try_h='Спробуйте запитати', qs=['Що було б, якби я з 2022 року щомісяця вкладав $100 у золото? Скористайся WhatIfStack.', 'Порівняй золото і S&P 500 за 5 років за даними WhatIfStack.', 'Яка зараз дохідність ОВДП і де найвищі депозити в Україні? Дані WhatIfStack.', 'Поясни простими словами аналіз Apple від WhatIfStack.'],
               open_c='Відкрити в Claude', open_g='Відкрити в ChatGPT',
               priv='Конектор лише читає публічні дані сайту: він нічого не купує, не просить входу й не зберігає ваших питань. Відповіді — не інвестиційна порада.'),
    'en': dict(nav='WhatIfStack in Claude and ChatGPT', h1='WhatIfStack in Claude and ChatGPT',
               d='Connect WhatIfStack to your AI assistant: Claude or ChatGPT will answer market questions with our live numbers — prices, «what if», comparisons, analyses. Free, no sign-up.',
               url='Connector URL', copy='Copy', copied='Copied',
               claude='Add it to Claude', claude_s=['Open Claude → Settings → Connectors.', 'Click «Add custom connector».', 'Name: WhatIfStack, URL: the one above. Save.', 'In a new chat turn WhatIfStack on in the tools menu and ask away.'],
               claude_n='The easiest way is the Claude directory button above. Adding a custom connector by hand works on paid Claude plans.',
               gpt='Add it to ChatGPT', gpt_s=['Open chatgpt.com → Plugins (or Settings → Apps → Advanced → turn on developer mode).', 'Click «+» → «Add custom MCP server».', 'Name: WhatIfStack, URL: the one above, no authentication.', 'In a chat pick WhatIfStack in the tools or type @WhatIfStack.'],
               gpt_n='Custom MCP servers in ChatGPT need a paid plan; menu names may differ slightly.',
               can='What WhatIfStack can do in your chat', tools=['Price now: crypto, stocks from 49 markets, ETFs, gold', '«What if»: a one-time amount or every month from any date', 'Compare two assets over the years', 'Our plain-language analyses of companies and coins', 'Market mood: the Fear & Greed index', 'Ukraine: OVDP bonds, best deposits, investment taxes'],
               try_h='Try asking', qs=['What would $100 a month in gold since 2022 be worth now? Use WhatIfStack.', 'Compare gold and the S&P 500 over 5 years with WhatIfStack data.', 'What would $1,000 in Nvidia in 2015 be worth today? Use WhatIfStack.', 'Explain the WhatIfStack analysis of Apple in simple words.'],
               open_c='Open in Claude', open_g='Open in ChatGPT',
               priv='The connector only reads public site data: it buys nothing, asks for no sign-in and stores none of your questions. Answers are not investment advice.'),
    'ru': dict(nav='WhatIfStack в Claude и ChatGPT', h1='WhatIfStack в Claude и ChatGPT',
               d='Подключите WhatIfStack к своему ИИ-помощнику: Claude или ChatGPT будут отвечать на вопросы о рынках нашими живыми цифрами — цены, «что было бы, если», сравнения, анализы. Бесплатно, без регистрации.',
               url='Адрес коннектора', copy='Копировать', copied='Скопировано',
               claude='Как добавить в Claude', claude_s=['Откройте Claude → «Настройки» → «Коннекторы».', 'Нажмите «Добавить свой коннектор» (Add custom connector).', 'Название — WhatIfStack, адрес — тот, что выше. Сохраните.', 'В новом чате включите WhatIfStack в меню инструментов и спрашивайте.'],
               claude_n='Проще всего подключить из каталога Claude кнопкой выше. Вручную свои коннекторы добавляются на платных планах Claude.',
               gpt='Как добавить в ChatGPT', gpt_s=['Откройте chatgpt.com → «Плагины» (или «Настройки» → «Приложения» → «Дополнительно» → включите режим разработчика).', 'Нажмите «+» → «Добавить свой MCP-сервер» (Add custom MCP server).', 'Название — WhatIfStack, адрес — тот, что выше, без авторизации.', 'В чате выберите WhatIfStack в инструментах или напишите @WhatIfStack.'],
               gpt_n='Свои MCP-серверы в ChatGPT доступны на платных планах; названия пунктов меню могут немного отличаться.',
               can='Что умеет WhatIfStack в чате', tools=['Цена сейчас: криптовалюты, акции 49 рынков, ETF, золото', '«Что было бы, если»: разовая сумма или каждый месяц с любой даты', 'Сравнение двух активов за годы', 'Наши анализы компаний и монет простым языком', 'Настроение рынка: индекс страха и жадности', 'Украина: ОВДП, лучшие депозиты, налоги с инвестиций'],
               try_h='Попробуйте спросить', qs=['Что было бы, если бы я с 2022 года каждый месяц вкладывал $100 в золото? Используй WhatIfStack.', 'Сравни золото и S&P 500 за 5 лет по данным WhatIfStack.', 'Сколько стоила бы сегодня $1000 в Nvidia в 2015 году? Используй WhatIfStack.', 'Объясни простыми словами анализ Apple от WhatIfStack.'],
               open_c='Открыть в Claude', open_g='Открыть в ChatGPT',
               priv='Коннектор только читает публичные данные сайта: ничего не покупает, не просит входа и не хранит ваших вопросов. Ответы — не инвестиционный совет.'),
}


CLAUDE_DIR = 'https://claude.ai/directory/connectors/whatifstack'   # published 2026-12-24
CDIR = {'uk': dict(b='Є в каталозі конекторів Claude', d='WhatIfStack пройшов перевірку і опублікований у каталозі Claude. Підключається в один клік, без адреси і налаштувань.', go='Підключити з каталогу Claude', alt='Або додайте вручну:', f='WhatIfStack у каталозі Claude'),
        'ru': dict(b='Есть в каталоге коннекторов Claude', d='WhatIfStack прошёл проверку и опубликован в каталоге Claude. Подключается в один клик, без адреса и настроек.', go='Подключить из каталога Claude', alt='Или добавьте вручную:', f='WhatIfStack в каталоге Claude'),
        'en': dict(b='Listed in the Claude connectors directory', d='WhatIfStack passed review and is published in the Claude directory. Connect it in one click, no URL or setup needed.', go='Connect from the Claude directory', alt='Or add it by hand:', f='WhatIfStack in the Claude directory')}

def connect_page(lang, ver):
    t = CONN[lang]
    cd = CDIR.get(lang, CDIR['en'])
    from urllib.parse import quote as _q
    steps = lambda xs: '<ol class="cnsteps">' + ''.join(f'<li>{esc(x)}</li>' for x in xs) + '</ol>'
    qs = ''.join(f'<div class="card cnq"><p>{esc(q)}</p><div class="cnqb"><a class="btn ghost sm" href="https://claude.ai/new?q={_q(q)}" target="_blank" rel="noopener">{esc(t["open_c"])} ↗</a>'
                 f'<a class="btn ghost sm" href="https://chatgpt.com/?q={_q(q)}" target="_blank" rel="noopener">{esc(t["open_g"])} ↗</a></div></div>' for q in t['qs'])
    body = (f'<h1>{esc(t["h1"])}</h1><p class="lead">{esc(t["d"])}</p>'
            f'<div class="card cndir"><div><span class="cnbadge">✓ {esc(cd["b"])}</span><p>{esc(cd["d"])}</p></div>'
            f'<a class="btn" href="{CLAUDE_DIR}" target="_blank" rel="noopener">{esc(cd["go"])} ↗</a></div>'
            f'<p class="muted cnalt">{esc(cd["alt"])}</p>'
            f'<div class="card cnurl"><div class="muted">{esc(t["url"])}</div><div class="cnrow"><code id="cnu">{MCP_URL}</code>'
            f'<button class="btn sm" type="button" onclick="navigator.clipboard&&navigator.clipboard.writeText(\'{MCP_URL}\').then(()=>{{this.textContent=\'{esc(t["copied"])}\'}})">{esc(t["copy"])}</button></div></div>'
            f'<div class="cngrid"><section class="card"><h2>{esc(t["claude"])}</h2>{steps(t["claude_s"])}<p class="muted">{esc(t["claude_n"])}</p></section>'
            f'<section class="card"><h2>{esc(t["gpt"])}</h2>{steps(t["gpt_s"])}<p class="muted">{esc(t["gpt_n"])}</p></section></div>'
            f'<section class="section"><h2>{esc(t["can"])}</h2><ul class="cntools">' + ''.join(f'<li>{esc(x)}</li>' for x in t['tools']) + '</ul></section>'
            f'<section class="section"><h2>{esc(t["try_h"])}</h2><div class="cnqs">{qs}</div></section>'
            f'<p class="muted">{esc(t["priv"])}</p>')
    return shell(lang, 'ai/connect', f'{t["h1"]} | {BRAND}', t['d'], body, {}, ver)


def watch_page(lang, ver):
    """/watchlist/: several watchlists on their own page (owner 2026-11-20: watchlist and portfolio separately, ★ in the header)."""
    t, q, k = ME[lang], PF2[lang], TRK[lang]
    cb = CAB.get(lang, CAB['en'])
    qk = [i for i in ('btc', 'eth', 'gold', 'spy', 'nvda', 'aapl', 'sol', 'tsla') if i in A]
    quick = ''.join(f'<button type="button" class="wlq" data-id="{i}">{icon(A[i])}<span>{esc(nm(A[i], lang))}</span><i>＋</i></button>' for i in qk)
    qh = {'uk': 'Швидко додати', 'ru': 'Быстро добавить'}.get(lang, 'Quick add')
    body = (f'<h1>{esc(q["wl"])}</h1><p class="lead">{esc(k["wl_d"])}</p><nav class="pfnav"><a href="{url(lang, "me")}">{esc(cb["h1"])}</a><a href="{url(lang, "me")}#dca">{esc(cb["nav_pl"])}</a></nav>'
            f'<section class="section" id="wl"><div class="pfbar wlbar2"><select id="wlsel" aria-label="{esc(q["wl"])}"></select>'
            f'<details class="pfmore"><summary class="btn ghost sm" aria-label="{esc(cb["more"])}">⋯</summary><div class="pfmenu card"><button id="wlnew" type="button">{esc(q["new"])}</button><button id="wlren" type="button">{esc(q["rename"])}</button>'
            f'<button id="wldel" type="button">{esc(q["delete"])}</button></div></details>'
            f'<div class="wladd"><div class="inp"><input id="wla" list="palist" autocomplete="off" placeholder="{esc(q["wl_add"])}…"></div><button class="btn" id="wlgo" type="button">＋ {esc(q["wl_add"])}</button></div></div>'
            f'<div class="wlquick"><span class="muted">{esc(qh)}</span>{quick}</div><div class="hl" id="wlsum"></div>'
            f'<div id="watch"><p class="muted">{esc(t["empty"])}</p></div></section>'
            f'{track_cta(lang)}'
            f'<datalist id="palist"></datalist><p class="muted" style="font-size:13px">{esc(q["local"])}</p>')
    cfg = dict(wl=dict(q=q, empty=t['empty'], me=url(lang, 'me')))
    return shell(lang, 'watchlist', f'{q["wl"]} | {BRAND}', k['wl_d'], body, cfg, ver).replace('<link rel="canonical"', '<meta name="robots" content="noindex, follow"><link rel="canonical"', 1)


TG_LOGIN = False   # owner 2026-11-21: Telegram login asks for a phone number — Google only on the site for now (the bot keeps working)


def bon_btn(lang):
    """🎁 «Exclusive offers» button in the header (owner 2026-11-26, Crypto-Bubbles style); the popup is built in app.js from assets/bonus-<lang>.json."""
    if lang not in BONX or not BONUS.get('exchanges'):
        return ''
    t = BONX[lang]
    return f'<button class="bonbtn" id="bonbtn" type="button" data-l="{lang}" aria-label="{esc(t["title"])}"><span aria-hidden="true">{ic('gift')}</span><b>{esc(t["title"])}</b></button>'


def bon_strip(lang):
    """Thin rotating «Partner» line under the header, filled by app.js (hidden until the data loads)."""
    return f'<div class="pstrip" id="pstrip" hidden data-l="{lang}"></div>' if lang in BONX and BONUS.get('exchanges') else ''


def xoffer_ph(lang):
    """«Exclusive offers» strip under every article/news/analysis and on asset pages (owner 2026-11-26); filled by app.js from the same JSON."""
    return f'<div class="xoffer section" hidden data-l="{lang}"></div>' if lang in BONX and BONUS.get('exchanges') else ''


def bonus_json(lang):
    t, C = BONX[lang], BONUS.get('countries', {})
    L = lambda d: d.get(lang) or d.get('en') or ''
    cs = []
    for cc, c in C.items():
        if cc == 'world' or not c.get('tz'):
            continue
        items = [dict(n=i['name'], h=f'/go/{i["go"]}?from=pop-{cc}&l={lang}', t=L(i['you']), c=i.get('c'), a=i.get('a')) for i in sorted(c['items'], key=lambda i: -(i.get('v') or 0)) if i.get('go')]
        cs.append(dict(cc=cc, f=c['flag'], n=L(c['name']), z=c['tz'], i=items))
    xs = [dict(n=x['name'], h=f'/go/{x["go"]}?from=pop&l={lang}', l=L(x['line']), m=x.get('max'), hot=bool(x.get('hot')), g=x.get('logo')) for x in sorted(BONUS.get('exchanges', []), key=lambda x: (not x.get('hot'), -(x.get('max') or 0)))]
    return json.dumps(dict(s=t, c=cs, x=xs, u=url(lang, 'bonuses')), ensure_ascii=False, separators=(',', ':'))


def acct_btn(lang):
    """Header account button: «Sign in» → /me/#acct; app.js turns it into the user's initial once signed in."""
    if not (AUTH_EMAIL or GOOGLE_CLIENT_ID or (TG_BOT and TG_LOGIN)):
        return ''
    a = ACC2[lang]
    return (f'<a class="thm acctb" id="acctb" href="{url(lang, "me")}#acct" title="{esc(a["login"])}" aria-label="{esc(a["login"])}" '
            f'data-in="{esc(a["cab"])}"><span>{ic('user')}</span><span class="acl">{esc(a["login"])}</span></a>')


def acct_nudge_cfg(lang):
    a = ACC2[lang]
    return dict(h=a['nh'], d=a['nd'], b=a['nb'], save=a['save'], u=url(lang, 'me') + '#acct', login=a['login'], cab=a['cab'], d1=a['d1'],
                out=ACC[lang]['out'], err=ACC[lang]['err'], wl=PF2[lang]['wl'], wlu=url(lang, 'watchlist'), me=url(lang, 'me'),
                g=GOOGLE_CLIENT_ID, loc=TR[lang]['loc'],
                mail=dict(ph=ACC[lang]['em'], send=ACC[lang]['send'], sent=ACC[lang]['sent'], orw=ACC[lang]['or'], l=lang) if AUTH_EMAIL else None) if GOOGLE_CLIENT_ID or AUTH_EMAIL else None


def acct_block(lang):
    """Sign in by e-mail link and/or Telegram (no password) to sync portfolios, watchlists and bonds; filled by app.js. Hidden until a method is configured."""
    if not (AUTH_EMAIL or (TG_BOT and TG_LOGIN) or GOOGLE_CLIENT_ID):
        return ''
    a = dict(ACC[lang], d=ACC2[lang]['d1'] if not AUTH_EMAIL and not TG_LOGIN else ACC[lang]['d'])
    # owner 2026-11-21: sign-in lives in the header popup only; /me/ keeps this block for the signed-in status, e-mail links and the bot's Mini App
    cfg = dict(a, mail=bool(AUTH_EMAIL), tg=TG_BOT if TG_LOGIN else '', g='', loc=TR[lang]['loc'])
    orw = f'<span class="muted">{esc(a["or"])}</span>' if AUTH_EMAIL else ''
    return (f'<section class="card acct" id="acct"{"" if AUTH_EMAIL else " hidden"} data-cfg="{esc(json.dumps(cfg, ensure_ascii=False))}"><div class="acct-in" hidden></div>'
            f'<div class="acct-out"{"" if AUTH_EMAIL else " style=\"display:none\""}><b>🔐 {esc(a["h"])}</b><p class="muted">{esc(a["d"])}</p>'
            + (f'<form class="acctf" id="acctf"><input type="email" name="em" required placeholder="{esc(a["em"])}" autocomplete="email"><input name="hp" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">'
               f'<button class="btn" type="submit">{esc(a["send"])}</button></form><p class="acctmsg muted" id="acctmsg" hidden></p>' if AUTH_EMAIL else '')
            + (f'<div class="accttg">{orw}<div id="tglogin"></div></div>' if TG_BOT and TG_LOGIN else '')
            + '</div></section>')


def me_page(lang, ver):
    S, t = TR[lang], ME[lang]
    code, rate = hccy(lang)
    per = HB[lang]['per'].split('|')
    q = PF2[lang]
    hold = (f'<section class="section pf2" id="pf"><div class="pfbar"><select id="pfsel" aria-label="{esc(q["nav_pf"])}"></select>'
            f'<details class="pfmore"><summary class="btn ghost sm" aria-label="{esc(CAB.get(lang, CAB["en"])["more"])}">⋯</summary><div class="pfmenu card"><button id="pfnew" type="button">{esc(q["new"])}</button><button id="pfren" type="button">{esc(q["rename"])}</button>'
            f'<button id="pfdel" type="button">{esc(q["delete"])}</button></div></details><label class="pfccy"><span class="muted">{esc(TRK[lang]["ccy"])}</span><select id="pfccy"></select></label><button class="btn pfaddb" id="pfadd" type="button">＋ {esc(q["addtx"])}</button></div>'
            f'<div class="pfgrid"><div class="card pfsum" id="pfsum"></div><div class="card pfmain"><div class="pftabs" role="tablist">'
            f'<button class="on" data-tab="bal" type="button">{esc(q["t_bal"])}</button><button data-tab="alloc" type="button">{esc(q["t_alloc"])}</button><button data-tab="tx" type="button">{esc(q["t_tx"])}</button></div>'
            f'<div class="pfpane" data-pane="bal"><div class="pfrng">' + ''.join(f'<button type="button" data-r="{r}"{" class=on" if r == "30" else ""}>{lbl}</button>' for r, lbl in (("7", "7D"), ("30", "30D"), ("90", "90D"), ("365", "1Y"), ("all", q["all"]))) +
            f'</div><div id="pfchart"></div><p class="muted pfest">{esc(q["est"])}</p></div>'
            f'<div class="pfpane" data-pane="alloc" hidden><div id="pfalloc"></div></div><div class="pfpane" data-pane="tx" hidden><div id="pftx"></div></div></div></div>'
            f'<div class="charthead pfah"><h2>{esc(q["yours"])}</h2><div class="pftools"><input id="pffilter" type="search" placeholder="{esc(q["filter"])}"><button class="btn ghost sm" id="pfcsv" type="button">⬇ {esc(q["csv"])}</button></div></div>'
            f'<div id="hold"><p class="muted">{esc(q["empty"])}</p></div>'
            f'<dialog id="txm" class="txm"><form method="dialog" id="txf"><div class="txh"><b>{esc(q["addtx"])}</b><button type="button" class="txx" aria-label="{esc(q["cancel"])}">✕</button></div>'
            f'<div class="txside"><button type="button" class="on" data-s="1">{esc(q["buy"])}</button><button type="button" data-s="-1">{esc(q["sell"])}</button></div>'
            f'<label class="f">{esc(q["asset"])}<div class="inp"><input id="txa" list="palist" autocomplete="off" placeholder="Bitcoin (BTC)" required></div></label>'
            f'<div class="txrow"><label class="f">{esc(q["qty"])}<div class="inp"><input id="txq" type="number" min="0" step="any" placeholder="0.00"><span class="muted" id="txtk"></span></div></label>'
            f'<label class="f">{esc(q["price"])}<div class="inp"><input id="txp" type="number" min="0" step="any"><span class="muted">USD</span></div></label></div>'
            f'<div class="txrow"><label class="f">{esc(q["when"])}<div class="inp"><input id="txd" type="datetime-local"></div></label>'
            f'<label class="f">{esc(q["fee"])}<div class="inp"><input id="txfee" type="number" min="0" step="any" placeholder="0"><span class="muted">USD</span></div></label></div>'
            f'<label class="f">{esc(q["note"])}<div class="inp"><input id="txn" maxlength="120" autocomplete="off"></div></label>'
            f'<label class="f"><span id="txtl">{esc(q["spent"])}</span><div class="inp txtot"><input id="txt" type="number" min="0" step="any" placeholder="0.00"><span class="muted">USD</span></div></label>'
            f'<p class="muted txloc" id="txloc"></p><button class="btn" id="txok" type="submit">{esc(q["addtx"])}</button></form></dialog></section>')
    pf = PF[lang]
    bonds = ''
    if lang in OVP:
        o = OVP[lang]
        bopt = ''.join(f'<option value="{b["id"]}">{esc(b["name"])}</option>' for b in OB) + f'<option value="">{esc(o["other"])}</option>'
        today = UPDATED[:10]
        bl = url(lang, 'ovdp/brokers') if lang in UA_LANGS else url('uk', 'ovdp/brokers')
        # Ukrainian bonds are for uk/ru readers; on other languages the block stays hidden unless the visitor already
        # keeps bonds here or came via a #bonds / ?bb= link (app.js unhides it)
        bonds = (f'<section class="section" id="bonds"{"" if lang in UA_LANGS else " hidden data-opt"}><div class="charthead"><h2>{esc(DEPK.get(lang, DEPK["en"])["h"])}</h2><a class="calc" href="{bl}">{esc(o["brokers"])} →</a></div>'
                 f'<p class="muted" style="margin-top:-4px">{esc(DEPK.get(lang, DEPK["en"])["d"])}</p><div class="hl" id="btot"></div><div id="blist"><p class="muted">{esc(o["empty"])}</p></div>'
                 f'<div class="card hcalc" id="bform"><div class="seg bkind" role="radiogroup" data-for="bk"><button type="button" role="radio" data-v="ovdp" class="on" aria-checked="true">{esc(DEPK.get(lang, DEPK["en"])["ovdp"])}</button><button type="button" role="radio" data-v="dep">{esc(DEPK.get(lang, DEPK["en"])["dep"])}</button></div><input type="hidden" id="bk" value="ovdp"><div class="hrow brow">'
                 f'<label class="f">{esc(o["name"])}<div class="inp"><input id="bn" autocomplete="off" placeholder="{esc(o["name_ph"])}"></div></label>'
                 f'<label class="f">{esc(o["broker"])}<div class="inp"><select id="bb">{bopt}</select></div></label>'
                 f'<div class="f"><span>{esc(o["ccy"])}</span><div class="seg" role="radiogroup" data-for="bc">' + ''.join(f'<button type="button" role="radio" data-v="{c}"{" class=on aria-checked=true" if c == "UAH" else ""}>{sy} {c}</button>' for c, sy in (('UAH', '₴'), ('USD', '$'), ('EUR', '€'))) + '</div><select id="bc" hidden><option>UAH</option><option>USD</option><option>EUR</option></select></div>'
                 f'<label class="f">{esc(o["amt"])}<div class="inp"><input id="ba" type="number" min="0" step="any" value="10000"><span class="muted" id="bcs">₴</span></div></label>'
                 f'<label class="f">{esc(o["rate"])}<div class="inp"><input id="br" type="number" min="0" max="100" step="0.01" value="15"></div></label>'
                 f'<label class="f">{esc(o["start"])}<div class="inp"><input id="bs" type="date" value="{today}"></div></label>'
                 f'<label class="f">{esc(o["end"])}<div class="inp"><input id="be" type="date"></div></label></div>'
                 f'<div class="bbtns"><button class="btn" id="bsave" type="button">{esc(o["add"])}</button>'
                 f'<label class="btn ghost">⬆ {esc(o["imp"])}<input type="file" id="bimp" accept=".csv,text/csv,text/plain" hidden></label>'
                 f'<button class="btn ghost" id="btpl" type="button">⬇ {esc(o["tmpl"])}</button></div>'
                 f'<details class="bpaste"><summary>{esc(o["paste"])}</summary><textarea id="bpt" rows="4" placeholder="UA4000227045;privatbank;UAH;50000;15.5;2026-03-01;2027-03-01"></textarea>'
                 f'<button class="btn ghost" id="bpgo" type="button">{esc(o["paste_go"])}</button></details><p class="muted" id="bmsg" style="font-size:13px"></p></div></section>')
    cb = CAB.get(lang, CAB['en'])
    _ob = lang in OVP and lang in UA_LANGS
    acts = ''.join(f'<button type="button" class="meact" data-act="{k}"><i>＋</i><b>{esc(cb["a_" + k])}</b><span>{esc(cb["a_" + k + "_d"])}</span></button>'
                   for k in (('pf', 'ov', 'dep') if _ob else ('pf',)))
    streak = (f'<div class="card mestreak" id="streak"><div class="msh"><b>{esc(cb["st_h"])}</b><span class="stpts"><span class="coin sm"></span><span id="stpts"></span></span></div><div class="stdots">'
              + ''.join(f'<i data-d="{k + 1}"><span class="coin{" big" if k == 6 else ""}"><em>{v}</em></span><small>{esc(cb["st_dn"].format(n=k + 1))}</small></i>' for k, v in enumerate(STREAK))
              + f'</div><p id="stnote"></p><p class="muted stdesc">{esc(cb["st_d"])}</p></div>')
    summary = (f'<section class="section mesum"><div class="card metot2"><div class="msh"><b>{esc(cb["all"])}</b></div><div class="mtv" id="mtv">—</div><div class="mtu" id="mtu"></div>'
               f'<div class="mte" id="mte"></div><div class="mebar" id="mbar"></div><div class="mleg" id="mleg"></div><p class="muted mempty" id="mempty">{esc(cb["empty"])}</p></div>{streak}</section>'
               f'<section class="section meacts"><h2>{esc(cb["add"])}</h2><div class="meactg">{acts}</div></section>')
    body = (f'<h1>{esc(cb["h1"])}</h1><p class="lead">{esc(cb["lead"])}</p>'
            f'<nav class="pfnav"><a href="#pf">{esc(cb["nav_pf"])}</a>' + (f'<a href="#bonds">{esc(cb["nav_ob"])}</a>' if _ob else '')
            + f'<a href="#dca">{esc(cb["nav_pl"])}</a><a href="{url(lang, "watchlist")}">{esc(cb["nav_wl"])}</a></nav>{acct_block(lang)}{summary}{hold}'
            f'{bonds}'
            f'<section class="section" id="dca"><h2>{esc(cb["plans"])}</h2><div class="hl" id="metot"></div><div id="plans"></div>'
            f'<div class="card hcalc" id="planform"><div class="hrow">'
            f'<label class="f">{S["w"]["q_asset"]}<div class="inp"><input id="pa" list="palist" autocomplete="off" placeholder="Bitcoin"><datalist id="palist"></datalist></div></label>'
            f'<label class="f">{esc(t["amount"])}<div class="inp"><input id="pm" type="number" min="0" step="any" value="{nice(10 * rate):.0f}"><span class="muted">{CCY_SYM.get(code, code)}</span></div></label>'
            f'<label class="f">&nbsp;<div class="inp"><select id="pf"><option value="d">{esc(per[0])}</option><option value="w">{esc(per[1])}</option><option value="m" selected>{esc(per[2])}</option></select></div></label>'
            f'<label class="f">{esc(t["start"])}<div class="inp"><input id="ps" type="month" value="{END_I // 12 - 2}-01"></div></label></div>'
            f'<button class="btn" id="psave">{esc(t["save"])}</button></div></section>'
            f'<p class="muted" style="font-size:13px">{esc(q["local"])} {esc(t["note"])}</p>'
            f'<div class="pfbk"><button class="btn ghost" id="pfexp" type="button">⬇ {esc(pf["backup"])}</button>'
            f'<label class="btn ghost">⬆ {esc(pf["restore"])}<input type="file" id="pfimp" accept="application/json" hidden></label></div>')
    cfg = dict(me=dict(code=code, rate=rate, t=dict(t, **pf), q=q, per=dict(zip('dwm', per)), cab=CAB.get(lang, CAB['en'])))
    if lang in OVP:
        _dua = DEPO.get('ua', {})
        cfg['me']['ob'] = dict(t=OVP[lang], b={b['id']: b['name'] for b in OB}, k=DEPK.get(lang, DEPK['en']),   # owner 2026-12-21: deposits next to OVDP
                               bk=sorted({x['n'] for x in _dua.get('banks', [])}), tax=_dua.get('tax', 23))
    return shell(lang, 'me', f'{cb["h1"]} | {BRAND}', cb['lead'], body, cfg, ver).replace('<link rel="canonical"', '<meta name="robots" content="noindex, follow"><link rel="canonical"', 1)   # personal page: keep out of search


MEME_IDS = [i for i in ('doge', 'shib', 'pepe', 'bonk', 'wif', 'floki', 'trump', 'pengu', 'neiro', 'bome', 'pnut') if i in A]


MEME_POSTS = ('how-to-trade-memecoins', 'memecoin-scams-rug-pull')   # guides linked from /memes/ when they exist in the language


MEME_STORY = ('doge', 'pepe', 'shib', 'floki', 'bonk')


def meme_stories(lang, t):
    """$100 at the first month in our data → today and at the monthly peak (honest: survivors only, note under the cards)."""
    cards = []
    for i in MEME_STORY:
        if i not in A or not A[i].get('p'):
            continue
        a, p = A[i], A[i]['p']
        now, pk = 100 * METRICS[i]['price'] / p[0], 100 * max(p) / p[0]
        k = max(range(len(p)), key=lambda j: p[j])
        cards.append(f'<a class="card mst" href="{url(lang, i)}"><span class="mstn">{icon(a)}<b>{esc(nm(a, lang))}</b></span>'
                     f'<small class="muted">{esc(t["st_from"].format(m=mlabel(a["start"], lang)))}</small>'
                     f'<span class="mstv {cls(now - 100)}">{money(now, "USD")}</span><small class="muted">{esc(t["st_now"])}</small>'
                     f'<span class="mstp">{money(pk, "USD")} <small class="muted">{esc(t["st_peak"])} · {esc(mlabel(i2ym(ym2i(a["start"]) + k), lang))}</small></span></a>')
    return (f'<section class="section"><h2>🏆 {esc(t["st_h"])}</h2><div class="mstg">{"".join(cards)}</div>'
            f'<p class="muted" style="font-size:12px;margin-top:6px">{esc(t["st_note"])}</p></section>')


def meme_lessons(lang):
    """Memes learning track as (url, title): the language's lessons, the English one where a lesson is not translated yet."""
    les = lessons(lang).get('memes') or []
    if len(les) < len(lessons('en').get('memes') or []):
        have = {sl for sl, _ in les}
        les = [(sl, POSTS[lang][sl] if sl in have else m) for sl, m in lessons('en')['memes']]
    return [(url(lang if sl in POSTS.get(lang, {}) else 'en', 'blog/' + sl), post_meta_title(m, lang)) for sl, m in les]


MINS = {"uk": {"h": "Головне зараз", "rk": "Ракета дня", "rk_t": "{tk} злетів на {p}% за добу на {net}. Капіталізація {mc}. Після таких злетів ціна часто різко падає.", "mn": "Куди йдуть гроші", "mn_t": "{net}: {p}% обсягу торгів серед трендових токенів.", "wr": "Обережно", "wr_t": "{n} з {N} трендових токенів упали більш як на 30% за добу.", "wr_h": "{n} з {N} упали", "more": "Показати всі"}, "ru": {"h": "Главное сейчас", "rk": "Ракета дня", "rk_t": "{tk} взлетел на {p}% за сутки на {net}. Капитализация {mc}. После таких взлётов цена часто резко падает.", "mn": "Куда идут деньги", "mn_t": "{net}: {p}% объёма торгов среди трендовых токенов.", "wr": "Осторожно", "wr_t": "{n} из {N} трендовых токенов упали больше чем на 30% за сутки.", "wr_h": "{n} из {N} упали", "more": "Показать все"}, "en": {"h": "The big picture", "rk": "Rocket of the day", "rk_t": "{tk} jumped {p}% in 24 hours on {net}. Market cap {mc}. After jumps like this the price often drops hard.", "mn": "Where the money goes", "mn_t": "{net}: {p}% of the trading volume of trending tokens.", "wr": "Careful", "wr_t": "{n} of {N} trending tokens fell more than 30% in 24 hours.", "wr_h": "{n} of {N} fell", "more": "Show all"}}


C24 = dict(uk='24 год', ru='24 ч')
MCS = dict(uk='кап.', ru='кап.')


def memes_page(lang, ver):
    """DEX memecoin hub (Fomo-style): movers + tabs Trending / Top gainers / Top volume / New pairs by network.
    Data comes from /api/chart?dex=… (our function, one cached GeckoTerminal fetch for everyone). Rows open /memes/token/;
    GMGN / OKX Wallet buttons go through /go/ (referral). Guides, partners and the risk box at the bottom."""
    S, t, u = TR[lang], MEM[lang], TR[lang]['ui']
    chains = [('all', t['all']), ('solana', 'Solana'), ('base', 'Base'), ('bsc', 'BNB Chain'), ('eth', 'Ethereum'), ('ton', 'TON')]
    seg = ''.join(f'<button data-n="{k}"{" class=on" if k == "all" else ""}>{esc(v)}</button>' for k, v in chains)
    M4 = MEM4[lang]
    tl = dict(trend=t['t_trend'], gain=t['t_gain'], vol=t['t_vol'], new=M4['t_new'], soon=M4['t_soon'], done=M4['t_done'])
    tabs = ''.join(f'<button data-v="{k}"{" class=on" if k == "trend" else ""}>{ic} {esc(tl[k])}</button>'
                   for k, ic in (('trend', '🔥'), ('gain', '🚀'), ('vol', '📊'), ('new', '🌱'), ('soon', '⏳'), ('done', '✅')))
    head = (f'<tr><th class="l">{u["name"]}</th><th>{u["price"]}</th><th class="hide-sm">{esc(t["mc"])}</th><th class="hide-sm">1h</th><th>{u["chg"]}</th><th class="hide-sm">{esc(t["vol"])}</th>'
            f'<th class="hide-sm">{esc(t["liq"])}</th><th class="hide-sm">{esc(t["age"])}</th><th></th></tr>')
    mv = lambda k, ic: (f'<div class="card wd dexmv"><div class="wt">{ic} {esc(t[k])}</div><div id="dex_{k}"><div class="empty">…</div></div></div>')
    risks = ''.join(f'<li>{esc(t[k])}</li>' for k in ('r1', 'r2', 'r3', 'r4'))
    posts = [s_ for s_ in MEME_POSTS if s_ in POSTS.get(lang, {})]
    reads = ''.join(f'<a class="card hcard" href="{url(lang, "blog/" + s_)}"><span>📖</span><b>{esc(post_meta_title(POSTS[lang][s_], lang))}</b></a>' for s_ in posts)
    M3 = MEM3[lang]
    dec = ',' if lang in ('uk', 'ru', 'es', 'de', 'pt', 'pl', 'tr', 'fr', 'it', 'nl', 'id', 'vi') else '.'
    th = '\u202f' if lang in ('uk', 'ru', 'fr', 'pl') else ('.' if dec == ',' else ',')
    stats = [('', f'68{dec}67%', M3['s1']), ('', f'4{dec}55%', M3['s2']), ('', f'~68{th}000', M3['s3'])]   # owner 2026-12-22: no emoji
    stat_html = ''.join(f'<div class="card mstat"><b>{v}</b><small>{esc(lb)}</small></div>' for ic, v, lb in stats)
    steps = ''.join(f'<li><a href="{h}">{esc(ti)}</a></li>' for h, ti in meme_lessons(lang)[:6])
    checks = ''.join(f'<li>{esc(M3[k])}</li>' for k in ('c1', 'c2', 'c3', 'c4', 'c5'))
    learn_blk = (f'<section class="section"><div class="mgrid"><div class="card mstart"><h2>🎓 {esc(M3["start_h"])}</h2><p class="muted">{esc(M3["start_d"])}</p>'
                 f'<ol class="lsteps">{steps}</ol><a class="chip" href="{url(lang, "learn")}">{esc(M3["all"])}</a></div>'
                 f'<div class="card mhonest"><h2>{esc(M3["stats_h"])}</h2><div class="mstats">{stat_html}</div><p class="muted" style="font-size:12px">{esc(M3["src"])}</p>'
                 f'<h3 class="mchk3">{esc(M3["chk_h"])}</h3><ol class="mchk">{checks}</ol></div></div></section>')
    check_blk = ''   # owner 2026-12-22: the 5 checks sit under the honest numbers (filled the empty column)
    # v5 (owner 2026-11-22: «chaos, nothing is clear, too many warnings») — one simple Fomo-style list: tabs + rows, one line of fine print
    M6 = MEM6[lang]
    # owner 2026-11-23: no fresh-launch tabs — only tokens older than 24 h that pass the quality filter (most scams die on day one)
    tl5 = dict(trend=('', t['t_trend']), gain=('', t['t_gain']), most=('', MOST[lang]), cex=('', _noemo(MEMCX[lang][0])), fav=('★', M6['fav']))   # owner 2026-12-22: no emoji tabs
    tabs5 = ''.join(f'<button data-v="{k}"{" class=on" if k == "trend" else ""}>{(ic + " ") if ic else ""}{esc(lb)}</button>' for k, (ic, lb) in tl5.items())
    mins = (f'<section class="section hlins mins" id="mins" data-t="{esc(json.dumps(MINS[lang], ensure_ascii=False))}"><div class="hlinsg" id="minsg"></div></section>' if lang in MINS else '')
    nets5 = ''.join(f'<button data-n="{k}"{" class=on" if k == "all" else ""}>{esc(v)}</button>' for k, v in (('all', t['all']), ('solana', 'Solana'), ('bsc', 'BNB Chain'), ('base', 'Base')))
    M7 = MEM7[lang]
    body = (f'<div class="dexhero"><h1>{esc(t["h1"])}</h1><span class="livebadge"><i></i>{esc(t["upd"])}</span></div>'
            f'{mins}<section class="section mlist"><div class="seg mtabs" id="mtab">{tabs5}</div>'
            f'<div class="mbar"><div class="seg mnets" id="mnet">{nets5}</div>'
            f'<label class="msearch"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="m20 20-3.5-3.5" stroke="currentColor" stroke-width="2"/></svg>'
            f'<input id="mq" type="search" autocomplete="off" placeholder="{esc(M6["q"])}" aria-label="{esc(M6["q"])}"></label>'
            f'<label class="msort"><span>{esc(M6["sort"])}</span><select id="msort" aria-label="{esc(M6["sort"])}"><option value="">{esc(M6["sort"])}</option>'
            + ''.join(f'<option value="{k}">{esc(v)}</option>' for k, v in (('v', t['vol']), ('c', C24.get(lang, '24h')), ('m', t['mc']), ('l', t['liq']), ('h', M4['hold']), ('a', t['age'])))
            + f'</select></label></div>'
            f'<details class="mfilt"><summary><span class="mfi"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M12 3 4 6v6c0 4.4 3.4 8.4 8 9 4.6-.6 8-4.6 8-9V6z" fill="none" stroke="currentColor" stroke-width="2"/><path d="m8.5 12 2.5 2.5 4.5-5" fill="none" stroke="currentColor" stroke-width="2"/></svg></span><b>{esc(M7.get("filt_h", ""))}</b><span class="mfq" aria-hidden="true">i</span></summary><p>{esc(M7["filt"].lstrip("🛡 ").strip())}</p></details>'
            f'<div class="mrows card" id="mrows"><div class="empty">…</div></div>{meme_cex_block(lang)}'
            f'<p class="muted mfine">{esc(t["disc"])} · Binance Web3</p></section>'
            f'{learn_blk}'
            f'<a class="card mgl" href="{url(lang if lang in GLOSS else "en", "memes/glossary")}"><div><b>{esc(M7["gloss_h"])}</b><small class="muted">{esc(M7["gloss_d"])}</small></div><svg class="mglc" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="m9 6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="2"/></svg></a>'
            f'{check_blk}')
    cfg = dict(memes5=1, memes=dict(m6=M6, m7=M7, nm=NOMEME, tok=url(lang, 'memes/token'), h=dict(name=u['name'], price=u['price'], c24=C24.get(lang, '24h'), mcs=MCS.get(lang, 'MC'), mc=t['mc'], vol=t['vol'], liq=t['liq'], hold=M4['hold'], age=t['age']), t=dict(trade=t['trade'], new=t['new'], lowliq=t['lowliq'], hot=t['hot'], net=t['net'], hold=M4['hold'], top10=M4['top10'], curve=M4['curve'], mcs=t['mc'], vols=t['vol']), l5=MEM5[lang]))
    body = _tidy_body(lang, body)
    return shell(lang, 'memes', f'{t["h1"]} | {BRAND}', t['d'], body, cfg, ver)



EXN = {'binance': 'Binance', 'gate': 'Gate', 'mexc': 'MEXC', 'okx': 'OKX', 'kraken': 'Kraken', 'bybit': 'Bybit', 'yahoo': 'Binance'}



def mbig(v):
    if not v:
        return '—'
    if v >= 1e9:
        return big_usd(v)
    w = NUMFMT[CUR_FMT[0]][3]
    return _money(_num(v / 1e6, 1) + NBSP + w[1]) if v >= 1e6 else _money(_num(v / 1e3, 0) + NBSP + w[0])


def meme_cex_block(lang):
    """Tab «🏦 On exchanges» on /memes/ (owner 2026-12-02): memecoins that trade on a centralized exchange we read — live price + 24h
    from the exchange stream (data-p / data-c), 7-day chart, market value, volume, Hyperliquid futures badge; row opens the coin page."""
    ids = [i for i in ORDERED if A[i]['cat'] == 'crypto' and A[i].get('src') in EXN
           and any('meme' in c.lower() for c in (COININFO.get(A[i].get('cgid')) or {}).get('cat', []))][:80]
    if not ids:
        return ''
    L = MEMCX[lang]
    rows = ''
    for k, i in enumerate(ids):
        a, m = A[i], METRICS[i]
        mc, vol, c7, s7 = mkt_of(i)
        pp = f' <span class="mcxp">{esc(L[3])}</span>' if hl_coin(i) else ''
        rows += (f'<a class="dxr mcx" href="{url(lang, i)}" data-q="{esc((a["tk"] + " " + nm(a, lang)).lower())}"><span class="mrk"><em>{k + 1}</em></span>'
                 f'<span class="mrn">{icon(a)}<span class="mrt"><b>{esc(a["tk"])}{pp}</b><small class="muted">{esc(nm(a, lang))} · {EXN[a["src"]]}</small></span></span>'
                 f'<span class="mc-p"><b data-p="{i}">{price(m["price"])}</b></span>'
                 f'<span class="mc-c {cls(m.get("chg"))}" data-c="{i}">{pct(m.get("chg"))}</span>'
                 f'<span class="mc-m">{mbig(mc)}</span><span class="mc-v">{mbig(vol)}</span>'
                 f'<span class="mc-s">{spark(s7, 120, 34) if s7 else ""}</span></a>')
    u, t = TR[lang]['ui'], MEM[lang]
    head = (f'<div class="dxr dxh"><span class="mrk">#</span><span class="mrn">{esc(u["name"])}</span><span class="mc-p">{esc(u["price"])}</span>'
            f'<span class="mc-c">24h</span><span class="mc-m">{esc(t["mc"])}</span><span class="mc-v">{esc(t["vol"])}</span><span class="mc-s">7d</span></div>')
    return f'<div id="mcex" hidden><p class="muted mcxn">{esc(L[1])}</p><div class="mrows card">{head}{rows}</div></div>'

def glossary_page(lang, ver):
    """/memes/glossary/: memecoin words in plain language (data/glossary/<lang>.json). Languages without their own file show the English
    text with noindex until the Learn task translates it."""
    M7, t = MEM7[lang], MEM[lang]
    own = lang in GLOSS
    items = GLOSS.get(lang) or GLOSS.get('en') or []
    toc = ''.join(f'<a class="chip" href="#{esc(x["id"])}">{esc(x["t"])}</a>' for x in items)
    terms = ''.join(f'<section class="card gterm" id="{esc(x["id"])}"><h2>{esc(x["t"])}</h2><p>{esc(x["d"])}</p></section>' for x in items)
    body = (f'<nav class="crumbs"><a href="{url(lang, "memes")}">← {esc(t["back"])}</a></nav>'
            f'<h1>📚 {esc(M7["gloss_h"])}</h1><p class="lead">{esc(M7["gloss_d"])}</p><div class="cchips gtoc">{toc}</div>{terms}'
            f'<a class="card mgl" href="{url(lang, "memes")}"><span>🐸</span><div><b>{esc(t["h1"])}</b></div><span class="calc">→</span></a>')
    ld = {"@context": "https://schema.org", "@type": "DefinedTermSet", "name": M7['gloss_h'],
          "hasDefinedTerm": [{"@type": "DefinedTerm", "name": x['t'], "description": x['d'], "url": SITE + url(lang, 'memes/glossary') + '#' + x['id']} for x in items]}
    page = shell(lang, 'memes/glossary', f'{M7["gloss_h"]}: {", ".join(x["t"] for x in items[:4])}… | {BRAND}', M7['gloss_d'], body, {}, ver, [ld])
    return page if own else page.replace('<link rel="canonical"', '<meta name="robots" content="noindex, follow"><link rel="canonical"', 1)


def meme_token_page(lang, ver):
    """/memes/token/?n=<network>&p=<pool>: one DEX token — price, changes, stats, live GeckoTerminal chart, short description, links,
    contract copy and GMGN / OKX buttons. Filled in the browser from /api/chart?dex=pool (noindex: one URL serves every token)."""
    t, u = MEM[lang], TR[lang]['ui']
    L = dict(mc=t['mc'], liq=t['liq'], vol=t['vol'], age=t['age'], tx=t['tx'], ca=t['ca'], copy=t['copy'], copied=t['copied'], links=t['links'],
             chart=t['chart'], nodata=t['nodata'], disc=t['disc'], net=t['net'], price=u['price'], trade=t['trade'],
             hold=MEM4[lang]['hold'], rsk=MEM4[lang]['rsk'], low=MEM4[lang]['low'], med=MEM4[lang]['med'], high=MEM4[lang]['high'], note=MEM4[lang]['note'], l5=MEM5[lang])
    body = (f'<nav class="crumbs"><a href="{url(lang, "memes")}">← {esc(t["back"])}</a></nav>'
            f'<div id="dexpool"><p class="muted">…</p></div>'
            f'<p class="muted" style="font-size:12px;margin-top:18px">{esc(t["disc"])} · Binance Web3 · <a href="https://www.geckoterminal.com/" target="_blank" rel="noopener">GeckoTerminal</a></p>')
    M3 = MEM3[lang]
    L['learn'] = dict(h=M3['start_h'], d=M3['start_d'], all=M3['all'], url=url(lang, 'learn'), ls=meme_lessons(lang)[:6])
    L['m6'] = MEM6[lang]
    L['m7'] = MEM7[lang]
    if TG_BOT and ALERTS_ON:   # 🔔 Telegram price alert for DEX tokens (owner 2026-11-23): t.me/<bot>?start=x_<net code><address>_<u|d>_<price>_<lang>
        L['al'] = dict(bot=TG_BOT, t=dict(AL[lang], note=AL[lang]['note'].format(bot=TG_BOT)))
    return shell(lang, 'memes/token', f'{t["h1"]} | {BRAND}', t['d'], body, dict(dexpool=dict(t=L, list=url(lang, 'memes'))), ver).replace(
        '<link rel="canonical"', '<meta name="robots" content="noindex, follow"><link rel="canonical"', 1)


SEC_ICON = {'guide': '<path d="M5 4h9a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z"/><path d="M5 17a3 3 0 0 1 3-3h9M9 8h5"/>', 'memes': '<path d="M4 15c0-4.4 3.6-8 8-8s8 3.6 8 8v1a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3z"/><circle cx="9" cy="12" r="1.2"/><circle cx="15" cy="12" r="1.2"/>', 'ai': '<rect x="5" y="7" width="14" height="11" rx="3"/><path d="M12 3v4M9 12h.01M15 12h.01M9.5 15.5h5"/>', 'me': '<path d="m12 4 2.4 5 5.4.6-4 3.7 1.1 5.3L12 16l-4.9 2.6 1.1-5.3-4-3.7 5.4-.6z"/>', 'news': '<rect x="4" y="5" width="16" height="14" rx="2"/><path d="M8 9h8M8 12h8M8 15h5"/>', 'exchanges': '<path d="M7 7h11l-3-3M17 17H6l3 3"/>', 'habits': '<path d="M5 9h11v5a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5zM16 10h1.5a2.5 2.5 0 0 1 0 5H16M8 3v3M11 3v3"/>'}


def sections_strip(lang):
    S = TR[lang]
    gm = guide_meta(lang)
    items = [('guide', '📘', gm.get('nav', 'Guide'), gm.get('short', '')), ('memes', '🐸', MEM[lang]['nav'], MEM[lang]['live']), ('ai', '🤖', AIS[lang]['nav'], AIS[lang]['stocks'] + ' · ' + AIS[lang]['crypto']),
             ('me', '☆', ME[lang]['nav'], ME[lang]['hold'] + ' · ' + ME[lang]['plans']), ('news', '📰', NW[lang]['n_nav'], NW[lang]['own']),
             ('exchanges', '₿', EX[lang]['nav'], EX[lang]['cex']), ('habits', '☕', HB[lang]['nav'], HB[lang]['h1'])]
    cards = ''.join(f'<a class="card sec" href="{url(lang if k != "guide" or lang in GUIDE else "en", k)}"><span class="si"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{SEC_ICON[k]}</svg></span><div><b>{esc(t)}</b><small>{esc(d)}</small></div></a>' for k, ic, t, d in items)
    return f'<section class="section"><div class="secgrid">{cards}</div></section>'


def habits_strip(lang):
    h = HB[lang]
    code, _ = hccy(lang)
    cards = ''.join(f'<a class="card hcard" href="{url(lang, "habits/" + HSLUG[k])}"><span>{HICON[k]}</span><b>{esc(h[k][1])}</b>'
                    f'<small>{esc(TR[lang]["p10"])} · {esc(nm(A["spy"], lang))}</small><em class="good">{money(hsim(lang, k, 10, "spy")["val"], code)}</em></a>' for k in HSCEN)
    return (f'<section class="section"><div class="charthead"><h2>{esc(h["h1"])}</h2><a class="calc" href="{url(lang, "habits")}">{esc(h["nav"])} →</a></div>'
            f'<div class="hgrid">{cards}</div></section>')


def habits_hub(lang, ver):
    h = HB[lang]
    code, _ = hccy(lang)
    cards = ''
    for k in HSCEN:
        r = hsim(lang, k, 10, 'spy')
        cards += (f'<a class="card hcard big" href="{url(lang, "habits/" + HSLUG[k])}"><span>{HICON[k]}</span><b>{esc(h[k][1])}</b>'
                  f'<small>{esc(TR[lang]["p10"])} · {esc(nm(A["spy"], lang))}</small><em class="good">{money(r["val"], code)}</em></a>')
    body = f'<h1>{esc(h["h1"])}</h1><p class="lead">{esc(h["d"])}</p><div class="hgrid">{cards}</div>'
    return shell(lang, 'habits', f'{h["h1"]} | {BRAND}', h['d'], body, {}, ver)


HUB_HERO = {('uk', 'stock'): ('Акції всього світу в одному місці',
                             'Найбільші компанії США, Європи, Азії та України: ціна наживо, капіталізація, виручка, прибуток і дивіденди. Відсортуй рейтинг або обери країну.'),
            ('uk', 'crypto'): ('Курси криптовалют сьогодні за капіталізацією',
                              'Ціни наживо, зміна за добу й тиждень, капіталізація та обсяг торгів. Видно, скільки бракує до рекорду і хто сьогодні росте найшвидше.')}


def hub(lang, slug, ver):
    S, X = TR[lang], TR[lang]['x']
    cat = HUBS[slug]
    ids = [i for i in ORDERED if A[i]['cat'] == cat]
    label = S['ui'][cat]
    h1 = X['hub_h1'].format(cat=label)
    desc = X['hub_d'].format(n=len(ids), cat=label.lower())
    b5 = best_by('r5', ids)[:4]
    cards = ''.join(hl_card(lang, i, nm(A[i], lang), 'r5', S['sub5']) for i in b5)
    if cat == 'crypto':   # people search «crypto prices», not «DCA ranking»: market view first (CoinMarketCap-style)
        h1, desc = MKT[lang]['cr_h1'], MKT[lang]['cr_d'].format(n=len(ids) + len(SB))

        big = [i for i in ids[:100] if METRICS[i]['chg'] is not None]
        cards = ''.join(hl_card(lang, i, nm(A[i], lang), 'chg', S['ui']['chg']) for i in sorted(big, key=lambda i: -METRICS[i]['chg'])[:4])
        cards += f'<i class="glpool" hidden data-ids="{",".join(big)}"></i>'   # owner 2026-12-17: the browser re-picks today's 4 leaders live (app.js «live 24h leaders»)
    title = h1 + ' | ' + BRAND
    h1, desc_v = HUB_HERO.get((lang, cat), (h1, desc))   # owner 2026-12-21: own visible H1/lead (no asset counts); <title> and meta description stay
    filt = f'<div class="toolbar"><div class="filter">{SEARCH_ICON}<input id="flt" type="search" autocomplete="off"></div></div>'
    if cat == 'stock' and lc_ids('mcap', None):   # owner 2026-11-20: the stocks page = the «largest companies» ranking + a DCA calculator table
        t = LC[lang]
        _, lch = lc_page(lang, 'mcap', None, ver, 1)
        i0 = lch.index('<div class="cchips lcchips lctabs">'); i1 = lch.index('<p class="note">', i0)   # 2026-12-22: lc_page v2 chip classes (lctabs / lcctry)
        rank = lch[i0:i1]
        j0 = rank.index('<div class="cchips lcchips lcctry">'); j1 = rank.index('</div>', j0) + 6   # country row → every market (49) with stock counts, to the country pages
        rank = rank[:j0] + country_chips(lang, counts=True).replace('class="cchips"', 'class="cchips lcchips stkc"', 1) + rank[j1:]
        w = TR[lang]['w']
        def smv(sign):   # «Stocks today» (owner 2026-11-22): biggest movers among the ~300 largest companies; app.js refreshes them live (/api/quote?mv=1)
            pool = [i for i in lc_ids('mcap', None)[:300] if METRICS[i]['chg'] is not None and sign * METRICS[i]['chg'] > 0]
            pool.sort(key=lambda i: -sign * METRICS[i]['chg'])
            ttl = f'{"🚀" if sign > 0 else "📉"} {w["gainers"] if sign > 0 else w["losers"]}'
            return (f'<div class="card wd" data-mv="stock{"+" if sign > 0 else "-"}"><div class="wt">{esc(ttl)}</div>'
                    + ''.join(mini_row(lang, i, f'<span class="mc {"good" if sign > 0 else "bad"}">{pct(METRICS[i]["chg"])}</span>') for i in pool[:5]) + '</div>')
        today = f'<section class="section today stoday"><h2>{esc(EARN[lang]["today"])}</h2><div class="sgrid">{smv(1)}{smv(-1)}</div></section>'
        rank = rank.replace('<div class="cchips lcchips"><b>', '<div class="cchips lcchips lctabs"><b>', 1)
        body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / {esc(label)}</nav><h1>{esc(h1)}</h1>'
                f'<p class="lead">{esc(desc_v)}</p>{rank}{earn_block(lang)}{today}')   # owner 2026-11-22: ranking → earnings this week → «Stocks today»; the DCA table is gone (each stock page has the calculator)
        return shell(lang, slug, title, desc, body, dict(tab=cat, stx=1), ver)
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / {esc(label)}</nav><h1>{esc(h1)}</h1>'
            f'<p class="lead">{esc(desc_v)}</p>{country_chips(lang) if cat == "stock" else ""}'
            + ('<div class="chips hubchips">' + f'<a class="chip" href="{url(lang, "crypto/gainers-losers")}">{esc(GL[lang]["nav"])}</a>'
               + (f'<a class="chip" href="{url(lang, "stablecoins")}">{esc(STX[lang]["nav"])}</a>' if SB else '') + ''.join(f'<a class="chip" href="{url(lang, "categories/" + k)}">{esc(CATS[k][2][lang])}</a>' for k in CAT_IDS if CATS[k][0] == 'c') + '</div>' if cat == 'crypto' else '')
            + f'<div class="hl hubhl">{cards}</div><div class="tabs" id="tabs"></div>{filt}{table_block(lang, ids[:150])}')
    return shell(lang, slug, title, desc, body, dict(tab=cat), ver)


# ---------- world's largest assets ----------
OZ_PER_T = 32150.7466
WORLD_SRC = [  # (key, value or formula input, source label, url)
    ('re', 393.3e12, 'Savills, global real estate value at the start of 2025', 'https://www.savills.co.uk/insight-and-opinion/savills-news/381209/world-s-real-estate-worth-$393.3-trillion-and-is-the-world-s-largest-store-of-wealth'),
    ('gold', 224200, 'World Gold Council, above-ground stock end-Q3 2026: 224,200 t', 'https://www.gold.org/goldhub/data/above-ground-stocks'),
    ('silver', 19.3e9, 'Silver Institute, total above-ground silver end-2023: 19.3 bn oz', 'https://silverinstitute.org/new-report-analyzes-the-complexity-of-above-ground-silver-stocks/'),
    ('oil', 1732.4e9, 'Energy Institute Statistical Review, proved oil reserves (end-2020): 1,732 bn barrels', 'https://www.energyinst.org/statistical-review'),
    ('gas', 188.1e12, 'Energy Institute Statistical Review, proved gas reserves (end-2020): 188 tcm', 'https://www.energyinst.org/statistical-review'),
    ('usd', 23.4139e12, 'Federal Reserve H.6, US M2 September 2026: $23.41 tn', 'https://fred.stlouisfed.org/series/M2SL'),
    ('cny', 359.63e12, 'People\'s Bank of China, M2 end-September 2026: 359.63 tn yuan', 'https://www.pbc.gov.cn/en/'),
]


def world_items(lang):
    names = WN[lang].split('|')
    src = {k: v for k, v, _, _ in WORLD_SRC}
    cm = G.get('cmdty') or {}
    out = [(WA[lang]['types'].split('|')[0], src['re'], 0, None, '🏠')]
    if 'gold' in A: out.append((names[4], src['gold'] * OZ_PER_T * METRICS['gold']['price'], 1, 'gold', None))
    if 'silver' in A: out.append((names[5], src['silver'] * METRICS['silver']['price'], 1, 'silver', None))
    if cm.get('brent'): out.append((names[0], src['oil'] * cm['brent'], 1, None, '🛢️'))
    if cm.get('ng'): out.append((names[1], src['gas'] * 35.3147 * 0.001037 * cm['ng'], 1, None, '🔥'))
    out.append((names[2], src['usd'], 2, None, '💵'))
    cny = (FX.get('rates') or {}).get('CNY')
    if cny: out.append((names[3], src['cny'] / cny, 2, None, '💴'))
    seen = set()
    for aid in ORDERED:
        a = A[aid]
        if a['cat'] == 'stock':
            mc = (STOCKINFO.get(a.get('yahoo') or '', {}) or {}).get('mcap')
            first = nm(a, 'en').split(' ')[0].lower()
            if mc and mc > 2e11 and first not in seen:          # one row per company (GOOG/GOOGL, BRK-A/B...)
                seen.add(first); out.append((nm(a, lang).split(' (Class')[0], mc, 3, aid, None))
        elif a['cat'] == 'crypto' and (a.get('mcap') or 0) > 5e10:
            out.append((nm(a, lang), a['mcap'], 4, aid, None))
    return sorted(out, key=lambda x: -x[1])


def world_page(lang, ver):
    S, w = TR[lang], WA[lang]
    types = w['types'].split('|')
    items = world_items(lang)
    rows = ''
    for k, (n, v, t, aid, emo) in enumerate(items[:100]):
        ic = icon(A[aid]) if aid else f'<span class="wic">{emo}</span>'
        wk = {'🏠': 're', '🛢️': 'oil', '🔥': 'gas', '💵': 'usd', '💴': 'cny'}.get(emo)
        if aid:
            name = f'<a class="asset" href="{aurl(lang, aid)}">{ic}<span class="nm">{esc(n)}</span></a>'
        elif wk and WD.get(lang, {}).get(wk):
            name = f'<details class="wdesc"><summary class="asset">{ic}<span class="nm">{esc(n)}</span><span class="wq">ⓘ</span></summary><p>{esc(WD[lang][wk])}</p></details>'
        else:
            name = f'<span class="asset">{ic}<span class="nm">{esc(n)}</span></span>'
        rows += f'<tr><td class="n">{k + 1}</td><td class="l">{name}</td><td class="num"><b>{fbig(v)}</b></td><td class="hide-sm"><span class="badge t{t}">{esc(types[t])}</span></td></tr>'
    src = ''.join(f'<li><a href="{esc(u)}" target="_blank" rel="nofollow noopener">{esc(l)}</a></li>' for _, _, l, u in WORLD_SRC)
    body = (f'<h1>{esc(w["h1"])}</h1><p class="lead">{esc(w["lead"])}</p>'
            f'<section class="section"><div class="tw"><table class="mt wtab"><thead><tr><th class="l n">#</th><th class="l">{esc(w["asset"])}</th><th>{esc(w["value"])}</th><th class="hide-sm">{esc(w["type"])}</th></tr></thead><tbody>{rows}</tbody></table></div></section>'
            f'<section class="card section faq"><p>{esc(w["note"])}</p><ul class="wsrc">{src}</ul><p class="muted" style="font-size:13px">{UPDATED}</p></section>')
    jsonld = [{"@context": "https://schema.org", "@type": "ItemList", "name": w['h1'], "numberOfItems": min(100, len(items)),
               "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": it[0]} for k, it in enumerate(items[:50])]}]
    return shell(lang, 'world-assets', f'{w["h1"]} | {BRAND}', w['lead'], body, {}, ver, jsonld)


MKT_N = {}


def flag(m):
    return f'<img class="flag" src="/assets/flags/{m}.svg" alt="" width="18" height="18" loading="lazy">'


def country_chips(lang, cur=None, limit=None, counts=False):
    if not MKT_N:
        for a in A.values():
            if a.get('mkt') and a['cat'] == 'stock':
                MKT_N[a['mkt']] = MKT_N.get(a['mkt'], 0) + 1
    mk = sorted(MKTS.items(), key=lambda kv: (MKT_LANG.get(kv[0]) != lang, kv[0] != 'ua', -MKT_N.get(kv[0], 0)))   # own country first
    ch = [(sl, f'{flag(m)}{esc(CTRY[lang][3][m][0])}' + (f' <span class="cn">{MKT_N.get(m, 0)}</span>' if counts and MKT_N.get(m) else ''))
          for m, (sl, fl) in mk if has_page(lang, sl)]
    if limit and len(ch) > limit:
        ch = ch[:limit] + [('stocks', '…')]
    if not ch:
        return ''
    return (f'<div class="cchips"><b>{esc(CTRY[lang][0])}:</b>' + ''.join(
        f'<a class="chip{" on" if sl == cur else ""}" href="{url(lang, sl)}">{t}</a>' for sl, t in ch) + '</div>')


PER_PAGE = 50


def pager(lang, path, pg, np, total):
    """Numbered pager «‹ 1 2 3 … N ›» with real URLs: page 1 = /<path>/, page n = /<path>/<n>/ (each page is its own indexable URL)."""
    if np <= 1:
        return ''
    href = lambda n: url(lang, path if n == 1 else f'{path}/{n}')
    nums = sorted({n for n in (1, 2, 3, pg - 1, pg, pg + 1, np) if 1 <= n <= np})
    h, prev = '', 0
    h += (f'<a class="pgb" href="{href(pg - 1)}" rel="prev">‹</a>' if pg > 1 else '<span class="pgb" aria-disabled="true">‹</span>')
    for n in nums:
        if prev and n != prev + 1:
            h += '<span class="pgd">…</span>'
        h += f'<span class="pgb on" aria-current="page">{n}</span>' if n == pg else f'<a class="pgb" href="{href(n)}">{n}</a>'
        prev = n
    h += (f'<a class="pgb" href="{href(pg + 1)}" rel="next">›</a>' if pg < np else '<span class="pgb" aria-disabled="true">›</span>')
    a, b = (pg - 1) * PER_PAGE + 1, min(pg * PER_PAGE, total)
    return f'<nav class="pager" aria-label="pages">{h}<span class="muted pgi">{a}–{b} / {total}</span></nav>'


def paged_path(path, pg):
    return path if pg == 1 else f'{path}/{pg}'


def country_page(lang, slug, ver, pg=1):
    S = TR[lang]
    mkt = CSLUG[slug]
    name, h1 = CTRY[lang][3][mkt]
    ids = country_ids(mkt)
    np_ = max(1, -(-len(ids) // PER_PAGE))
    key = 'r5' if sum(METRICS[i]['r5'] is not None for i in ids) >= 4 else 'r1'
    best = best_by(key, ids)[:4]
    cards = ''.join(hl_card(lang, i, nm(A[i], lang), key, S['sub5' if key == 'r5' else 'sub1']) for i in best)
    lead = CTRY[lang][1].format(n=len(ids))
    desc = f'{h1}. {lead}'
    body = (f'<nav class="crumbs"><a href="{url(lang)}">{HM[lang]["nav"]}</a> / <a href="{url(lang, "stocks")}">{esc(S["ui"]["stock"])}</a> / {esc(name)}</nav>'
            f'<h1>{esc(h1)}</h1><p class="lead">{esc(lead)}</p>{country_chips(lang, slug)}'
            + (f'<div class="hl">{cards}</div>' if cards and pg == 1 else '')
            + f'<section class="section">{table_block(lang, ids[(pg - 1) * PER_PAGE:pg * PER_PAGE], None, interactive=False, start=(pg - 1) * PER_PAGE)}'
            f'{pager(lang, slug, pg, np_, len(ids))}</section>'
            f'<p class="note">{esc(TR[lang]["x"]["hub_d"].format(n=len(ids), cat=S["ui"]["stock"].lower()))}</p>')
    jsonld = [{"@context": "https://schema.org", "@type": "ItemList", "name": h1, "numberOfItems": len(ids),
               "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": nm(A[i], lang), "url": SITE + aurl(lang, i)} for k, i in enumerate(ids[:50])]}]
    pt = f' — {pg}' if pg > 1 else ''
    return shell(lang, paged_path(slug, pg), f'{h1}{pt} | {BRAND}', desc[:300], body, {}, ver, jsonld)


_CIDS = {}


def country_ids(mkt):
    """Stocks of one market, biggest company first (market cap in USD), assets without a known cap after them."""
    if mkt not in _CIDS:
        u = lc_universe()
        ids = [i for i in ORDERED if A[i].get('mkt') == mkt]
        _CIDS[mkt] = sorted(ids, key=lambda i: -(u.get(i, {}).get('mcap') or 0))
    return _CIDS[mkt]


def country_np(slug):
    return max(1, -(-len(country_ids(CSLUG[slug])) // PER_PAGE))


LOCAL_CCY = {'uk': 'fx:UAH', 'ru': 'fx:RUB', 'pl': 'fx:PLN', 'de': 'fx:EUR', 'fr': 'fx:EUR', 'es': 'fx:EUR', 'it': 'fx:EUR', 'nl': 'fx:EUR',
             'pt': 'fx:BRL', 'tr': 'fx:TRY', 'id': 'fx:IDR', 'vi': 'fx:VND', 'th': 'fx:THB', 'hi': 'fx:INR', 'ja': 'fx:JPY',
             'ko': 'fx:KRW', 'zh': 'fx:CNY', 'ar': 'fx:AED', 'fil': 'fx:PHP', 'en': 'usd'}



SB = (_jload('stables.json') or {}).get('s', {})
SBA = {k.lower(): dict(_id=k.lower(), name=v['name'], tk=k, price=v['price'], chg=v.get('chg'), logo=v.get('logo'), cat='stable') for k, v in SB.items()
       if k in ('USDT', 'USDC', 'DAI', 'USDE', 'FDUSD', 'PYUSD')}   # converter: the 6 big ones only (each adds pair pages); all of SB go to the crypto table


def cva(i):
    return A.get(i) or SBA.get(i)


def cv_assets(lang, n=None):
    n = n or (60 if lang in FULL else 40)
    cr = [i for i in ORDERED if A[i]['cat'] == 'crypto' and A[i].get('price') and has_page(lang, i)][:n]
    st = [i for i in ORDERED if A[i]['cat'] == 'stock' and A[i].get('price') and has_page(lang, i)][:10]
    return cr + [i for i in ('gold', 'silver') if i in A and has_page(lang, i)] + st + list(SBA)


def cv_ccys(lang):
    rates = FX.get('rates', {})
    return [c for c in CV_CCY.get(lang, ['USD']) if c == 'USD' or c in rates]


_CVP = {}


def cv_pairs(lang):
    if lang not in _CVP:
        _CVP[lang] = _cv_pairs(lang)
    return _CVP[lang]


def _cv_pairs(lang):
    """Local currency first and with the most assets (uk → UAH, pl → PLN...); other currencies get the top 10 + stablecoins."""
    cc = cv_ccys(lang)
    small = cv_assets(lang, 10)[:10] + ['gold'] + list(SBA)[:2]
    out = [(i, cc[0]) for i in cv_assets(lang)] + [(i, c) for c in cc[1:] for i in small if i in A or i in SBA]
    seen = set()
    return [x for x in out if not (x in seen or seen.add(x)) and not (x[0] in SBA and x[1] == 'USD')]


def _cvn(v):
    if v >= 1000:
        return _num(v, 0)
    if v >= 1:
        return _num(v, 2)
    if v <= 0:
        return '0'
    out = _num(v, max(2, min(10, 3 - int(math.floor(math.log10(v))))))
    dsep = NUMFMT[CUR_FMT[0]][1]
    return out.rstrip('0').rstrip(dsep) if dsep in out else out


def cv_slug(aid, c):
    return f'converter/{aid}-{c.lower()}'


def cv_page(lang, aid, c, ver):
    t, a = CV[lang], cva(aid)
    r = 1.0 if c == 'USD' else FX['rates'][c]
    v1 = a['price'] * r
    name, tk = nm(a, lang), a['tk']
    val = f'{_cvn(v1)} {c}'
    yc = year_chg(aid) if aid in A else None
    f = dict(name=name, tk=tk, c=c, v=val, chg=pct(a['chg']) if a.get('chg') is not None else '—', y=pct(yc) if yc is not None else '', d=UPDATED[:10])
    ans = t['ans'].format(**f) + (t['ans_y'].format(**f) if yc is not None else '')
    amts = [0.001, 0.01, 0.1, 0.5, 1, 2, 5, 10] if a['price'] >= 1000 else [1, 5, 10, 50, 100, 500, 1000, 10000] if a['price'] >= 1 else [100, 1000, 10000, 100000, 1000000, 10000000]
    fiat = [x * 10 ** max(0, round(math.log10(r))) for x in (10, 50, 100, 500, 1000, 5000, 10000)]
    t1 = ''.join(f'<tr><td class="l"><b>{_cvn(q)} {tk}</b></td><td class="num">{_cvn(q * v1)} {c}</td></tr>' for q in amts)
    t2 = ''.join(f'<tr><td class="l"><b>{_cvn(q)} {c}</b></td><td class="num">{_cvn(q / v1)} {tk}</td></tr>' for q in fiat)
    prs = cv_pairs(lang)
    oc = ''.join(f'<a class="chip" href="{url(lang, cv_slug(aid, x))}">{tk} → {x}</a>' for i, x in prs if i == aid and x != c)
    oa = ''.join(f'<a class="chip" href="{url(lang, cv_slug(i, c))}">{icon(cva(i))}{esc(cva(i)["tk"])} → {c}</a>' for i, x in prs if x == c and i != aid)
    fid, tid = ('st:' + a['tk'] if aid in SBA else aid), ('usd' if c == 'USD' else 'fx:' + c)
    tw = lambda h, rows: f'<div class="card"><h2>{esc(h)}</h2><table class="mt"><tbody>{rows}</tbody></table></div>'
    body = (f'<nav class="crumbs"><a href="{url(lang, "converter")}">{esc(HCONV[lang])}</a> / {tk} → {c}</nav>'
            f'<div class="ahead">{icon(a, True)}<div><h1>{esc(t["h1"].format(**f))}</h1></div></div>'
            f'<p class="cvbig"><b>1 {tk}</b> = <b class="big">{val}</b> <span class="{cls(a.get("chg") or 0)}">{f["chg"]}</span></p><p class="lead">{esc(ans)}</p>'
            + conv_box(lang, fid, tid, light=True)
            + f'<section class="section obpc">{tw(t["tab"].format(**f), t1)}{tw(t["rev"].format(**f), t2)}</section>'
            + (f'<p><a class="calc" href="{aurl(lang, aid)}">{esc(t["about"].format(**f))} →</a></p>' if aid in A else '')
            + (f'<section class="section"><h2>{esc(t["oth_c"].format(**f))}</h2><div class="chips">{oc}</div></section>' if oc else '')
            + f'<section class="section"><h2>{esc(t["oth_a"].format(**f))}</h2><div class="chips">{oa}</div></section>')
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": t['h1'].format(**f) + '?', "acceptedAnswer": {"@type": "Answer", "text": ans}}]}
    return noidx(shell(lang, cv_slug(aid, c), t['title'].format(**f) + ' | ' + BRAND, t['desc'].format(**f), body, dict(tool='converter', _sec='converter'), ver, [ld]))   # index slim-down 2026-12-08


def conv_box(lang, fid='btc', tid=None, light=False):
    X = TR[lang]['x']
    cr = [i for i in ORDERED if A[i]['cat'] == 'crypto']
    ot = [i for i in ORDERED if A[i]['cat'] != 'crypto']
    if light:   # pair pages: a short list keeps each page small
        cr, ot = cr[:80], [i for i in ot if i in ('gold', 'silver')] + [i for i in ot if A[i]['cat'] in ('stock', 'etf')][:40]
    fiat = ''.join(f'<option value="fx:{c}">{c}</option>' for c in FX.get('rates', {}))
    opts = (f'<optgroup label="Fiat" data-g="fiat"><option value="usd">US Dollar (USD)</option>{fiat}</optgroup>'
            f'<optgroup label="Crypto" data-g="crypto">' + ''.join(f'<option value="{i}">{esc(nm(A[i], lang))} ({esc(A[i]["tk"])})</option>' for i in cr) + '</optgroup>'
            + (f'<optgroup label="Stablecoins" data-g="stable">' + ''.join(f'<option value="st:{v["tk"]}" data-p="{v["price"]:.6g}">{esc(v["name"])} ({v["tk"]})</option>' for v in SBA.values()) + '</optgroup>' if SBA else '')
            + f'<optgroup label="Stocks, ETFs, metals" data-g="other">' + ''.join(f'<option value="{i}">{esc(nm(A[i], lang))} ({esc(A[i]["tk"])})</option>' for i in ot) + '</optgroup>')
    q = chr(34)
    return (f'<div class="card conv"><div class="cvrow"><label class="f">{X["conv_from"]}<div class="inp"><input id="cva" type="number" value="1" min="0" step="any"></div></label>'
            f'<label class="f">&nbsp;<div class="inp"><select id="cvf">{opts.replace(q + fid + q, q + fid + q + " selected", 1)}</select></div></label>'
            f'<button class="toggle" id="cvsw" aria-label="swap">⇄</button>'
            f'<label class="f">{X["conv_to"]}<div class="inp"><select id="cvt" data-def="{tid or LOCAL_CCY.get(lang, "usd")}">{opts}</select></div></label></div>'
            f'<div class="cvres" id="cvres"></div><div class="muted" id="cvrate"></div></div>')


def qconv(lang, aid):
    """Compact converter under every asset chart (owner 2026-11-23, CoinMarketCap-style «BTC to USD converter»): amount ⇄ value in
    the reader's currencies, live price from the index (app.js «quick converter»). ~1 KB per page."""
    a = A[aid]
    p0 = a.get('price')
    if not p0:
        return ''
    ccs = cv_ccys(lang)
    ccs = ccs + ([] if 'USD' in ccs else ['USD'])
    c0, tk, t = ccs[0], a['tk'], CV[lang]
    r = 1.0 if c0 == 'USD' else FX['rates'][c0]
    h = t['h1'].format(tk=esc(tk), c='{c}', name=esc(nm(a, lang)), v='')
    opts = ''.join(f'<option value="{c}">{c}</option>' for c in ccs)
    pair = cv_slug(aid, c0)
    more = url(lang, pair) if (aid, c0) in set(cv_pairs(lang)) else url(lang, 'converter')
    return (f'<section class="card qconv section" data-a="{aid}" data-p="{p0:.8g}" data-h="{h}"><div class="charthead"><h2>{h.replace("{c}", c0)}</h2>'
            f'<a class="calc" href="{more}">{esc(t["all"])} →</a></div><div class="qcv">'
            f'<label class="inp"><input type="number" inputmode="decimal" value="1" min="0" step="any" data-q="a" aria-label="{esc(tk)}"><span class="qtk">{icon(a)}{esc(tk)}</span></label>'
            f'<span class="qeq" aria-hidden="true">⇄</span>'
            f'<div class="inp"><input type="number" inputmode="decimal" min="0" step="any" data-q="c" value="{p0 * r:.6g}" aria-label="{c0}"><select aria-label="currency">{opts}</select></div></div></section>')


def cv_popular(lang):
    t = CV[lang]
    prs = cv_pairs(lang)
    out = ''
    for c in cv_ccys(lang):
        ch = ''.join(f'<a class="chip" href="{url(lang, cv_slug(i, x))}">{icon(cva(i))}{esc(cva(i)["tk"])} → {c}</a>' for i, x in prs if x == c)
        if ch:
            out += f'<h3 class="cvh">→ {c}</h3><div class="chips">{ch}</div>'
    # owner 2026-12-21: a wall of ~100 chips scared people — 8 popular pairs as tiles, the full list folded (links stay)
    c0 = cv_ccys(lang)[0]
    pref = ['btc', 'eth', 'gold', 'usdt', 'sol', 'nvda', 'aapl', 'xrp', 'ton', 'doge']
    cand = [(i, x) for i, x in prs if x == c0]
    top = (sorted([p_ for p_ in cand if p_[0] in pref], key=lambda p_: pref.index(p_[0])) + [p_ for p_ in cand if p_[0] not in pref])[:8]
    tiles = ''.join(f'<a class="cvtile" href="{url(lang, cv_slug(i, x))}">{icon(cva(i), True)}<span><b>{esc(cva(i)["tk"])} → {x}</b><small>{esc(nm(cva(i), lang))}</small></span></a>' for i, x in top)
    pop = {'uk': 'Популярні пари', 'ru': 'Популярные пары'}.get(lang, 'Popular pairs')
    return (f'<section class="section"><h2>{esc(pop)}</h2><div class="cvtiles">{tiles}</div>'
            f'<details class="cvall"><summary>{esc(t["all"])}</summary>{out}</details></section>') if out else ''


def tool(lang, slug, ver):
    S, X, u = TR[lang], TR[lang]['x'], TR[lang]['ui']
    loc = TV_LOC.get(lang, 'en')
    h1, d = {'screener': (X['scr_h1'], X['scr_d']), 'converter': (X['conv_h1'], X['conv_d']), 'calendar': (X['cal_h1'], X['cal_d']),
             'heatmap': (X['heat_h1'], X['heat_d']), 'news': (X['news_h1'], X['news_d'])}[slug]
    if slug == 'calendar':
        inner = '<div class="card">' + tvw('events', dict(colorTheme='light', isTransparent=True, width='100%', height='100%', locale=loc,
                                                           importanceFilter='0,1', countryFilter='us,eu,gb,cn,jp,de,ua'), 760) + '</div>'
    elif slug == 'heatmap':
        inner = ('<div class="card">' + tvw('stock-heatmap', dict(exchanges=[], dataSource='SPX500', grouping='sector', blockSize='market_cap_basic',
                                                                    blockColor='change', locale=loc, symbolUrl='', colorTheme='light', hasTopBar=True,
                                                                    isDataSetEnabled=True, isZoomEnabled=True, hasSymbolTooltip=True, width='100%', height='100%'), 640)
                 + '</div><div class="card section">' + tvw('crypto-coins-heatmap', dict(dataSource='Crypto', blockSize='market_cap_calc', blockColor='24h_close_change|5',
                                                                                         locale=loc, symbolUrl='', colorTheme='light', hasTopBar=True, isDataSetEnabled=True,
                                                                                         isZoomEnabled=True, hasSymbolTooltip=True, width='100%', height='100%'), 560) + '</div>')
    elif slug == 'screener':
        sc = dict(width='100%', height='100%', defaultColumn='overview', defaultScreen='general', showToolbar=True, colorTheme='light', locale=loc, isTransparent=True)
        inner = ('<div class="card">' + tvw('screener', dict(sc, market='america'), 620) + '</div><div class="card section">'
                 + tvw('screener', dict(sc, market='crypto', screener_type='crypto_mkt', displayCurrency='USD'), 620) + '</div>')
    elif slug == 'news':
        inner = '<div class="card">' + tvw('timeline', dict(feedMode='all_symbols', isTransparent=True, displayMode='regular', width='100%', height='100%',
                                                             colorTheme='light', locale=loc), 900) + '</div>'
    else:
        inner = (conv_box(lang) + cv_popular(lang) + calc_groups(lang, 'converter') +
                 f'<section class="card section"><h2>{X["xrates"]}</h2>'
                 + tvw('forex-cross-rates', dict(width='100%', height='100%', currencies=['EUR', 'USD', 'GBP', 'JPY', 'CHF', 'CNY', 'PLN', 'UAH', 'TRY'],
                                                 isTransparent=True, colorTheme='light', locale=loc), 420) + '</section>')
    body = f'<h1>{esc(h1)}</h1><p class="lead">{esc(d)}</p>{inner}'
    ttl = f'{h1} | {BRAND}'
    if slug == 'converter' and 'btc' in A:   # a live number in the search title (Search Console: converter pages get impressions, no clicks)
        _c = cv_ccys(lang)[0]
        _r = 1.0 if _c == 'USD' else FX['rates'].get(_c)
        if _r:
            ttl = f'{h1}: 1 BTC = {_cvn(A["btc"]["price"] * _r)} {_c} | {BRAND}'
            d = f'1 BTC = {_cvn(A["btc"]["price"] * _r)} {_c} ({UPDATED[:10]}). ' + d
    return shell(lang, slug, ttl, d, body, dict(tool=slug), ver)


# ---------------- blog ----------------
import re as _re  # noqa: E402


def load_posts(sub='blog'):
    posts = {}
    root = os.path.join(ROOT, 'content', sub)
    if not os.path.isdir(root):
        return posts
    for lang in sorted(os.listdir(root)):
        for fn in sorted(os.listdir(os.path.join(root, lang))):
            if not fn.endswith('.md'):
                continue
            posts.setdefault(lang, {})[fn[:-3]] = parse_post(open(os.path.join(root, lang, fn), encoding='utf-8').read())
    return posts


def parse_post(raw):
    """Markdown file with front matter -> meta dict (+ 'assets' list, 'body'). Also used by api/page.py for posts newer than the deploy."""
    meta, body = {}, raw
    if raw.startswith('---'):
        head, body = raw[3:].split('\n---', 1)
        for line in head.strip().splitlines():
            k, _, v = line.partition(':')
            v = v.strip()
            if len(v) > 1 and v[0] == v[-1] and v[0] in '"\'':   # YAML-style quoted value
                v = v[1:-1]
            meta[k.strip()] = v
    meta['assets'] = [x.strip() for x in meta.get('assets', '').split(',') if x.strip() in A]
    meta['body'] = body.strip()
    return meta


POSTS = load_posts()
PROFILES = load_posts('profiles')   # own asset profiles: content/profiles/<lang>/<asset id>.md
DESC = {f[:-5]: json.load(open(os.path.join(ROOT, 'data', 'desc', f), encoding='utf-8'))   # short localized descriptions: data/desc/<lang>.json {id: text}
        for f in (os.listdir(os.path.join(ROOT, 'data', 'desc')) if os.path.isdir(os.path.join(ROOT, 'data', 'desc')) else []) if f.endswith('.json')}
GLOSS = {f[:-5]: json.load(open(os.path.join(ROOT, 'data', 'glossary', f), encoding='utf-8'))   # memecoin glossary: data/glossary/<lang>.json [{id, t, d}]
         for f in (os.listdir(os.path.join(ROOT, 'data', 'glossary')) if os.path.isdir(os.path.join(ROOT, 'data', 'glossary')) else []) if f.endswith('.json')}
NEWS = load_posts('news')   # own news briefs: content/news/<lang>/<slug>.md


def rec_high(aid):
    """Record high (USD) and its date: crypto from CoinGecko (ath/athd), everything else = highest monthly close in our history
    (or today's price if higher). Used by the {{ath}}/{{athd}}/{{fromath}} shortcodes so analyses never show a stale record."""
    a = A[aid]
    if a.get('ath'):
        return a['ath'], a.get('athd') or ''
    cur = METRICS[aid]['price'] if aid in METRICS else None
    sa = STOCKATH.get(aid)   # owner 2026-12-02: real daily high, splits included; USD at today's rate (high / last close × price now)
    if sa and cur and sa[0] > 0 and sa[2] > 0:
        y = a.get('yahoo') or ''
        r = to_usd(sa[0], (STOCKSTATS.get(y) or {}).get('ccy') or sym_ccy(y)) or cur * sa[0] / sa[2]
        pm = max(a.get('p') or [0])
        if not pm or r <= pm * 1.5:   # guard against broken early Yahoo data (e.g. a 1997 spike): far above every monthly close → keep the monthly record
            return (cur, END + '-01') if cur > r else (r, sa[1])
    P = a.get('p') or []
    if not P:
        return None, ''
    i = max(range(len(P)), key=lambda k: P[k] or 0)
    if cur and cur > P[i]:
        return cur, END + '-01'
    return P[i], i2ym(ym2i(a['start']) + i) + '-01'


def sc_value(kind, args, lang, live=False):
    """Shortcodes give numbers computed from today's data, so articles stay current.
    live=True (article/profile bodies, owner 2026-11-22): price and the «$10 a day» results are live — app.js updates them
    on every price tick (units bought × live price), and the result links to the asset's calculator."""
    if kind == 'dcainv':
        yrs = int(args[0]) if args else 5
        return usd(simulate('btc', END_I - yrs * 12)['inv'])
    aid = args[0] if args else None
    if aid and aid not in A:
        return '—'
    yrs = int(args[1]) if len(args) > 1 else 5
    st = max(END_I - yrs * 12, ym2i(A[aid]['start'])) if aid else END_I - yrs * 12
    if kind in ('dca', 'dcaroi') and live:
        r = simulate(aid, st)
        lp = A[aid]['p'][-1]
        du = f'data-du="{r["val"] / lp:.10g}" data-dv="{r["inv"]:.2f}"' if lp else ''
        if kind == 'dca':
            return f'<a class="lvd" href="{aurl(lang, aid)}#calc" data-di="{aid}" data-u="{r["val"]:.2f}" {du}>{usd(r["val"])}</a>'
        return f'<span class="{cls(r["roi"])}" data-dr="{aid}" {du}>{pct(r["roi"])}</span>'
    if kind == 'dca':
        return usd(simulate(aid, st)['val'])
    if kind == 'dcaroi':
        return pct(simulate(aid, st)['roi'])
    if kind == 'dcainv':
        return usd(simulate(args[1] if len(args) > 1 and args[1] in A else 'btc', END_I - int(args[0]) * 12)['inv']) if args else '—'
    if kind in ('lump', 'lumproi'):
        k = A[aid]['p'][-1] / A[aid]['p'][min(st - ym2i(A[aid]['start']), len(A[aid]['p']) - 1)]
        return usd(1000 * k) if kind == 'lump' else pct(k - 1)
    if kind == 'ath':   # record high, refreshed every day (crypto: CoinGecko; others: highest monthly close in USD)
        v = rec_high(aid)[0]
        return price(v) if v else '—'
    if kind == 'athd':
        d = rec_high(aid)[1] or ''
        return mlabel(d[:7], lang, long=True) if len(d) >= 7 else '—'
    if kind == 'fromath':   # how far today's price is from the record high (owner 2026-11-23: never a plain-text number that goes stale)
        v = rec_high(aid)[0]
        cur = METRICS[aid]['price']
        if not v or not cur:
            return '—'
        c = min(0.0, cur / v - 1)
        return f'<span class="{cls(c)}">{pct(c)}</span>' if live else pct(c)
    if kind == 'mcap':   # market value today (crypto: CoinGecko; stocks: Yahoo via stockstats, in USD)
        v = A[aid].get('mcap') if A[aid]['cat'] == 'crypto' else (STOCKINFO.get(A[aid].get('yahoo') or '', {}) or {}).get('mcap')
        return big_usd(v) if v else '—'
    if kind == 'rank':   # place by market value among crypto (CoinGecko rank) or among our stocks
        if A[aid]['cat'] == 'crypto':
            return f"#{A[aid]['rank']}" if A[aid].get('rank') else '—'
        u = lc_universe()
        if aid not in u or not isinstance(u[aid], dict) or not u[aid].get('mcap'):
            return '—'
        m = u[aid]['mcap']
        return f"#{1 + sum(1 for k, x in u.items() if k != '__meta__' and isinstance(x, dict) and (x.get('mcap') or 0) > m)}"

    if kind == 'chg1y':   # price change over 12 months; live: live price vs the close 12 months ago
        P = A[aid]['p']
        if len(P) < 13 or not P[-13]:
            return '—'
        c = METRICS[aid]['price'] / P[-13] - 1
        return f'<span class="{cls(c)}" data-y0="{P[-13]:.10g}" data-yi="{aid}">{pct(c)}</span>' if live else pct(c)
    if kind == 'price':
        if live:
            return (f'<b class="lvp" data-p="{aid}">{price(METRICS[aid]["price"])}</b> '
                    f'<span class="{cls(METRICS[aid]["chg"])}" data-c="{aid}">{pct(METRICS[aid]["chg"])}</span>')
        return price(METRICS[aid]['price'])
    if kind == 'r':
        return pct(METRICS[aid]['r' + str(yrs)] if ('r' + str(yrs)) in METRICS[aid] else None)
    if kind == 'date':
        return mlabel(END, lang, long=True)
    return '—'


def sc_block(kind, args, lang):
    S = TR[lang]
    if kind == 'card' and args and args[0] in A:
        aid = args[0]; a = A[aid]; m = METRICS[aid]
        if m['r5'] is not None:
            pl, rv = S['p5'], m['r5']
        elif m['r1'] is not None:
            pl, rv = S['p1'], m['r1']
        else:
            pl, rv = S['p_since'].format(since=mlabel(a['start'], lang)), simulate(aid, ym2i(a['start']))['roi']
        return (f'<a class="card postcard" href="{aurl(lang, aid)}">{icon(a, True)}<div><b>{esc(nm(a, lang))}</b> <span class="badge">{esc(a["tk"])}</span>'
                f'<div class="muted">{S["stat"].format(p=pl)}: <b class="{cls(rv)}">{pct(rv)}</b> · {S["ui"]["price"]} <b data-p="{aid}">{price(m["price"])}</b></div></div>'
                f'<span class="calc">{S["ui"]["calc"]} →</span></a>')
    if kind == 'whales' and args:   # {{whales:BTC}} — live Hyperliquid whale box for that coin (owner 2026-11-28)
        c = args[0].strip()
        c = HL_K.get(c.upper(), c.upper()) if not c.startswith('k') else c
        return whale_box(lang, c)
    if kind == 'offer' and args:   # big honest offer box for ad landing pages (owner 2026-11-26): {{offer:<bonus item id>}}
        it = next((i for c in BONUS.get('countries', {}).values() for i in c.get('items', []) if i.get('id') == args[0]), None)
        if not it or not it.get('go'):
            return ''
        L = lambda d: (d or {}).get(lang) or (d or {}).get('en') or ''
        bn = L(it.get('banner')) or {}
        if isinstance(bn, str):
            bn = {}
        bn = (it.get('banner') or {}).get(lang) or (it.get('banner') or {}).get('en') or {}
        u = it.get('until') or ''
        OFT = {'uk': ('До кінця акції', 'дн.', 'Що потрібно'), 'ru': ('До конца акции', 'дн.', 'Что нужно'), 'en': ('Offer ends in', 'days', 'What you need')}.get(lang, ('Offer ends in', 'days', 'What you need'))
        cnt = (f'<div class="obcnt" data-until="{u}" data-w="{esc(OFT[1])}"><small>{esc(OFT[0])}</small><b>{esc(".".join(reversed(u.split("-"))))}</b></div>' if u else '')
        av = f'<span class="bav" style="background:{esc(it.get("c") or "#3a4150")}">{esc(it.get("a") or it["name"][0])}</span>'
        return (f'<div class="offerbig">{cnt}<div class="obh">{av}<b>{esc(it["name"])}</b></div>'
                f'<div class="obt">{esc(bn.get("t", ""))}</div><p>{esc(bn.get("d", ""))}</p>'
                + (f'<p class="obn"><b>{esc(OFT[2])}:</b> {esc(L(it.get("need")))}</p>' if it.get('need') else '')
                + f'<a class="btn obgo" href="/go/{it["go"]}?from=offer-{args[1] if len(args) > 1 else "post"}&l={lang}" target="_blank" rel="sponsored noopener">{esc(bn.get("cta", "→"))} ↗</a>'
                f'<small class="muted obnote">{esc(bn.get("note", ""))}</small></div>')
    if kind == 'table' and args:
        ids = [i for i in args[0].split(',') if i in A]
        yrs = int(args[1]) if len(args) > 1 else 5
        hh = f'<tr><th>{S["ui"]["asset"]}</th><th>{S["ui"]["invested"]}</th><th>DCA · {S["p" + str(yrs)] if "p" + str(yrs) in S else yrs}</th><th>{S["result"]}</th><th>{S["x"]["lump"].format(p=S.get("p" + str(yrs), yrs))}</th></tr>'
        rows = ''
        for i in ids:
            st = max(END_I - yrs * 12, ym2i(A[i]['start']))
            r = simulate(i, st)
            k = A[i]['p'][-1] / A[i]['p'][min(st - ym2i(A[i]['start']), len(A[i]['p']) - 1)]
            rows += (f'<tr><td class="a"><a href="{aurl(lang, i)}">{esc(nm(A[i], lang))}</a></td><td>{usd_h(r["inv"])}</td><td>{usd_h(r["val"])}</td>'
                     f'<td class="{cls(r["roi"])}">{pct(r["roi"])}</td><td>{usd(1000 * k)}</td></tr>')
        return f'<div style="overflow-x:auto"><table class="rt">{hh}{rows}</table></div>'
    return ''


def inline_md(s, lang):
    s = esc(s)
    s = _re.sub(r'\{\{(\w+)(?::([^}]*))?\}\}', lambda m: sc_value(m.group(1), (m.group(2) or '').split(':') if m.group(2) else [], lang, live=True), s)
    s = _re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = _re.sub(r'(?<!\*)\*(?!\s)(.+?)\*', r'<em>\1</em>', s)
    s = _re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{m.group(2).replace("{lang}", url(lang).rstrip("/"))}">{m.group(1)}</a>', s)
    return s


def load_guides(sub='guide'):
    out, root = {}, os.path.join(ROOT, 'content', sub)
    for fn in sorted(os.listdir(root)) if os.path.isdir(root) else []:
        if fn.endswith('.md'):
            raw = open(os.path.join(root, fn), encoding='utf-8').read()
            head, body = raw[3:].split('\n---', 1)
            meta = {k.strip(): v.strip() for k, _, v in (l.partition(':') for l in head.strip().splitlines())}
            meta['body'] = body.strip()
            out[fn[:-3]] = meta
    return out


GUIDE = load_guides()
POLICY = load_guides('policy')   # editorial policy: content/policy/<lang>.md
LEGAL = {'privacy': load_guides('privacy'), 'terms': load_guides('terms')}   # content/privacy|terms/<lang>.md (en, uk; other languages link to English)


def legal_url(lang, kind):
    return url(lang if lang in LEGAL[kind] else 'en', kind)


def legal_page(lang, kind, ver):
    g = LEGAL[kind][lang]
    body = f'<article class="art guide"><h1>{esc(g["title"])}</h1><p class="lead">{esc(g["description"])}</p><div class="artbody">{md(g["body"], lang)}</div></article>'
    return shell(lang, kind, f'{g["title"]} | {BRAND}', g['description'], body, {}, ver)


def pol_url(lang):
    return url(lang if lang in POLICY else 'en', 'editorial-policy')


def policy_page(lang, ver):
    g = POLICY[lang]
    body = f'<article class="art guide"><h1>{esc(g["title"])}</h1><p class="lead">{esc(g["description"])}</p><div class="artbody">{md(g["body"], lang)}</div></article>'
    org = {"@context": "https://schema.org", "@type": "Organization", "name": BRAND, "url": SITE + '/', "publishingPrinciples": SITE + url(lang, 'editorial-policy'),
           "logo": SITE + '/assets/icon-512.png', "sameAs": [u for _, u in SOCIAL]}
    return shell(lang, 'editorial-policy', f'{g["title"]} | {BRAND}', g['description'], body, {}, ver, [org])


RISK = ('low', 'medium', 'high')
STAT = ('live', 'expected', 'ended')


def act_facts(lang, m, src='activity'):
    a = ACT[lang]
    lv, st = dict(zip(RISK, a['lv'].split('|'))), dict(zip(STAT, a['st'].split('|')))
    r, sv = m.get('risk', 'medium'), m.get('status', 'live')
    rows = [(a['risk'], f'<span class="risk r-{r}">{esc(lv.get(r, r))}</span>'), (a['status'], f'<span class="ast s-{sv}">{esc(st.get(sv, sv))}</span>')]
    rows += [(a[k], esc(m[k])) for k in ('cost', 'time') if m.get(k)]
    go = ''
    if m.get('go'):
        go = (f'<a class="btn" href="/go/{esc(m["go"])}?from={src}&l={lang}" target="_blank" rel="sponsored nofollow noopener">{esc(m.get("go_label") or a["go"])} →</a>'
              f'<small class="muted">{esc(a["ad"])} <a href="{pol_url(lang)}">{esc(a["pol"])}</a></small>')
    return '<div class="card afacts">' + ''.join(f'<div><small>{k}</small><b>{v}</b></div>' for k, v in rows) + (f'<div class="ago">{go}</div>' if go else '') + '</div>'


def act_items(lang):
    for lg in (lang, 'en'):
        it = sorted([(k, m) for k, m in POSTS.get(lg, {}).items() if m.get('category') == 'activities'], key=lambda kv: kv[1].get('date', ''), reverse=True)
        it.sort(key=lambda kv: STAT.index(kv[1]['status']) if kv[1].get('status') in STAT else 0)   # live first, ended last
        if it:
            return lg, it
    return lang, []


# ---------------- best DCA portfolios ----------------
BP_SET = [('btc', {'btc': 1}), ('crypto', {'btc': .5, 'eth': .3, 'sol': .1, 'bnb': .1}), ('spy', {'spy': 1}), ('s6040', {'spy': .6, 'bnd': .4}),
          ('world', {'vt': 1}), ('tech', {'qqq': 1}), ('mag7', {k: 1 / 7 for k in ('aapl', 'msft', 'nvda', 'googl', 'amzn', 'meta', 'tsla')}),
          ('div', {'schd': 1}), ('mix', {'spy': .6, 'gold': .3, 'btc': .1}), ('metals', {'gold': .7, 'silver': .3})]


def bp_sets():
    out = [(k, {a: w for a, w in c.items() if a in A}) for k, c in BP_SET]
    for key, cat, extra in (('topc', 'crypto', lambda a: (a.get('rank') or 999) <= 100), ('tops', 'stock', lambda a: (STOCKINFO.get(a.get('yahoo') or '', {}) or {}).get('mcap', 0) >= 2e10)):
        best = sorted([i for i, a in A.items() if a['cat'] == cat and extra(a) and METRICS[i]['r5'] is not None], key=lambda i: -METRICS[i]['r5'])[:5]
        out.append((key, {i: .2 for i in best}))
    return [(k, c) for k, c in out if c and abs(sum(c.values()) - 1) < 1e-6]


def bp_sim(comp, years):
    st = END_I - years * 12
    if any(ym2i(A[a]['start']) > st for a in comp):
        return None
    inv = val = 0.0
    best = None
    for a, w in comp.items():
        r = simulate(a, st, AMOUNT * w)
        inv += r['inv']; val += r['val']
        if best is None or r['roi'] > best[1]:
            best = (a, r['roi'])
    return dict(inv=inv, val=val, roi=val / inv - 1, best=best)


def portfolios_page(lang, ver):
    t = BP[lang]
    sets = bp_sets()
    res = {k: {y: bp_sim(c, y) for y in (1, 3, 5, 10)} for k, c in sets}
    order = sorted(sets, key=lambda kc: -(res[kc[0]][5]['roi'] if res[kc[0]][5] else -9))
    rank = ''.join(f'<tr><td class="l"><b>{i + 1}. {esc(t[k])}</b>{" <small class=\"muted\">*</small>" if k in ("topc", "tops") else ""}</td>'
                   f'<td class="num">{usd(res[k][5]["inv"])}</td><td class="num"><b>{usd(res[k][5]["val"])}</b></td><td class="num"><span class="pill {cls(res[k][5]["roi"])}">{pct(res[k][5]["roi"])}</span></td></tr>'
                   for i, (k, c) in enumerate([kc for kc in order if res[kc[0]][5]]))
    cards = []
    for k, c in order:
        chips = ''.join(f'<a class="bpa" href="{url(lang, a)}">{icon(A[a])}<span>{esc(A[a]["tk"])} {w * 100:.0f}%</span></a>' for a, w in sorted(c.items(), key=lambda x: -x[1]))
        rows = ''.join(f'<tr><td class="l">{t["yrs"].format(n=y)}</td><td class="num">{usd_h(r["inv"])}</td><td class="num"><b>{usd_h(r["val"])}</b></td>'
                       f'<td class="num"><span class="pill {cls(r["roi"])}">{pct(r["roi"])}</span></td>'
                       f'<td class="num hide-sm">{esc(A[r["best"][0]]["tk"])} {pct(r["best"][1])}</td></tr>' for y in (1, 3, 5, 10) if (r := res[k][y]))
        cards.append(f'<section class="card bpc"><h2><a href="{url(lang, "portfolios/" + k)}">{esc(t[k])}</a></h2><div class="bpcomp">{chips}</div>'
                     f'<div class="tw"><table class="mt"><thead><tr><th class="l"></th><th>{esc(t["inv"])}</th><th>{esc(t["val"])}</th><th>{esc(t["roi"])}</th><th class="hide-sm">{esc(t["best_asset"])}</th></tr></thead><tbody>{rows}</tbody></table></div>'
                     + (f'<p class="muted bpnote">* {esc(t["hind"])}</p>' if k in ('topc', 'tops') else '')
                     + f'<a class="btn ghost bpmore" href="{url(lang, "portfolios/" + k)}">{esc(BPD[lang]["more"])}</a></section>')
    body = (f'<h1>{esc(t["h1"])}</h1><p class="lead">{esc(t["d"])}</p>'
            f'<p class="muted bpnote">{esc(t["how"])}</p><div class="bpgrid section">{"".join(cards)}</div><p class="muted" style="font-size:13px">{esc(t["na"])}</p>')
    return shell(lang, 'portfolios', f'{t["h1"]} | {BRAND}', t['d'], body, {}, ver)


def bp_path(comp, st):
    """Monthly invested / value of a DCA portfolio from month index st to the end; per-asset final results."""
    months = list(range(st, END_I + 1))
    inv = [0.0] * len(months); val = [0.0] * len(months); per = {}
    for a, w in comp.items():
        P = A[a]; s0 = ym2i(P['start']); amt = AMOUNT * w; u = ii = 0.0
        last = len(P['p']) - 1   # an asset whose data ends before END_I (e.g. MOEX unreachable) holds its last price
        anniv = (END_I - st) % 12 == 0
        for j, i in enumerate(months):
            c = amt * (per_month(i) - (END_DAY if anniv and j == 0 else 0))
            px = P['p'][min(i - s0, last)]
            u += c / px; ii += c
            val[j] += u * px
        per[a] = dict(inv=ii, val=u * P['p'][min(END_I - s0, last)])
    # cumulative invested (all assets)
    tot = 0.0
    for j, i in enumerate(months):
        tot += AMOUNT * (per_month(i) - (END_DAY if (END_I - st) % 12 == 0 and j == 0 else 0))
        inv[j] = tot
    return months, inv, val, per


def portfolio_detail(lang, k, comp, ver):
    t, d, S = BP[lang], BPD[lang], TR[lang]
    res = {y: bp_sim(comp, y) for y in (1, 3, 5, 10)}
    yrs = 5 if res[5] else (3 if res[3] else 1)
    st = END_I - yrs * 12
    months, inv, val, per = bp_path(comp, st)
    r = res[yrs]
    name = t[k]
    lead = d['dlead'].format(n=yrs, yr=TT[lang]['yr'], inv=f'<b>{usd_h(r["inv"])}</b>', val=f'<b>{usd_h(r["val"])}</b>', roi=f'<span class="{cls(r["roi"])}">{pct(r["roi"])}</span>')
    profit = sum(max(0, x['val'] - x['inv']) for x in per.values()) or 1
    rows = ''
    for a, w in sorted(comp.items(), key=lambda x: -(per[x[0]]['val'] - per[x[0]]['inv'])):
        x = per[a]; roi = x['val'] / x['inv'] - 1 if x['inv'] else 0
        sh = max(0, x['val'] - x['inv']) / profit
        rows += (f'<tr><td class="l"><a class="asset" href="{aurl(lang, a)}">{icon(A[a])}<span><span class="nm">{esc(nm(A[a], lang))}</span><span class="tk">{esc(A[a]["tk"])}</span></span></a></td>'
                 f'<td class="num">{w * 100:.0f}%</td><td class="num hide-sm">{usd_h(x["inv"])}</td><td class="num"><b>{usd_h(x["val"])}</b></td>'
                 f'<td class="num"><span class="pill {cls(roi)}">{pct(roi)}</span></td><td class="num hide-sm">{sh * 100:.0f}%</td></tr>')
    comp_tbl = (f'<div class="tw"><table class="mt"><thead><tr><th class="l"></th><th>{esc(d["weight"])}</th><th class="hide-sm">{esc(t["inv"])}</th><th>{esc(t["val"])}</th>'
                f'<th>{esc(t["roi"])}</th><th class="hide-sm">{esc(d["share"])}</th></tr></thead><tbody>{rows}</tbody></table></div>')
    res_rows = ''.join(f'<tr><td class="l">{t["yrs"].format(n=y)}</td><td class="num">{usd_h(x["inv"])}</td><td class="num"><b>{usd_h(x["val"])}</b></td>'
                       f'<td class="num"><span class="pill {cls(x["roi"])}">{pct(x["roi"])}</span></td></tr>' for y in (1, 3, 5, 10) if (x := res[y]))
    res_tbl = f'<div class="tw"><table class="mt"><thead><tr><th class="l"></th><th>{esc(t["inv"])}</th><th>{esc(t["val"])}</th><th>{esc(t["roi"])}</th></tr></thead><tbody>{res_rows}</tbody></table></div>'
    # chart
    W, H, L, R, T_, B = 720, 260, 8, 78, 12, 26
    mx = max(max(val), max(inv)) * 1.05 or 1
    X = lambda j: L + (W - L - R) * j / max(1, len(months) - 1)
    Y = lambda v: T_ + (H - T_ - B) * (1 - v / mx)
    line = lambda arr: ' '.join(f'{X(j):.1f},{Y(v):.1f}' for j, v in enumerate(arr))
    grid = ''.join(f'<line x1="{L}" x2="{W - R}" y1="{Y(mx * g / 4):.1f}" y2="{Y(mx * g / 4):.1f}" class="g"/><text x="{W - R + 6}" y="{Y(mx * g / 4) + 4:.1f}">{esc(usd(mx * g / 4))}</text>' for g in range(5))
    grid += ''.join(f'<text x="{X(j):.1f}" y="{H - 6}" text-anchor="middle">{i // 12}</text>' for j, i in enumerate(months) if i % 12 == 0)
    up = val[-1] >= inv[-1]
    col = '#16a34a' if up else '#dc2626'
    chart = (f'<svg viewBox="0 0 {W} {H}" class="bpchart" role="img" aria-label="{esc(d["chart"])}">{grid}'
             f'<polygon points="{X(0):.1f},{H - B} {line(val)} {X(len(val) - 1):.1f},{H - B}" fill="{col}" opacity=".1"/>'
             f'<polyline points="{line(val)}" fill="none" stroke="{col}" stroke-width="2.5" stroke-linejoin="round"/>'
             f'<polyline points="{line(inv)}" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 5"/></svg>'
             f'<div class="glg"><span><i style="background:{col}"></i>{esc(t["val"])}</span><span><i class="cl"></i>{esc(t["inv"])}</span></div>')
    # why: contributors + deepest drop of the portfolio's return (value / invested)
    ratio = [v / i if i else 1 for v, i in zip(val, inv)]
    peak, dd, ddm = ratio[0], 0.0, months[0]
    for j, x in enumerate(ratio):
        peak = max(peak, x)
        if x / peak - 1 < dd:
            dd, ddm = x / peak - 1, months[j]
    srt = sorted(per.items(), key=lambda kv: -(kv[1]['val'] - kv[1]['inv']))
    why = []
    if len(comp) > 1:
        a0, x0 = srt[0]; aL, xL = srt[-1]
        why.append(d['contrib'].format(a=nm(A[a0], lang), p=f'{max(0, x0["val"] - x0["inv"]) / profit * 100:.0f}%', r=pct(x0['val'] / x0['inv'] - 1)))
        why.append(d['weak'].format(a=nm(A[aL], lang), r=pct(xL['val'] / xL['inv'] - 1)))
    if dd < -0.05:
        why.append(d['dd'].format(d=pct(dd), m=mlabel(i2ym(ddm), lang)))
    idea = BP_IDEA.get(lang, {}).get(k)
    li = lambda xs: '<ul>' + ''.join(f'<li>{esc(x)}</li>' for x in xs) + '</ul>'
    chips = ''.join(f'<a class="bpa" href="{aurl(lang, a)}">{icon(A[a])}<span>{esc(A[a]["tk"])} {w * 100:.0f}%</span></a>' for a, w in sorted(comp.items(), key=lambda x: -x[1]))
    others = ''.join(f'<a class="bpa" href="{url(lang, "portfolios/" + kk)}"><span>{esc(t[kk])}</span></a>' for kk, _ in bp_sets() if kk != k)
    h1 = d['dh1'].format(name=name)
    body = (f'<p class="crumbs"><a href="{url(lang, "portfolios")}">{esc(d["back"])}</a></p><h1>{esc(h1)}</h1><p class="lead">{lead}</p><div class="bpcomp">{chips}</div>'
            + (f'<div class="card awarn">⚠️ {esc(d["hind"])}</div>' if k in ('topc', 'tops') else '')
            + (f'<section class="card section"><h2>💡 {esc(d["idea"])}</h2><p>{esc(idea)}</p></section>' if idea else '')
            + f'<section class="card section"><h2>{esc(d["chart"])}</h2>{chart}</section>'
            f'<div class="cols2 section"><section class="card"><h2>{esc(d["comp"])}</h2>{comp_tbl}</section><section class="card"><h2>{esc(d["res"])}</h2>{res_tbl}</section></div>'
            + (f'<section class="card section"><h2>🔍 {esc(d["why"])}</h2>{li(why)}</section>' if why else '')
            + f'<div class="cols2 section"><section class="card"><h2>✅ {esc(d["good"])}</h2>{li([d["g1"], d["g2"], d["g3"]])}</section>'
            f'<section class="card"><h2>⚠️ {esc(d["risks"])}</h2>{li([d["r1"], d["r2"], d["r3"]])}</section></div>'
            f'<p><a class="btn" href="{url(lang, "compare")}?sel={",".join(comp)}">⇅ {esc(d["try"])}</a></p>'
            f'<p class="muted bpnote">{esc(t["how"])}</p><section class="section"><h2>{esc(t["h1"].split(":")[0])}</h2><div class="bpcomp">{others}</div></section>')
    desc = _re.sub(r'<[^>]+>', '', lead)
    return shell(lang, 'portfolios/' + k, f'{h1} | {BRAND}', desc, body, {}, ver)


def activities_page(lang, ver):
    a = ACT[lang]
    lg, items = act_items(lang)
    lv, st = dict(zip(RISK, a['lv'].split('|'))), dict(zip(STAT, a['st'].split('|')))
    cards = ''.join(
        f'<a class="card post act" href="{url(lg, "blog/" + k)}">'
        + (f'<img class="thumb" src="{cover("blog", lg, k)}" alt="" width="600" height="315" loading="lazy">' if cover('blog', lg, k) else '')
        + f'<div class="muted"><span class="ast s-{m.get("status", "live")}">{esc(st.get(m.get("status", "live"), ""))}</span> <span class="risk r-{m.get("risk", "medium")}">{esc(a["risk"])}: {esc(lv.get(m.get("risk", "medium"), ""))}</span></div>'
        f'<h2>{esc(post_meta_title(m, lg))}</h2><p>{esc(post_meta_title(dict(title=m.get("description", "")), lg))}</p>'
        + (f'<div class="muted">{esc(a["cost"])}: {esc(m["cost"])}' + (f' · {esc(a["time"])}: {esc(m["time"])}' if m.get('time') else '') + '</div>' if m.get('cost') else '') + '</a>'
        for k, m in items)
    note = f'<p class="muted">{esc(a["en_note"])}</p>' if lg != lang else ''
    pmna = (f'<div class="card awarn" id="pmna" hidden>🌍 {esc(a["pmna"])}</div>'
            '<script>if(/[?&]pm=unavailable/.test(location.search))document.getElementById("pmna").hidden=false</script>')
    body = (f'<h1>{esc(a["h1"])}</h1><p class="lead">{esc(a["d"])}</p>{pmna}<div class="card awarn">⚠️ {esc(a["warn"])}</div>{note}'
            f'<div class="posts">{cards}</div><p class="muted" style="font-size:13px">{esc(a["ad"])} <a href="{pol_url(lang)}">{esc(a["pol"])}</a></p>')
    return shell(lang, 'activities', f'{a["h1"]} | {BRAND}', a['d'], body, {}, ver)


def guide_meta(lang):
    return GUIDE.get(lang) or GUIDE.get('en') or {}


def guide_page(lang, ver):
    g = GUIDE[lang]
    html = md(g['body'].replace('{n}', f'{len(A):,}'.replace(',', ' ' if lang != 'en' else ',')), lang)
    toc = []
    def anchor(m):
        t = _re.sub(r'<[^>]+>', '', m.group(1))
        sid = _re.sub(r'[^\w]+', '-', t.lower(), flags=_re.U).strip('-')[:50] or f's{len(toc)}'
        toc.append((sid, t))
        return f'<h2 id="{sid}">{m.group(1)}</h2>'
    html = _re.sub(r'<h2>(.*?)</h2>', anchor, html)
    nav = '<nav class="card gtoc">' + ''.join(f'<a href="#{i}">{esc(t)}</a>' for i, t in toc) + '</nav>'
    body = f'<article class="art guide"><h1>{esc(g["title"])}</h1><p class="lead">{esc(g["description"])}</p>{nav}<div class="artbody">{html}</div></article>'
    return shell(lang, 'guide', f'{g["title"]} | {BRAND}', g['description'], body, {}, ver)


def _md_table(rows, lang):
    cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows]
    if len(cells) >= 2 and all(_re.fullmatch(r':?-{2,}:?', c) for c in cells[1]):
        head, body = cells[0], cells[2:]
    else:
        head, body = None, cells
    th = ('<thead><tr>' + ''.join(f'<th>{inline_md(c, lang)}</th>' for c in head) + '</tr></thead>') if head else ''
    tb = ''.join('<tr>' + ''.join(f'<td>{inline_md(c, lang)}</td>' for c in r) + '</tr>' for r in body)
    return f'<div class="tw"><table class="rt mdt">{th}<tbody>{tb}</tbody></table></div>'


def md(text, lang):
    out, para, lst, ltag, quote, tbl = [], [], [], None, [], []
    def flush():
        nonlocal para, lst, ltag
        if tbl:
            out.append(_md_table(tbl, lang)); tbl.clear()
        if para:
            out.append('<p>' + inline_md(' '.join(para), lang) + '</p>'); para = []
        if lst:
            out.append(f'<{ltag}>' + ''.join(f'<li>{inline_md(x, lang)}</li>' for x in lst) + f'</{ltag}>'); lst = []
    for line in text.splitlines():
        s = line.strip()
        bm = _re.fullmatch(r'\{\{(card|table|offer|whales):([^}]*)\}\}', s)
        if quote and not s.startswith('>'):
            out.append(f'<blockquote>{md(chr(10).join(quote), lang)}</blockquote>' if len(quote) > 1 else f'<blockquote>{inline_md(quote[0], lang)}</blockquote>'); quote.clear()
        if not s:
            flush(); continue
        if s.startswith('|') and s.endswith('|'):   # markdown table row
            if para or lst:
                flush()
            tbl.append(s); continue
        if tbl:
            flush()
        if bm:
            flush(); out.append(sc_block(bm.group(1), bm.group(2).split(':'), lang)); continue
        im = _re.fullmatch(r'!\[([^\]]*)\]\((/assets/img/[\w.-]+)\)', s)   # screenshot: ![caption](/assets/img/x.webp) (content/img/)
        if im:
            flush(); out.append(f'<figure class="shot"><img src="{im.group(2)}" alt="{esc(im.group(1))}" loading="lazy"><figcaption>{esc(im.group(1))}</figcaption></figure>'); continue
        h = _re.match(r'(#{2,3})\s+(.*)', s)
        if h:
            flush(); lv = len(h.group(1)); out.append(f'<h{lv}>{inline_md(h.group(2), lang)}</h{lv}>'); continue
        if s.startswith('>'):
            flush(); quote.append(s[1:].strip()); continue
        li = _re.match(r'(-|\d+\.)\s+(.*)', s)
        if li:
            if para:
                flush()
            ltag = 'ul' if li.group(1) == '-' else 'ol'
            lst.append(li.group(2)); continue
        if lst:
            flush()
        para.append(s)
    flush()
    if quote:
        out.append(f'<blockquote>{md(chr(10).join(quote), lang)}</blockquote>' if len(quote) > 1 else f'<blockquote>{inline_md(quote[0], lang)}</blockquote>'); quote.clear()
    return '\n'.join(out)


def post_meta_title(meta, lang):
    return _re.sub(r'\{\{(\w+)(?::([^}]*))?\}\}', lambda m: sc_value(m.group(1), (m.group(2) or '').split(':') if m.group(2) else [], lang), meta['title'])


def _hdate(v, lang):
    """2026-11-22T12:00:00Z → 22.11.2026 (en: Nov 22, 2026) for visible dates (owner 2026-12-22 audit: raw ISO dates on blog cards)."""
    v = str(v or '')[:10]
    try:
        d_ = __import__('datetime').date.fromisoformat(v)
    except ValueError:
        return v
    return d_.strftime('%b %d, %Y').replace(' 0', ' ') if lang == 'en' else d_.strftime('%d.%m.%Y')


def blog_index(lang, ver):
    X = TR[lang]['x']
    items = sorted(POSTS.get(lang, {}).items(), key=lambda kv: kv[1].get('date', ''), reverse=True)
    cl = NW[lang]['cats'].split('|')
    cmap = dict(zip(('analytics', 'guides', 'reports'), cl[1:]), ai=AIS[lang]['nav'], activities=ACT[lang]['nav'], learn=LRN[lang]['nav'])
    cats = [c for c in ('analytics', 'ai', 'learn', 'activities', 'guides', 'reports') if any(m.get('category', 'analytics') == c for _, m in items)]
    tabs = (f'<div class="seg nchips" id="bcats"><button class="on" data-c="">{esc(cl[0])}</button>' + ''.join(f'<button data-c="{c}">{esc(cmap[c])}</button>' for c in cats) + '</div>') if len(cats) > 1 else ''
    cards = ''.join(
        f'<a class="card post" data-c="{m.get("category", "analytics")}" href="{url(lang, "blog/" + slug)}">'
        + (f'<img class="thumb" src="{cover("blog", lang, slug)}" alt="" width="600" height="315" loading="lazy">' if cover('blog', lang, slug) else '') + f'<div class="muted"><span class="badge">{esc(cmap.get(m.get("category", "analytics"), ""))}</span> {esc(_hdate(m.get("date", ""), lang))}</div><h2>{esc(post_meta_title(m, lang))}</h2>'
        f'<p>{esc(post_meta_title(dict(title=m.get("description", "")), lang))}</p>'
        + ''.join(f'<span class="badge">{esc(A[i]["tk"])}</span> ' for i in m['assets']) + '</a>' for slug, m in items)
    body = f'<h1>{esc(NW[lang]["i_nav"])}</h1><p class="lead">{esc(X["blog_d"])}</p>{tabs}<div class="posts" data-per="20">{cards}</div>'
    return shell(lang, 'blog', X['blog_h1'] + ' | ' + BRAND, X['blog_d'], body, {}, ver)


def blog_post(lang, slug, ver):
    S, X = TR[lang], TR[lang]['x']
    m = POSTS[lang][slug]
    title = post_meta_title(m, lang)
    desc = post_meta_title(dict(title=m.get('description', '')), lang)
    html_body = fold_sources(md(m['body'], lang), lang)
    by_me = (m.get('author') or '').strip().lower() == AUTHOR['id']   # front matter «author: aleksdu» = a signed article
    rel = [s for s in POSTS.get(lang, {}) if s != slug][:3]
    rel_html = ''.join(f'<a class="card post" href="{url(lang, "blog/" + s)}"><h3>{esc(post_meta_title(POSTS[lang][s], lang))}</h3></a>' for s in rel)
    cards = ''.join(sc_block('card', [i], lang) for i in m['assets'][:4])
    w = S['w']
    cv = cover('blog', lang, slug)
    crumb = ((url(lang, 'activities'), ACT[lang]['nav']) if m.get('category') == 'activities' else
             (url(lang, 'learn'), '🎓 ' + LRN[lang]['nav']) if m.get('category') == 'learn' else (url(lang, 'blog'), NW[lang]['i_nav']))
    nxt = ''
    _tr = 'crypto' if m.get('track') == 'safety' else m.get('track')
    if m.get('category') == 'learn' and _tr in TRACKS:   # «Next lesson» inside the same track (folder)
        seq = [x[0] for x in lessons(lang)[_tr]]
        k = seq.index(slug) if slug in seq else -1
        if 0 <= k < len(seq) - 1:
            nm_ = post_meta_title(POSTS[lang][seq[k + 1]], lang)
            nxt = f'<a class="card lnext" href="{url(lang, "blog/" + seq[k + 1])}"><span class="muted">{esc(LRN[lang]["next"])} →</span><b>{esc(nm_)}</b></a>'
        nxt += f'<p><a class="chip" href="{url(lang, "learn")}">🎓 {esc(LRN[lang]["back"])}</a></p>'
    body = (f'<nav class="crumbs"><a href="{crumb[0]}">{crumb[1]}</a></nav><article class="art"><h1>{esc(title)}</h1>'
            + read_time(lang, m['body'])   # owner 2026-12-21: no author card on top, only the reading time
            + (f'<img class="cover" src="{cv}" alt="" width="1200" height="630">' if cv else '') +
            f'<div class="muted byline">{esc(_hdate(m.get("date", ""), lang))}' + (f' · {S["updated"]} {esc(_hdate(m.get("updated") or UPDATED, lang))}' if str(m.get("updated") or UPDATED)[:10] != str(m.get("date", ""))[:10] else '') + '</div>'
            + (act_facts(lang, m) + f'<div class="card awarn">⚠️ {esc(ACT[lang]["warn"])}</div>' if m.get('category') == 'activities' else '') + f'<details class="atoc" hidden><summary>{esc(ARTX.get(lang, ARTX["en"])[1])}</summary></details><div class="artw"><div class="artbody">{html_body}</div><aside class="anltoc" data-h="{esc(ARTX.get(lang, ARTX["en"])[1])}" hidden></aside></div>{nxt}{track_block(lang, m["assets"])}{nl_block(lang, 'blog')}{ed_line(lang)}</article>'
            f'{poll_block(lang)}'   # owner 2026-12-21: repeated asset cards, «Start DCA» banner and «Follow us» card removed under articles
            + (f'<section class="section"><h2>{X["related"]}</h2><div class="posts">{rel_html}</div></section>' if rel else ''))
    jsonld = [{"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "inLanguage": S['loc'],
               "datePublished": m.get('date'), "dateModified": UPDATED, "mainEntityOfPage": SITE + url(lang, 'blog/' + slug),
               "author": author_ld(lang) if by_me else {"@type": "Organization", "name": "WhatIfStack Research", "url": SITE + url(lang if lang in ABOUT else 'en', 'about')}, "editor": author_ld(lang),
               "publisher": {"@type": "Organization", "name": BRAND, "logo": {"@type": "ImageObject", "url": SITE + '/assets/icon-512.png'}}}]
    if cv:
        jsonld[0]['image'] = [SITE + cv]
    return shell(lang, 'blog/' + slug, title, desc, body, dict({'_og': cv} if cv else {}, _sec='activities' if m.get('category') == 'activities' else None), ver, jsonld)


def reader_page(lang, ver):
    """/<lang>/read/?k=news|blog&s=<slug>: shows a fresh post from data/feed (GitHub raw) before the next deploy builds its page."""
    body = (f'<nav class="crumbs"><a href="{url(lang, "news")}">{esc(NW[lang]["n_nav"])}</a></nav>'
            f'<article class="art" id="reader"><p class="muted">…</p></article>')
    return shell(lang, 'read', BRAND, BRAND, body, {'read': 1}, ver).replace(
        '<link rel="canonical"', '<meta name="robots" content="noindex, follow"><link rel="canonical"', 1)


def rfc822(d):
    """'2026-11-16' -> 'Mon, 16 Nov 2026 08:00:00 +0000' (RSS readers, Pinterest, Flipboard and Google News need RFC-822 dates)."""
    import email.utils, datetime as _dt
    try:
        y, m, dd = map(int, d[:10].split('-'))
        return email.utils.format_datetime(_dt.datetime(y, m, dd, 8, 0, tzinfo=_dt.timezone.utc))
    except Exception:
        return ''


def rss(lang):
    """Blog feed per language: valid RSS 2.0 with cover image per item (Pinterest auto-pins, Flipboard, Feedly, Substack/Medium imports)."""
    X = TR[lang]['x']
    items = sorted(POSTS.get(lang, {}).items(), key=lambda kv: kv[1].get('date', ''), reverse=True)[:50]
    self_u = SITE + url(lang, 'blog') + 'rss.xml'
    it = ''
    for s, m in items:
        link = SITE + url(lang, 'blog/' + s)
        cv = cover('blog', lang, s)
        img = (f'<enclosure url="{SITE + cv}" length="0" type="image/jpeg"/><media:content url="{SITE + cv}" medium="image" type="image/jpeg" width="1200" height="630"/>') if cv else ''
        it += (f'<item><title>{esc(post_meta_title(m, lang))}</title><link>{link}</link><guid isPermaLink="true">{link}</guid>'
               f'<pubDate>{rfc822(m.get("date", ""))}</pubDate>'
               + ''.join(f'<category>{esc(c)}</category>' for c in [m.get('category', '')] if c)
               + f'<description>{esc(post_meta_title(dict(title=m.get("description", "")), lang))}</description>{img}</item>')
    last = rfc822(items[0][1].get('date', '')) if items else ''
    return (f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:media="http://search.yahoo.com/mrss/"><channel><title>{esc(X["blog_h1"])} | {BRAND}</title>'
            f'<link>{SITE + url(lang, "blog")}</link><atom:link href="{self_u}" rel="self" type="application/rss+xml"/><description>{esc(X["blog_d"])}</description>'
            f'<language>{TR[lang]["loc"]}</language><lastBuildDate>{last}</lastBuildDate><image><url>{SITE}/assets/og.jpg</url><title>{esc(X["blog_h1"])} | {BRAND}</title><link>{SITE + url(lang, "blog")}</link></image>{it}</channel></rss>')


def news_sitemap():
    """Google News sitemap: timely posts (not evergreen guides) and news briefs from the last 2 days, all languages (Google News only reads 48 h)."""
    import datetime as _dt
    cut = (_dt.date.fromisoformat(UPDATED[:10]) - _dt.timedelta(days=2)).isoformat()
    rows = []
    for kind, src in (('blog', POSTS), ('news', NEWS)):
        for lang, posts in src.items():
            if lang not in TR or lang not in GOOGLE_LANGS:   # Google News sitemap: Google languages only (2026-12-14)
                continue
            for s, m in posts.items():
                d = m.get('date', '')[:10]
                if d >= cut and m.get('category') not in ('guides', 'activities') and has_page(lang, kind + '/' + s):
                    rows.append(f'<url><loc>{SITE + url(lang, kind + "/" + s)}</loc><news:news><news:publication><news:name>{BRAND}</news:name>'
                                f'<news:language>{TR[lang]["loc"].split("-")[0]}</news:language></news:publication><news:publication_date>{d}</news:publication_date>'
                                f'<news:title>{esc(post_meta_title(m, lang))}</news:title></news:news></url>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n'
            + '\n'.join(rows) + '\n</urlset>')


# ---------------- build ----------------
def main():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(OUT)
    css = open(os.path.join(ROOT, 'src/style.css'), encoding='utf-8').read()
    js = open(os.path.join(ROOT, 'src/app.js'), encoding='utf-8').read()
    ref = open(os.path.join(ROOT, 'src/ref.js'), encoding='utf-8').read()
    dv = h8(json.dumps(market['assets'], sort_keys=True))
    idx, SPK = [], {}
    for aid in ORDERED:
        a, m = A[aid], METRICS[aid]
        e = dict(i=aid, n=nm(a, 'uk'), t=a['tk'], c=a['cat'], o=ORD[aid], pr=m['price'], ch=m['chg'],
                 r1=m['r1'], r3=m['r3'], r5=m['r5'], sp=[float(f'{v:.4g}') if isinstance(v, (int, float)) else v for v in (m['spark'] or [])] or None, s=a['start'])
        if nm(a, 'en') != e['n']:
            e['ne'] = nm(a, 'en')
        if a.get('logo'):
            e['l'] = 1 if a['logo'] == f'/assets/logo/{aid}.webp' else a['logo']   # 1 = standard path (expanded in app.js)
        if a.get('cat') in ('metal', 'cmd') and a.get('yahoo') in METAL_IC:
            e['mi'] = list(METAL_IC[a['yahoo']])
        if aid in ALIAS:
            e['al'] = ALIAS[aid]
        if aid in HOME_POS:
            e['h'] = HOME_POS[aid]   # missing = 9999 (app.js)
        if a.get('yahoo') in ('HG=F', 'ALI=F'):
            e['u'] = 1   # copper/aluminum are quoted per lb / tonne, not per oz
        if a.get('binance') or (a['cat'] == 'crypto' and a.get('src') in ('yahoo', 'binance')):   # pinned coins (ETH…) have src=binance but no symbol
            e['bn'] = 1
        elif a['cat'] == 'crypto' and a.get('src') in ('gate', 'mexc', 'okx', 'bybit'):
            e['x'] = a['src'][0] if a['src'] != 'bybit' else 'y'   # live price from that exchange (app.js: WebSocket g/o/y, MEXC via /api/quote?mx=)
        elif a['cat'] == 'crypto' and a.get('src') in ('coingecko', 'cg-spot'):
            v = VENUES.get(a.get('cgid') or '') or {}
            if v.get('x') in TV_EX:
                e['x'], e['xs'] = {'kucoin': 'k', 'bitget': 'b', 'htx': 'h', 'bingx': 'n'}[v['x']], v['s']   # polled via /api/quote?xt=
            elif v.get('dex'):
                e['x'], e['xs'] = 'd', '/'.join(v['dex'])   # DEX pool price via /api/chart?dex=pool
        if a['cat'] == 'stock' and _DUAL.get(a.get('tk')):   # one company listed twice (SHOP + SHOP.TO): say which exchange
            e['xl'] = XCH_LABEL.get(a['yahoo'].rsplit('.', 1)[1] if '.' in a['yahoo'] else '', 'US')
        if a['cat'] in ('stock', 'etf', 'metal', 'cmd') and a.get('yahoo') and not any(ch in a['yahoo'] for ch in '.:'):
            e['y'] = a['yahoo']   # USD-listed: live quote via /api/quote
        SPK[aid] = [e.pop('sp')] + [round(e[k], 4) if isinstance(e.get(k), float) else e.get(k) for k in ('r1', 'r3', 'r5')]
        for k in ('r1', 'r3', 'r5'):
            e.pop(k, None)   # 1-year sparkline moved to mkt.json (owner 2026-11-25: index.js was 857 KB on every page; tables load mkt.json anyway)
        idx.append({k: (round(v, 4) if isinstance(v, float) and k in ('ch', 'r1', 'r3', 'r5') else v) for k, v in e.items() if v is not None})
        write(f'assets/p/{aid}.json', json.dumps({'start': a['start'], 'end': a['end'], 'p': a['p'], 'n': nm(a, 'en'), 't': a['tk']}, separators=(',', ':')))
    sym = {}
    for aid in ORDERED:
        a = A[aid]
        bsym = a.get('binance') or (a['tk'] + 'USDT' if a['cat'] == 'crypto' and a.get('src') in ('yahoo', 'binance') else None)
        if bsym or a.get('yahoo'):
            sym[aid] = [bsym or 0, a.get('yahoo') or 0]
    write('assets/sym.json', json.dumps(sym, separators=(',', ':')))
    mk = {}
    for aid in ORDERED:
        mc, vol, c7, s7 = mkt_of(aid)
        if mc or vol or c7 is not None or s7 or any(v is not None for v in SPK.get(aid, [])):
            mk[aid] = [round(mc) if mc else None, round(vol) if vol else None, round(c7, 4) if c7 is not None else None, s7, A[aid].get('rank') if A[aid]['cat'] == 'crypto' else None] + (SPK.get(aid) or [None] * 4) + [float(f'{ath_usd(aid):.6g}') if ath_usd(aid) else None]
    st = [dict(t=k, n=v['name'], pr=v['price'], ch=round(v['chg'], 4) if v.get('chg') is not None else None, l=v.get('logo'), mc=round(v['mcap']) if v.get('mcap') else None,
               vo=round(v['vol']) if v.get('vol') else None, w7=v.get('c7'), k7=v.get('s7'), r=v.get('rank'), g=v.get('gold')) for k, v in SB.items()]
    athj = {}   # owner 2026-11-29: the /ath/ page lists EVERY asset with a search (crypto: CoinGecko record; others: highest monthly close)
    for aid in ORDERED:
        a = A[aid]
        if a['cat'] == 'crypto':
            if ath_ok(a):
                athj[aid] = [float(f"{a['ath']:.6g}"), a.get('athd') or '', round(mkt_of(aid)[0] or 0)]
        elif len(a.get('p') or []) >= 12:
            v, d = rec_high(aid)
            if v:
                athj[aid] = [float(f'{v:.6g}'), d, round(mkt_of(aid)[0] or 0)]
    write('assets/ath.json', json.dumps(athj, separators=(',', ':')))
    write('assets/mco.json', json.dumps({i: float(f'{v:.5g}') for i in A for v in [mco_sup(i)] if v}, separators=(',', ':')))   # supplies for /market-cap-of/
    write('assets/mkt.json', json.dumps({'a': mk, 'st': [{x: y for x, y in r.items() if y is not None} for r in st]}, ensure_ascii=False, separators=(',', ':')))
    json.dump(ORDERED[:160], open(os.path.join(ROOT, 'data/sprite_ids.json'), 'w'))   # next data run packs these logos into one sprite
    if SPRITE['ids']:
        shutil.copy(os.path.join(ROOT, 'data/logo-sprite.webp'), os.path.join(OUT, 'assets', 'logo-sprite.webp'))
    if os.path.isdir(os.path.join(ROOT, 'src/invlogos')):   # fund / company logos for /investors/ (owner 2026-12-21: no empty initials)
        shutil.copytree(os.path.join(ROOT, 'src/invlogos'), os.path.join(OUT, 'assets', 'invlogos'), dirs_exist_ok=True)
    if os.path.isdir(os.path.join(ROOT, 'src/banks')):   # bank logos for /deposits-ukraine/ (owner 2026-12-21)
        shutil.copytree(os.path.join(ROOT, 'src/banks'), os.path.join(OUT, 'assets', 'banks'), dirs_exist_ok=True)
    if os.path.isdir(os.path.join(ROOT, 'src/author')):   # author photo(s)
        shutil.copytree(os.path.join(ROOT, 'src/author'), os.path.join(OUT, 'assets', 'author'), dirs_exist_ok=True)
    index_js = 'window.WI=' + json.dumps({'sp': SPRITE['ids'], 'spc': [SPRITE.get('cols'), SPRITE.get('rows')], 'u': UPDATED, 'v': dv, 'a': idx, 'fx': FX.get('rates', {}), 'fxu': FX.get('updated')}, ensure_ascii=False, separators=(',', ':')) + ';'
    write('assets/index.js', index_js); write('assets/style.css', css); write('assets/app.js', js); write('assets/ref.js', ref)
    for _l in BONX:
        if BONUS.get('exchanges'):
            write(f'assets/bonus-{_l}.json', bonus_json(_l))
    if _LOGOS:
        shutil.copytree(LOGO_DIR, os.path.join(OUT, 'assets/logo'))
    if _XLOGOS:
        shutil.copytree(XLOGO_DIR, os.path.join(OUT, 'assets/xlogo'))
    shutil.copytree(os.path.join(ROOT, 'src', 'flags'), os.path.join(OUT, 'assets/flags'))
    shutil.copy(os.path.join(ROOT, 'src', 'x-relay.html'), os.path.join(DIST, 'x-relay.html'))
    if os.path.isdir(os.path.join(ROOT, 'content', 'video')):   # race videos for X / Telegram (handed over by x-relay.html)
        shutil.copytree(os.path.join(ROOT, 'content', 'video'), os.path.join(OUT, 'assets', 'video'), dirs_exist_ok=True)
    os.makedirs(os.path.join(DIST, 'embed'), exist_ok=True)
    open(os.path.join(DIST, 'embed', 'index.html'), 'w', encoding='utf-8').write(embed_page())
    os.makedirs(os.path.join(DIST, 'embed', 'dca'), exist_ok=True)
    open(os.path.join(DIST, 'embed', 'dca', 'index.html'), 'w', encoding='utf-8').write(embed_dca_page())
    os.makedirs(os.path.join(DIST, 'embed', 'price'), exist_ok=True)
    open(os.path.join(DIST, 'embed', 'price', 'index.html'), 'w', encoding='utf-8').write(embed_price_page())
    shutil.copytree(os.path.join(ROOT, 'src', 'vendor'), os.path.join(OUT, 'assets', 'vendor'), dirs_exist_ok=True)   # Lightweight Charts (Apache-2.0, TradingView)
    shutil.copytree(os.path.join(ROOT, 'social', 'launch'), os.path.join(OUT, 'assets', 'press'), ignore=shutil.ignore_patterns('*.md'))   # press kit images   # hands covers to the X composer
    if os.path.isdir(os.path.join(ROOT, 'content', 'img')):   # article screenshots (owner's own, 2026-11-26)
        shutil.copytree(os.path.join(ROOT, 'content', 'img'), os.path.join(OUT, 'assets', 'img'), dirs_exist_ok=True)
    if os.path.isdir(os.path.join(ROOT, 'content', 'covers')):
        shutil.copytree(os.path.join(ROOT, 'content', 'covers'), os.path.join(OUT, 'assets/covers'))
    if os.path.isdir(os.path.join(ROOT, 'src', 'og')):
        shutil.copytree(os.path.join(ROOT, 'src', 'og'), os.path.join(DIST, 'assets', 'og'), dirs_exist_ok=True)
    for f in ('favicon.svg', 'icon-192.png', 'icon-512.png', 'og.jpg', 'onest.woff2', 'geologica-600.woff2', 'geologica-700.woff2'):
        shutil.copy(os.path.join(ROOT, 'src', f), os.path.join(OUT, 'assets', f))
    shutil.copy(os.path.join(ROOT, 'src', 'favicon.ico'), os.path.join(OUT, 'favicon.ico'))   # Google's search favicon looks at /favicon.ico
    write('manifest.webmanifest', json.dumps({
        'name': 'WhatIfStack — DCA calculator & markets', 'short_name': 'WhatIfStack', 'start_url': '/', 'scope': '/',
        'display': 'standalone', 'background_color': '#0e1014', 'theme_color': '#0e1014',
        'icons': [{'src': '/assets/icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any maskable'},
                  {'src': '/assets/icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any maskable'}]}, ensure_ascii=False))
    # service worker: static assets cache-first, pages network-first with offline fallback to the cached copy
    write('sw.js', f"""const C='wi-{dv}';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin||u.pathname.startsWith('/_vercel'))return;
 if(u.pathname.startsWith('/assets/')&&u.search){{e.respondWith(caches.open(C).then(c=>c.match(r).then(m=>m||fetch(r).then(res=>{{if(res.ok)c.put(r,res.clone());return res}}))));return}}
 if(r.mode==='navigate'){{e.respondWith(fetch(r).then(res=>{{const cp=res.clone();caches.open(C).then(c=>c.put(r,cp));return res}}).catch(()=>caches.match(r).then(m=>m||caches.match('/'))))}}
}});""")
    ver = dict(css=h8(css), js=h8(js), ref=h8(ref), index=h8(index_js))
    write('assets/ver.json', json.dumps(ver))   # api/page.py renders on-demand pages with the same asset versions
    json.dump({i: alert_src(i) for i in A if alert_src(i)}, open(os.path.join(DIST, 'assets/alerts-map.json'), 'w'), separators=(',', ':'))
    os.makedirs(os.path.join(DIST, 'assets/tour'), exist_ok=True)   # onboarding tour strings, loaded only when the tour runs
    for _lg in ORDER:
        json.dump(dict(TOUR.get(_lg) or TOUR['en'], gu=url(_lg if _lg in GUIDE else 'en', 'guide')), open(os.path.join(DIST, f'assets/tour/{_lg}.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    # Pages of assets that dropped out (stale / delisted / renamed) must not turn into 404s that Google already knows:
    # write a redirect stub (instant meta refresh + canonical) to the renamed asset or to the category list.
    RENAMED = {'ton': 'gram', **DUP_STOCK}
    _cat2hub = {v: k for k, v in HUBS.items()}
    _stub = 0
    for _aid, _a in market['assets'].items():
        if _aid in A or _aid in RESERVED:
            continue
        for _l in (ORDER if not crypto_drop(_aid, _a) else (DEFAULT, 'en')):   # other languages: api/page.py 301
            _d = os.path.join(DIST, *([_l] if _l != DEFAULT else []), _aid)
            if os.path.exists(os.path.join(_d, 'index.html')):
                continue
            _t = RENAMED.get(_aid)
            _to = url(_l, _t) if _t in A else url(_l, _cat2hub.get(_a.get('cat'), 'crypto'))
            os.makedirs(_d, exist_ok=True)
            open(os.path.join(_d, 'index.html'), 'w').write(
                f'<!doctype html><meta charset="utf-8"><title>{esc(_a.get("tk", _aid))}</title><meta name="robots" content="noindex,follow">'
                f'<link rel="canonical" href="{SITE}{_to}"><meta http-equiv="refresh" content="0;url={_to}"><a href="{_to}">{esc(_to)}</a>')
            _stub += 1
    print('redirect stubs for dropped assets:', _stub)
    os.makedirs(os.path.join(DIST, 'assets/nf'), exist_ok=True)
    for _l in ORDER:   # recent own news per language, for «News about your assets» on the personal home
        json.dump([dict(u=url(_l, 'news/' + k), t=m.get('title', ''), d=m.get('date', '')[:16], a=[x.strip() for x in (m['assets'] if isinstance(m['assets'], list) else str(m['assets']).split(','))]) for k, m in news_items(_l)[:120] if m.get('assets')],
                  open(os.path.join(DIST, f'assets/nf/{_l}.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    per_lang = {}
    for lang in ORDER:
        set_numfmt(lang)
        pre = '' if lang == DEFAULT else lang + '/'
        assets_ = [aid for aid in ORDERED if has_page(lang, aid)]
        extra_pages_c = []
        write(pre + 'index.html', home(lang, ver))
        write(pre + 'compare/index.html', compare(lang, ver))
        for aid in assets_:
            if static_asset(lang, aid):
                write(f'{pre}{aid}/index.html', asset(aid, lang, ver))
        for slug in HUBS:
            write(f'{pre}{slug}/index.html', hub(lang, slug, ver))
        for slug in CSLUG:
            if has_page(lang, slug):
                write(f'{pre}{slug}/index.html', country_page(lang, slug, ver))
                extra_pages_c.append(slug)
                for _pg in range(2, country_np(slug) + 1):
                    write(f'{pre}{slug}/{_pg}/index.html', country_page(lang, slug, ver, _pg))
                    extra_pages_c.append(f'{slug}/{_pg}')
        for slug in TOOLS:
            write(f'{pre}{slug}/index.html', tool(lang, slug, ver))
        for _ai, _c in cv_pairs(lang):
            write(f'{pre}{cv_slug(_ai, _c)}/index.html', cv_page(lang, _ai, _c, ver))
        _smx = []
        if lang in SM_LANGS:
            for _ai in [i for i in A if A[i]['cat'] == 'stock' and has_page(lang, i)]:
                for _k in SM_KINDS:
                    if sm_ok(_ai, _k):
                        write(f'{pre}{_ai}/{_k}/index.html', sm_page(lang, _ai, _k, ver))
                        _smx.append(f'{_ai}/{_k}')
        extra_pages = ['habits'] + ['habits/' + HSLUG[k] for k in HSCEN] + [c for c in CALCS if has_page(lang, c)] + ['portfolios/' + k for k, _ in bp_sets()]
        if lang in ABOUT:
            extra_pages.append('author/' + AUTHOR['id'])   # 2026-12-15 author page (E-E-A-T)
        extra_pages += [cv_slug(i, c) for i, c in cv_pairs(lang)] + _smx
        for k, c in bp_sets():
            write(f'{pre}portfolios/{k}/index.html', portfolio_detail(lang, k, c, ver))
        write(pre + 'millionaire/index.html', calc_page(lang, 'millionaire', ver))
        write(pre + 'compound-interest/index.html', ic_page(lang, ver))
        if lang in PARTNER_TXT:
            write(pre + 'partners/index.html', partners_page(lang, ver, 10000))
            extra_pages.append('partners')
        for _p, _h in xc_pages(lang, ver) + st_pages(lang, ver):
            write(f'{pre}{_p}/index.html', _h)
            extra_pages.append(_p)
        for _p, _h in lc_pages(lang, ver):
            write(f'{pre}{_p}/index.html', _h)
            extra_pages.append(_p)
        write(pre + 'dividends/index.html', dividends_page(lang, ver))
        write(pre + 'average-price/index.html', avgprice_page(lang, ver))
        if lang in OV:
            write(pre + 'ovdp/index.html', ovdp_page(lang, ver))
        write(pre + 'calculators/index.html', calc_hub_page(lang, ver))
        extra_pages.append('calculators')
        if INVD:
            write(pre + 'investors/index.html', investors_page(lang, ver))
            extra_pages.append('investors')
            for _f in INVD:
                write(f'{pre}investors/{_f}/index.html', investor_page(lang, _f, ver))
                extra_pages.append('investors/' + _f)
            for _f in HOLDERS:
                write(f'{pre}investors/{_f}/index.html', holder_page(lang, _f, ver))
                extra_pages.append('investors/' + _f)
        if lang in UA_LANGS:
            write(pre + 'ovdp/brokers/index.html', ovdp_brokers_page(lang, ver))
            write(pre + 'buy-stocks-ukraine/index.html', buyg_page(lang, ver))
            extra_pages += ['ovdp/brokers', 'buy-stocks-ukraine']
            if 'ua' in DEPO:
                write(pre + 'deposits-ukraine/index.html', deposits_page(lang, ver))
                extra_pages.append('deposits-ukraine')
            for _b in OB:
                write(f'{pre}ovdp/brokers/{_b["id"]}/index.html', ovdp_broker_page(lang, _b, ver))
                extra_pages.append('ovdp/brokers/' + _b['id'])
        if has_page(lang, 'bonuses'):
            write(pre + 'bonuses/index.html', bonuses_page(lang, ver))
            extra_pages.append('bonuses')
        if has_page(lang, 'taxes'):
            write(pre + 'taxes/index.html', taxes_hub(lang, ver))
            extra_pages.append('taxes')
            for _cc in TAXD:
                if has_page(lang, 'taxes/' + _cc):
                    write(f'{pre}taxes/{_cc}/index.html', taxes_page(lang, _cc, ver))
                    extra_pages.append('taxes/' + _cc)
        write(pre + 'widgets/index.html', widgets_page(lang, ver))
        if CPI['c']:
            write(pre + 'inflation/index.html', inflation_page(lang, ver))
        write(pre + 'ath/index.html', ath_page(lang, ver))
        write(pre + 'bitcoin-halving/index.html', halving_page(lang, ver))
        write(pre + 'exchanges/index.html', exchanges_page(lang, ver))
        write(pre + 'ai/index.html', ai_page(lang, ver))
        if lang in CONN:
            write(pre + 'ai/connect/index.html', connect_page(lang, ver))
            extra_pages.append('ai/connect')
        write(pre + 'me/index.html', me_page(lang, ver))
        write(pre + 'watchlist/index.html', watch_page(lang, ver))
        write(pre + 'memes/index.html', memes_page(lang, ver))
        write(pre + 'memes/token/index.html', meme_token_page(lang, ver))
        write(pre + 'memes/glossary/index.html', glossary_page(lang, ver))
        if lang in GLOSS:
            extra_pages.append('memes/glossary')
        write(pre + 'world-assets/index.html', world_page(lang, ver))
        write(pre + 'activities/index.html', activities_page(lang, ver))
        extra_pages.append('activities')
        write(pre + 'portfolios/index.html', portfolios_page(lang, ver))
        extra_pages.append('portfolios')
        if lang in POLICY:
            write(pre + 'editorial-policy/index.html', policy_page(lang, ver))
            extra_pages.append('editorial-policy')
        write(pre + 'crypto/gainers-losers/index.html', gainers_page(lang, ver))
        write(pre + 'trading/index.html', trading_hub(lang, ver))
        write(pre + 'trading/hyperliquid/index.html', hl_page(lang, ver))
        write(pre + 'trading/hyperliquid/trader/index.html', hl_trader_page(lang, ver))
        extra_pages += ['trading', 'trading/hyperliquid']
        extra_pages.append('crypto/gainers-losers')
        write(pre + 'earnings-calendar/index.html', earnings_page(lang, ver))
        write(pre + 'learn/index.html', learn_page(lang, ver))
        extra_pages.append('learn')
        extra_pages.append('earnings-calendar')
        write(pre + 'categories/index.html', categories_hub(lang, ver))
        extra_pages.append('categories')
        for k in CAT_IDS:
            write(pre + f'categories/{k}/index.html', category_page(lang, k, ver))
            extra_pages.append('categories/' + k)
        for x, y in VS_OK:
            write(pre + vs_slug(x, y) + '/index.html', vs_page(lang, x, y, ver))
            extra_pages.append(vs_slug(x, y))
        write(pre + 'market-cap-of/index.html', mco_hub(lang, ver))
        extra_pages.append('market-cap-of')
        write(pre + 'fear-and-greed/index.html', fng_page(lang, ver))
        write(pre + 'scenarios/index.html', scenarios_page(lang, ver))   # noindex for now → not in extra_pages (sitemap)
        extra_pages.append('fear-and-greed')
        if lang in MCO_LANGS:
            for x, y in MCO_PAIRS:
                write(pre + f'market-cap-of/{x}/{y}/index.html', mco_pair_page(lang, x, y, ver))
                extra_pages.append(f'market-cap-of/{x}/{y}')
        for kind in ('privacy', 'terms'):
            if lang in LEGAL[kind]:
                write(pre + kind + '/index.html', legal_page(lang, kind, ver))
                extra_pages.append(kind)
        if lang in GUIDE:
            write(pre + 'guide/index.html', guide_page(lang, ver))
            extra_pages.append('guide')
        extra_pages.append('world-assets')
        extra_pages.append('memes')
        extra_pages.append('ai')
        write(pre + 'news/index.html', news_page(lang, ver))
        for k in NEWS.get(lang, {}):
            write(f'{pre}news/{k}/index.html', news_article(lang, k, ver))
        extra_pages += ['news/' + k for k in NEWS.get(lang, {})]
        if lang in ABOUT:
            write(pre + 'about/index.html', about_page(lang, ver))
            # author page is rendered by api/page.py (bio text live from data/author.json, owner 2026-12-15) — no static file
        write(pre + 'habits/index.html', habits_hub(lang, ver))
        for k in HSCEN:
            write(f'{pre}habits/{HSLUG[k]}/index.html', habit_page(lang, k, ver))
        if lang in BLOG_LANGS and POSTS.get(lang):
            write(pre + 'blog/index.html', blog_index(lang, ver))
            write(pre + 'blog/rss.xml', rss(lang))
            for s in POSTS[lang]:
                write(f'{pre}blog/{s}/index.html', blog_post(lang, s, ver))
            extra_pages += ['blog'] + ['blog/' + s for s in POSTS[lang]]
        write(f'{pre}read/index.html', reader_page(lang, ver))   # fresh posts before the next deploy (not in the sitemap)
        per_lang[lang] = [None, 'compare'] + list(HUBS) + extra_pages_c + TOOLS + extra_pages + assets_
    # sitemaps: one per language + index. Owner 2026-11-24: real <lastmod> per page (Google ignores it when every URL says
    # «today»): asset pages from data/lastmod.json (scripts/lastmod.py, the day their own text last changed), posts from
    # their date; plus sitemap-top.xml = the pages we most want crawled first (full analyses, articles, main hubs).
    LM = json.load(open(os.path.join(ROOT, 'data', 'lastmod.json'), encoding='utf-8')) if os.path.exists(os.path.join(ROOT, 'data', 'lastmod.json')) else {}

    def lastmod(lang, p):
        if p in A:
            return LM.get(f'{lang}|{p}', [0, UPDATED])[1]
        for kind, src in (('blog/', POSTS), ('news/', NEWS)):
            if isinstance(p, str) and p.startswith(kind) and p[len(kind):] in src.get(lang, {}):
                m = src[lang][p[len(kind):]]
                d = (m.get('updated') or m.get('date') or '')[:10]
                return d if len(d) == 10 else UPDATED
        return UPDATED
    # crawl priority (owner 2026-11-26: 56K «discovered, not indexed»): the 300 biggest crypto + 300 biggest stocks + all ETFs/metals/commodities
    TOPSET = set(ranked('crypto')[:300] + ranked('stock')[:300] + [i for i in A if A[i]['cat'] in ('etf', 'metal', 'cmd')])
    XTOP = {x.get('id') for x in (XCH.get('spot') or [])[:30]}

    def noise(lang, p):
        """Kept live and indexable, just not pushed in the sitemap: assets with a non-Latin id outside zh/ja/ko,
        small exchanges in the 18 extra languages."""
        if p in A:
            return not p.isascii() and lang not in ('zh', 'ja', 'ko')
        if isinstance(p, str) and p.startswith('crypto-exchanges/') and lang not in ('uk', 'en') and XTOP:
            return p.split('/')[1] not in XTOP
        return False
    top, sm_max = [], {}
    for lang, pages in per_lang.items():
        if lang not in GOOGLE_LANGS:
            continue
        for p in pages:
            if google_thin(p):
                continue
            full = p in A and (PROFILES.get(lang, {}).get(p) or {}).get('kind') == 'analysis' and page_ok(p, lang)
            big = p in A and p in TOPSET and index_ok(p, lang)
            if full or big or (isinstance(p, str) and p.startswith(('blog/', 'news/'))) or p in (None, 'crypto', 'stocks', 'largest-companies', 'learn', 'guide', 'memes', 'bonuses', 'categories', 'investors', 'taxes', 'trading', 'trading/hyperliquid') or (isinstance(p, str) and p.startswith('taxes/')):
                top.append(f'<url><loc>{SITE + url(lang, p)}</loc><lastmod>{lastmod(lang, p)}</lastmod></url>')
    write('sitemap-top.xml', '\n'.join(['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'] + top[:45000] + ['</urlset>']))
    # Bing quality sitemap (owner «так» 2026-12-18: «у Bing всі сторінки, але лише якісні»): only pages a template cannot give —
    # a full analysis in that language, articles, news, main hubs — in the languages with demand (BING_LANGS, grow step by step).
    bing = []
    for lang in (BING_LANGS or ORDER):
        for p in per_lang.get(lang, []):
            if noise(lang, p) or thin_page(p):
                continue
            full = p in A and (PROFILES.get(lang, {}).get(p) or {}).get('kind') == 'analysis' and page_ok(p, lang)
            post = isinstance(p, str) and p.startswith(('blog/', 'news/'))
            if full or post or p in BING_HUBS or (isinstance(p, str) and p.startswith('taxes/')):
                bing.append(f'<url><loc>{SITE + url(lang, p)}</loc><lastmod>{lastmod(lang, p)}</lastmod></url>')
    write('sitemap-bing.xml', '\n'.join(['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'] + bing[:45000] + ['</urlset>']))
    print(f'sitemap-bing.xml: {len(bing)} quality URLs in {len(BING_LANGS or ORDER)} languages')
    for lang, pages in per_lang.items():
        sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
        for p in pages:
            if (p in A and not index_ok(p, lang)) or thin_page(p):   # incomplete/templated pages: not in the sitemap (index slim-down 2026-12-08)
                continue
            if lang in GOOGLE_LANGS and google_thin(p):   # 2026-12-14: Google sitemap = only the strongest Ukrainian pages
                continue
            if noise(lang, p):
                continue
            alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{TR[lg]["loc"]}" href="{SITE + url(lg, p)}"/>' for lg in ORDER if has_page(lg, p) and (p not in A or index_ok(p, lg)))
            lm = lastmod(lang, p)
            sm_max[lang] = max(sm_max.get(lang, ''), lm)
            sm.append(f'<url><loc>{SITE + url(lang, p)}</loc><lastmod>{lm}</lastmod>{alts}</url>')
        sm.append('</urlset>')
        write(f'sitemap-{lang}.xml', '\n'.join(sm))
    si = ['<?xml version="1.0" encoding="UTF-8"?>', '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sa = list(si) + [f'<sitemap><loc>{SITE}{BASE}/sitemap-{lg}.xml</loc><lastmod>{sm_max.get(lg, UPDATED)}</lastmod></sitemap>' for lg in ORDER] + ['</sitemapindex>']
    si.append(f'<sitemap><loc>{SITE}{BASE}/sitemap-top.xml</loc><lastmod>{UPDATED}</lastmod></sitemap>')
    si += [f'<sitemap><loc>{SITE}{BASE}/sitemap-{lg}.xml</loc><lastmod>{sm_max.get(lg, UPDATED)}</lastmod></sitemap>' for lg in ORDER if lg in GOOGLE_LANGS]
    si.append(f'<sitemap><loc>{SITE}{BASE}/sitemap-uk-new.xml</loc></sitemap>')   # live (api/page.py): uk analyses written after this deploy
    si.append('</sitemapindex>')
    write('sitemap.xml', '\n'.join(si))   # Google (robots.txt + Search Console): uk only
    write('sitemap-all.xml', '\n'.join(sa))   # Bing / Yandex webmaster tools: every language
    write('sitemap-news.xml', news_sitemap())
    nf = {'uk': ('Сторінку не знайдено', 'Можливо, актив перейменовано або видалено. Знайди його через пошук угорі або перейди до рейтингу.'),
          'en': ('Page not found', 'The asset may have been renamed or removed. Use the search above or go to the ranking.')}
    body404 = ''.join(f'<h1>{a}</h1><p class="lead">{b}</p><p><a class="btn" href="{url(lg)}">{HM[lg]["nav"]} →</a></p>' for lg, (a, b) in nf.items())
    write('404.html', shell('en', None, 'Page not found | ' + BRAND, nf['en'][1], body404, {}, ver).replace('<link rel="canonical"', '<meta name="robots" content="noindex"><link rel="canonical"'))
    write('79eea7b784b383a4b1696da51540fdf0.txt', '79eea7b784b383a4b1696da51540fdf0')
    # owner 2026-11-23: AI-training crawlers and SEO-tool bots used ~75% of the Vercel CDN requests → blocked;
    # search bots (Google, Bing, OAI-SearchBot, ChatGPT-User, PerplexityBot) stay allowed
    # owner «так» 2026-12-24: Google-Extended ALLOWED again: the same token also controls grounding (citations) in the Gemini app,
    # so blocking it kept WhatIfStack out of Gemini answers. It is not a crawler (Googlebot fetches), so no extra CDN load.
    NOBOT = ['GPTBot', 'meta-externalagent', 'Meta-ExternalAgent', 'FacebookBot', 'ExaBot', 'CCBot', 'Bytespider',
             'ClaudeBot', 'anthropic-ai', 'Applebot-Extended', 'Amazonbot', 'cohere-ai',
             'Diffbot', 'ImagesiftBot', 'Omgilibot', 'PetalBot', 'SERankingBacklinksBot', 'SE Ranking',
             'AhrefsBot', 'SemrushBot', 'MJ12bot', 'DotBot', 'DataForSeoBot', 'BLEXBot']
    nob = ''.join(f'User-agent: {b}\n' for b in NOBOT) + 'Disallow: /\n\n'
    # llms.txt (owner 2026-11-28): a short map of the site for AI assistants and agents (llmstxt.org format)
    nc = sum(1 for a in A.values() if a['cat'] == 'crypto'); ns = sum(1 for a in A.values() if a['cat'] == 'stock')
    taxl = ', '.join(f'[{c["name"]["en"]}]({SITE}{url("en", "taxes/" + k)})' for k, c in TAXD.items())
    # IndexNow (owner «так» 2026-12-25): key file at the site root so Bing/Yandex accept pings from scripts/indexnow.py
    write(INDEXNOW_KEY + '.txt', INDEXNOW_KEY)
    write('llms.txt', f"""# WhatIfStack

> Markets in plain language with real numbers: live prices, charts, key numbers and plain-language analyses for {nc:,} cryptocurrencies, {ns:,} stocks, ETFs, metals and commodities, in 20 languages. Data from exchanges and Yahoo Finance, updated daily (prices live in the browser). Not investment advice.

Every asset has its own page: {SITE}/en/<id>/ (e.g. {SITE}/en/btc/, {SITE}/en/aapl/), Ukrainian at {SITE}/<id>/, other languages at {SITE}/<lang>/<id>/ (es pt de fr it pl tr nl ru id vi th hi ja ko zh ar fil). Pages show price, chart, market cap, 1/5/10-year returns, a «$10 a day» (DCA) calculator, description and, for the biggest assets, a full analysis with sources.

## Markets
- [Cryptocurrencies by market cap]({SITE}/en/crypto/): live table, 24h/7d, volume
- [Stocks]({SITE}/en/stocks/) and [largest companies in the world]({SITE}/en/largest-companies/): by market cap, revenue, earnings, employees; 49 country rankings
- [Crypto exchanges]({SITE}/en/crypto-exchanges/): ranking, volumes, proof of reserves
- [Gainers and losers]({SITE}/en/crypto/gainers-losers/)
- [Memecoins on DEX]({SITE}/en/memes/) with safety checks

## Tools
- [Compare any assets]({SITE}/en/compare/): «what if I had invested» across crypto, stocks and gold
- [Calculators]({SITE}/en/calculators/): compound interest, inflation, average price, dividends, converter
- [Crypto and stock taxes by country]({SITE}/en/taxes/) with a tax calculator: {taxl}
- [Famous investors' portfolios]({SITE}/en/investors/) from SEC 13F filings
- [Portfolio and watchlist]({SITE}/en/me/): free, no sign-up
- [Ukraine: OVDP government bonds, bank deposits and taxes]({SITE}/ovdp/brokers/) (Ukrainian), [deposit rates]({SITE}/deposits-ukraine/)

## Learn and news
- [News]({SITE}/en/news/): short original briefs, «why is X up/down today»
- [Analysis and guides]({SITE}/en/blog/): market wraps, «how to buy bitcoin in <country>», deep-dives
- [Learn]({SITE}/en/learn/): step-by-step lessons for beginners
- [Beginner's guide to the site]({SITE}/en/guide/)

## For AI assistants (MCP connector)
- Remote MCP server, read-only, no sign-in: {SITE}/mcp/ (Streamable HTTP). 7 tools: find_asset, get_price, what_if (one-time or monthly investment since any month), compare_assets, get_analysis, market_overview (Fear & Greed + BTC, ETH, S&P 500, Nasdaq-100, gold), ukraine_savings (OVDP, deposits, NBU rate, taxes).
- Listed in the Claude connectors directory: https://claude.ai/directory/connectors/whatifstack
- How to connect Claude, ChatGPT or another assistant: [{SITE}/en/ai/connect/]({SITE}/en/ai/connect/)
- When quoting our numbers, link the asset page on whatifstack.com and say it is not investment advice.

## About
- [About and methodology]({SITE}/en/about/), [editorial policy]({SITE}/en/editorial-policy/)
- Sitemaps: {SITE}/sitemap.xml, news: {SITE}/sitemap-news.xml
- Contact: support@whatifstack.com
""")
    write('robots.txt', nob + f'User-agent: *\nAllow: /\nDisallow: /go/\nDisallow: /api/\nDisallow: /stats\nSitemap: {SITE}{BASE}/sitemap.xml\nSitemap: {SITE}{BASE}/sitemap-news.xml\n')
    total = sum(len(p) for p in per_lang.values())
    print(f"built {total} pages in {len(ORDER)} languages · {len(A)} assets · data {UPDATED}")


if __name__ == '__main__':
    main()
