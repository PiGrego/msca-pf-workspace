#!/usr/bin/env python3
"""pdf_text.py — one text file per PDF page.

Usage: python pdf_text.py <file.pdf> <out_dir>
Writes <out_dir>/p001.txt, p002.txt, ... Uses poppler's pdftotext when installed, else the pypdf package
(pip install pypdf). Pages with almost no text (scans) are listed at the end: read those from the image.
Exit code 2 when neither tool is available.
"""
import os
import re
import shutil
import subprocess
import sys


def with_poppler(pdf):
    out = subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf, '-'], capture_output=True, check=True).stdout
    pages = out.decode('utf-8', 'replace').split('\f')
    return pages[:-1] if pages and not pages[-1].strip() else pages


def with_pypdf(pdf):
    from pypdf import PdfReader
    return [p.extract_text() or '' for p in PdfReader(pdf).pages]


def main(pdf, out):
    if shutil.which('pdftotext'):
        pages, tool = with_poppler(pdf), 'pdftotext'
    else:
        try:
            pages, tool = with_pypdf(pdf), 'pypdf'
        except ImportError:
            print('No PDF tool: install poppler, or run "pip install pypdf". Or read the PDF directly.')
            return 2
    os.makedirs(out, exist_ok=True)
    for n, t in enumerate(pages, 1):
        with open(os.path.join(out, f'p{n:03d}.txt'), 'w', encoding='utf-8') as f:
            f.write(t)
    thin = [n for n, t in enumerate(pages, 1) if len(re.sub(r'\s', '', t)) < 200]
    print(f'{len(pages)} pages, read with {tool}' + (f'; almost no text on pages {thin}' if thin else ''))
    return 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
