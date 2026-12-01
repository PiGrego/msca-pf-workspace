#!/usr/bin/env python3
"""quote_check.py — check every page-cited quote of an analysis against the PDF's page text.

Usage: python quote_check.py <analysis.md> <pages_dir from pdf_text.py>
A quote is a "double-quoted" passage of 12+ characters followed, on the same line and in the same table
cell, by its page: (p. 12) · p. 4/514 (PDF page / printed page) · pp. 3–4. Letters and digits only are
compared, so a garbled symbol or a line-end hyphen does not break a match. "..." inside a quote splits it
into parts that must appear in order; [inserted words] are skipped, numeric citations such as [30] are kept.
Verdicts: exact · exact-other-page (found, page given) · close (≥ 0.90, page given) · not-found.
Exit code 0 = every quote exact · 1 = at least one is not · 2 = a light or deep analysis with no checkable
quote (the quote and its page mark must share a cell).
"""
import difflib
import glob
import os
import re
import sys
import unicodedata

LIG = {'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'}
QRE = re.compile(r'["“]([^"”]{12,}?)["”][^"“\n]*?\(?\bpp?\.\s*(\d+)(?:\s*/\s*(\d+))?(?:\s*[–-]\s*(\d+))?')


def norm(s):
    s = unicodedata.normalize('NFKC', s)
    for a, b in LIG.items():
        s = s.replace(a, b)
    s = re.sub(r'(\w)[-‐‑]\s*\n\s*(\w)', r'\1\2', s)
    return re.sub(r'[\W_]+', '', s.lower())


def quotes(md):
    out = []
    for ln, line in enumerate(open(md, encoding='utf-8').read().splitlines(), 1):
        cells = line.strip().strip('|').split('|') if line.lstrip().startswith('|') else [line]
        for c in cells:
            for m in QRE.finditer(c):
                first = int(m.group(2))
                last = int(m.group(4)) if m.group(4) else first
                out.append((ln, m.group(1), first, last, m.group(3)))
    return out


def parts(q):
    q = re.sub(r'\[(?![\d,\s–-]+\])[^\]]*\]', ' ', q)
    return [p for p in (norm(x) for x in re.split(r'\.\.\.|…', q)) if p]


def in_order(ps, page):
    i = 0
    for p in ps:
        j = page.find(p, i)
        if j < 0:
            return False
        i = j + len(p)
    return True


def best(q, page):
    n, top = len(q), 0.0
    for i in range(0, max(1, len(page) - n + 1), max(1, n // 4)):
        top = max(top, difflib.SequenceMatcher(None, q, page[i:i + n]).ratio())
    return top


def main(md, folder):
    pages = {int(re.search(r'p(\d+)\.txt$', f).group(1)): norm(open(f, encoding='utf-8').read())
             for f in glob.glob(os.path.join(folder, 'p*.txt'))}
    if not pages:
        print('no page texts in', folder)
        return 2
    rows = []
    for ln, q, first, last, printed in quotes(md):
        ps, cited = parts(q), [n for n in range(first, last + 1) if n in pages]
        span = ''.join(pages[n] for n in cited)
        if cited and in_order(ps, span):
            verdict, where = 'exact', first
        else:
            hit = next((n for n in sorted(pages) if in_order(ps, pages[n])), None)
            if hit:
                verdict, where = ('exact-other-page' if cited else 'exact (printed page)'), hit
            else:
                score, where = max((best(''.join(ps), pages[n]), n) for n in pages)
                verdict = f'close ({score:.2f})' if score >= 0.90 else 'not-found'
                where = where if score >= 0.90 else ''
        rows.append(verdict)
        print(f'{ln:>4}  p. {first}{"/" + printed if printed else "":<6} {verdict:<22} {str(where):<4} {q[:70]}')
    good = sum(v in ('exact', 'exact (printed page)') for v in rows)
    print(f'{len(rows)} quotes · exact {good} · other {len(rows) - good}')
    depth = re.search(r'(?m)\bdepth:\s*(\w+)', open(md, encoding='utf-8').read()[:3000])
    if not rows and depth and depth.group(1) in ('light', 'deep'):
        print('NO CHECKABLE QUOTE: put each quote and its page in the same cell, e.g. "..." (p. 4)')
        return 2
    return 0 if good == len(rows) else 1


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
