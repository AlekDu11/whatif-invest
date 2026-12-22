#!/usr/bin/env python3
"""Remove long dashes from existing texts (owner 2026-12-23: «взагалі без тире… зміни те тире чимось іншим»).

  python3 scripts/dedash.py content/blog/uk content/news/uk content/profiles/uk [--dry]

Rules, in order (Ukrainian/Russian punctuation):
  1. 2020 — 2024 / 5 — 6% (numbers on both sides)  → 2020–2024 (a range: short dash, no spaces)
  2. «X — це Y»                                     → «X це Y»
  3. «**Label** — text» (list items, bold labels)  → «**Label**: text»
  4. a dash right after a comma/colon/full stop     → dropped («так, — сказав» → «так, сказав»)
  5. a dash at the start of a line (dialogue)       → dropped
  6. every other dash between words                  → comma («X — Y» → «X, Y»)
Code spans, shortcodes {{…}} and URLs never contain long dashes, so nothing there changes.
"""
import os, re, sys

D = r'[—–]'


CONJ = re.compile(r'(а|але|і|й|та|бо|тому|щоб|що|або|чи|проте|зате|тобто|наприклад|and|but|or)\b', re.I)


def sent_fix(line):
    """Per sentence: two dashes = a pair around an insertion → commas; one dash = an omitted verb or an explanation → colon,
    or a comma before a conjunction («— а», «— але») or when the sentence already has a colon."""
    out = []
    for sent in re.split(r'(?<=[.!?])(\s+)', line):
        marks = list(re.finditer(r'\s+[—–]\s+', sent))
        if not marks:
            out.append(sent)
            continue
        pair = len(marks) >= 2
        res, last = '', 0
        for m in marks:
            rest = sent[m.end():]
            rep = ', ' if (pair or CONJ.match(rest) or ':' in sent) else ': '
            res += sent[last:m.start()] + rep
            last = m.end()
        out.append(res + sent[last:])
    return ''.join(out)


def fix(t):
    t = re.sub(rf'(\d[\d\s,.%$₴€]*?)\s*{D}\s*(?=[\d$₴€])', lambda m: m.group(1).rstrip() + '–', t)   # 1. ranges
    t = re.sub(rf'\s+{D}\s+(це|это)\b', r' \1', t)                                                    # 2. «X — це Y»
    t = re.sub(rf'(\*\*[^*\n]{{1,80}}\*\*)\s*{D}\s+', r'\1: ', t)                                      # 3. bold label
    t = re.sub(rf'(?<=[,:;.!?])\s*{D}\s+', ' ', t)                                                     # 4. after punctuation
    t = re.sub(rf'(?m)^(\s*(?:[-*>]\s+)?){D}\s+', r'\1', t)                                            # 5. line start
    t = '\n'.join(sent_fix(line) for line in t.split('\n'))                                         # 6. between words
    t = re.sub(r'(?<=\w)—(?=\w)', ', ', t)                                                             # unspaced em dash
    t = re.sub(r',\s*,', ',', t)
    t = re.sub(r',\s*([.:;!?)])', r'\1', t)                                                            # «X, .» → «X.»
    return t


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    dry = '--dry' in sys.argv
    files = changed = before = after = 0
    for root in args:
        paths = [root] if os.path.isfile(root) else [os.path.join(dp, f) for dp, _, fs in os.walk(root) for f in fs if f.endswith(('.md', '.json'))]
        for p in sorted(paths):
            s = open(p, encoding='utf-8').read()
            b = s.count('—') + len(re.findall(r'\s–\s', s))
            if not b:
                continue
            files += 1
            n = fix(s)
            a = n.count('—') + len(re.findall(r'\s–\s', n))
            before += b
            after += a
            if n != s:
                changed += 1
                if not dry:
                    open(p, 'w', encoding='utf-8').write(n)
    print(f'files with dashes: {files}, changed: {changed}, dashes {before} → {after}')


if __name__ == '__main__':
    main()
