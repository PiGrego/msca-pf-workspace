#!/usr/bin/env python3
"""quote_check.py — check every page-cited quote of an analysis against the PDF's page text.

Usage: python quote_check.py <analysis.md> <pages_dir from pdf_text.py>
A quote is a "double-quoted" passage followed, on the same line and in the same table cell, by its page:
(p. 12) · p. 4/514 (PDF page / printed page) · pp. 3–4. Text that is not from the PDF goes in «guillemets»
and is not checked; neither is the front matter.

What is compared: letters, digits, and the marks that change a number (decimal point, thousands comma,
minus, %, <, >). Case, spacing, other punctuation and line-end hyphens are ignored. "..." splits a quote
into parts that must appear in order; [inserted words] are skipped, numeric citations such as [30] are kept.

Verdicts, good: exact. Bad: other-page (found elsewhere) · close (≥ 0.90, so something differs) · not-found ·
no-such-page · too-short (fewer than 12 letters or digits outside brackets). Every row of a table that
starts with a fact ID (| F1 |) must hold at least one quote with its page, unless it says "read from Fig",
"read from Table" or [derived]: a row without one is reported as NO QUOTE.
Exit code 0 = every quote exact and no row without one · 1 = otherwise · 2 = nothing to check.
"""
import difflib
import glob
import os
import re
import sys
import unicodedata

LIG = {'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'}
PAGE = r'[^"\n]{0,12}?\(?\bpp?\.\s*(\d+)(?:\s*/\s*(\d+))?(?:\s*[–-]\s*(\d+))?'
QRE = re.compile(r'(?:"([^"\n]+)"|“([^”\n]+)”)' + PAGE)


def norm(s):
    s = unicodedata.normalize('NFKC', s)
    for a, b in LIG.items():
        s = s.replace(a, b)
    s = re.sub(r'([^\W\d_])[-‐‑]\s*\n\s*([^\W\d_])', r'\1\2', s)   # word broken at a line end
    s = re.sub(r'[−–—‒‐‑]', '-', s).lower()
    s = re.sub(r'(?<=\d)\s*%', '%', s)
    s = re.sub(r'([<>])\s+(?=\d)', r'\1', s)
    keep = []
    for i, c in enumerate(s):
        prev, nxt = s[i - 1] if i else ' ', s[i + 1] if i + 1 < len(s) else ' '
        if c.isalnum():
            keep.append(c)
        elif c in '.,' and prev.isdigit() and nxt.isdigit():
            keep.append(c)
        elif c == '-' and nxt.isdigit() and not prev.isalpha():
            keep.append(c)
        elif c == '%' and prev.isdigit() or c in '<>' and nxt.isdigit():
            keep.append(c)
    return ''.join(keep)


def parts(q):
    q = re.sub(r'\[(?![\d,\s–-]+\])[^\]]*\]', ' ', q)
    return [p for p in (norm(x) for x in re.split(r'\.\.\.|…', q)) if p]


def find(ps, page):
    """Parts in order, and never in the middle of a number (42% must not match inside 142%)."""
    i = 0
    for p in ps:
        while True:
            j = page.find(p, i)
            if j < 0:
                return False
            k = j + len(p)
            cut = (p[0].isdigit() and j and page[j - 1] in '0123456789.,-<>'
                   or p[-1].isdigit() and k < len(page) and page[k] in '0123456789%')
            if not cut:
                break
            i = j + 1
        i = k
    return True


def close(q, page):
    n, top = len(q), 0.0
    for i in range(0, max(1, len(page) - n + 1), max(1, n // 4)):
        top = max(top, difflib.SequenceMatcher(None, q, page[i:i + n]).ratio())
    return top


def check(q, first, last, pages):
    ps = parts(q)
    if len(re.sub(r'[\W_]', '', ''.join(ps))) < 12:
        return 'too-short', ''
    if first not in pages or last not in pages:
        hit = next((n for n in sorted(pages) if find(ps, pages[n])), '')
        return 'no-such-page', hit
    if find(ps, ''.join(pages[n] for n in range(first, last + 1))):
        return 'exact', first
    hit = next((n for n in sorted(pages) if find(ps, pages[n])), None)
    if hit:
        return 'other-page', hit
    score, n = max((close(''.join(ps), pages[n]), n) for n in pages)
    return (f'close ({score:.2f})', n) if score >= 0.90 else ('not-found', '')


def main(md, folder):
    pages = {int(re.search(r'p(\d+)\.txt$', f).group(1)): norm(open(f, encoding='utf-8').read())
             for f in glob.glob(os.path.join(folder, 'p*.txt'))}
    if not pages:
        print('no page texts in', folder)
        return 2
    lines = open(md, encoding='utf-8').read().split('\n')
    fences = [i for i, l in enumerate(lines) if l.strip() == '---']
    start = fences[1] + 1 if len(fences) > 1 and fences[0] == 0 else 0
    good = bad = 0
    for ln, line in enumerate(lines[start:], start + 1):
        row = line.lstrip().startswith('|')
        here = 0
        for cell in (line.strip().strip('|').split('|') if row else [line]):
            for m in QRE.finditer(cell):
                q, first = m[1] or m[2], int(m[3])
                v, at = check(q, first, int(m[5]) if m[5] else first, pages)
                here += 1
                good, bad = good + (v == 'exact'), bad + (v != 'exact')
                print(f'{ln:>4}  p. {first:<5} {v:<14} {str(at):<4} {q[:72]}')
        fact = re.match(r'\s*\|\s*(F\d+)\s*\|', line)
        if fact and not here and not re.search(r'read from (Fig|Table)|\[derived\]', line):
            bad += 1
            print(f'{ln:>4}  {fact[1]:<8} NO QUOTE            put "..." (p. N) in one cell of this row')
    print(f'{good + bad} checked · exact {good} · bad {bad}')
    if not good and not bad:
        print('NOTHING TO CHECK: no quote carries its page in the same cell')
        return 2
    return 1 if bad else 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
