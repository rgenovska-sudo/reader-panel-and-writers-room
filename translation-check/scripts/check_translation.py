#!/usr/bin/env python3
"""Mechanical checks on a translation. Catches what readers skim past.

usage:
  check_translation.py TARGET.md [--glossary GLOSSARY.tsv] [--source SOURCE.md]
                       [--target-script cyrillic|greek|latin|...] [--pdf OUT.pdf]

GLOSSARY.tsv: one term per line, "source term<TAB>approved target term<TAB>banned variant;banned variant"
(third column optional). Lines starting with # are ignored.
"""
import argparse, re, sys, unicodedata, collections, subprocess, shutil

def sentences(text):
    return [s.strip() for s in re.split(r'(?<=[.!?…])\s+', text) if len(s.strip()) > 25]

def script_of(ch):
    try:
        return unicodedata.name(ch).split()[0].lower()
    except ValueError:
        return ''

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('target'); ap.add_argument('--glossary'); ap.add_argument('--source')
    ap.add_argument('--target-script'); ap.add_argument('--pdf')
    a = ap.parse_args()
    text = open(a.target, encoding='utf-8').read()
    problems = 0

    # 1. sentences printed twice
    seen = collections.Counter(sentences(text))
    dup = [s for s, n in seen.items() if n > 1]
    print(f'\n## Repeated sentences ({len(dup)})')
    for s in dup[:40]:
        print('-', s[:160]); problems += 1

    # 2. glossary: approved term present, banned variants absent
    if a.glossary:
        print('\n## Glossary')
        for line in open(a.glossary, encoding='utf-8'):
            if not line.strip() or line.startswith('#'):
                continue
            cols = line.rstrip('\n').split('\t')
            src, tgt = cols[0], cols[1] if len(cols) > 1 else ''
            banned = [b for b in (cols[2].split(';') if len(cols) > 2 else []) if b.strip()]
            n_tgt = text.count(tgt) if tgt else 0
            n_src = 0
            if a.source:
                n_src = open(a.source, encoding='utf-8').read().count(src)
            for b in banned:
                n = text.count(b.strip())
                if n:
                    print(f'- BANNED "{b.strip()}" for "{src}" appears {n}x (use "{tgt}")'); problems += 1
            if a.source and n_src and not n_tgt:
                print(f'- "{src}" is in the source {n_src}x but "{tgt}" never appears in the translation'); problems += 1
            elif a.source and n_src and n_tgt < n_src / 2:
                print(f'- "{src}": source {n_src}x, "{tgt}" only {n_tgt}x (inflected forms? other wording?)')

    # 3. words left in another script (untranslated leftovers)
    if a.target_script:
        print(f'\n## Words not in {a.target_script} script (check each: name kept on purpose, or leftover?)')
        words = re.findall(r'\b\w+\b', text)
        odd = collections.Counter(w for w in words
                                  if any(c.isalpha() for c in w)
                                  and script_of(next(c for c in w if c.isalpha())) != a.target_script.lower())
        for w, n in odd.most_common(60):
            print(f'- {w} ({n}x)')

    # 4. leftover English contractions / quote styles from the source
    eng = re.findall(r"\b\w+'(s|t|re|ve|ll|d)\b", text)
    if eng:
        print(f'\n## English-style apostrophes: {len(eng)}'); problems += 1

    # 5. PDF: every page has text (a blank page reads as "the book is broken")
    if a.pdf:
        print('\n## PDF pages')
        if not shutil.which('pdftotext') or not shutil.which('pdfinfo'):
            print('- pdftotext/pdfinfo not installed (poppler-utils); skipped')
        else:
            info = subprocess.run(['pdfinfo', a.pdf], capture_output=True, text=True).stdout
            pages = int(re.search(r'Pages:\s+(\d+)', info).group(1))
            empty = []
            for p in range(1, pages + 1):
                t = subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), a.pdf, '-'],
                                   capture_output=True, text=True).stdout
                if len(t.strip()) < 20:
                    empty.append(p)
            print(f'- {pages} pages; pages with almost no text: {empty or "none"}')
            fonts = subprocess.run(['pdffonts', a.pdf], capture_output=True, text=True).stdout
            if 'Type 3' in fonts:
                print('- a Type 3 font is embedded: check for boxes or missing letters by eye')
            problems += bool(empty)

    print(f'\nDone. {problems} item(s) that need a decision. Everything else above is for a human to glance at.')

if __name__ == '__main__':
    main()
