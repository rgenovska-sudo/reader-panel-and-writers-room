#!/usr/bin/env python3
"""Count the data blocks in a folder of reader-panel reports.

Usage:
    python3 tally.py REPORTS_DIR [--personas personas.tsv] [--markdown]

Each report is a .md file that starts with a block of KEY: value lines
(see templates/full-read-brief.md). Missing keys are skipped, so older or
shorter briefs still count.
"""
import argparse
import collections
import os
import re
import statistics
import sys

NUM_RE = re.compile(r"-?\d+(?:\.\d+)?")
INT_RE = re.compile(r"\d+")


def parse_block(text):
    data = {}
    for line in text.splitlines()[:60]:
        line = line.strip().strip("`")
        m = re.match(r"^([A-Z][A-Z0-9_]+):\s*(.*)$", line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            if key not in data:
                data[key] = val
    return data


def first_num(val):
    if not val:
        return None
    m = NUM_RE.search(val)
    return float(m.group()) if m else None


def first_word(val):
    if not val:
        return ""
    return re.split(r"[\s(,;:.]+", val.strip().strip('"').lower(), maxsplit=1)[0]


def label(val):
    v = val.strip().strip('"').lower()
    for opt in ("with caveats", "about the same", "loose ends", "n/a"):
        if v.startswith(opt):
            return opt
    return first_word(val)


def chapters(val):
    if not val or val.strip().lower().startswith(("none", "never", "n/a")):
        return []
    return [int(x) for x in INT_RE.findall(val)]


def load_personas(path):
    groups = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 2:
                groups[parts[0].strip()] = parts[1].strip()
    return groups


def avg(xs):
    return round(statistics.mean(xs), 2) if xs else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("reports_dir")
    ap.add_argument("--personas")
    ap.add_argument("--markdown", action="store_true", help="print Markdown tables")
    ap.add_argument("--unit", default="chapter", help="what the numbered parts are called: chapter, section, scene")
    args = ap.parse_args()

    persona_groups = load_personas(args.personas) if args.personas else {}
    reports = []
    first_screen = []
    for name in sorted(os.listdir(args.reports_dir)):
        if not name.endswith(".md"):
            continue
        with open(os.path.join(args.reports_dir, name), encoding="utf-8") as f:
            d = parse_block(f.read())
        if "KEEP_GOING" in d and "SCORE_OUT_OF_10" not in d:
            first_screen.append(d)
            continue
        if "SCORE_OUT_OF_10" not in d:
            print(f"warning: no data block in {name}", file=sys.stderr)
            continue
        rid = d.get("READER", name[:-3]).strip()
        d["_id"] = rid
        d["_group"] = persona_groups.get(rid) or d.get("GROUP", "?")
        d["_score"] = first_num(d.get("SCORE_OUT_OF_10"))
        reports.append(d)

    if not reports and not first_screen:
        sys.exit("no reports with a data block found")
    if not reports:
        for r in first_screen:
            print(f"First-screen {r.get('READER','?')}: KEEP_GOING {r.get('KEEP_GOING')} | decided at: {r.get('DECIDED_AT','')}")
        return

    scores = [r["_score"] for r in reports if r["_score"] is not None]
    out = []
    out.append(f"Readers: {len(reports)}")
    out.append(f"Average score: {avg(scores)}  (range {min(scores)} to {max(scores)}, median {statistics.median(scores)})")
    stars = [first_num(r.get("AMAZON_STARS")) for r in reports]
    stars = [s for s in stars if s is not None]
    if stars:
        out.append(f"Average stars: {avg(stars)}")

    for key in ["BETTER_THAN_MY_FEED", "PICK_UP_FROM_COVER_AND_BLURB", "BUY_AFTER_SAMPLE", "WOULD_FINISH", "ENDING_WORKED",
                "OPEN_QUESTIONS_AT_END", "PROMISE_KEPT", "RECOMMEND"]:
        c = collections.Counter(label(r.get(key)) for r in reports if r.get(key))
        if c:
            out.append(f"{key}: " + ", ".join(f"{k} {v}" for k, v in c.most_common()))

    for key in ["FIRST_HALF_PULL_1_TO_5", "ORIGINAL_1_TO_5", "INTERESTING_1_TO_5"]:
        xs = [first_num(r.get(key)) for r in reports]
        xs = [x for x in xs if x is not None]
        if xs:
            out.append(f"{key}: {avg(xs)}")

    # Groups
    by_group = collections.defaultdict(list)
    for r in reports:
        if r["_score"] is not None:
            by_group[r["_group"]].append(r["_score"])
    out.append("")
    out.append("By group (average, n, scores):")
    for g in sorted(by_group):
        xs = by_group[g]
        out.append(f"  {g}: {avg(xs)}  (n={len(xs)}; {', '.join(str(x) for x in xs)})")

    # Chapters
    sag = collections.Counter()
    for r in reports:
        for ch in set(chapters(r.get("SAGGED_CHAPTERS"))):
            sag[ch] += 1
    if sag:
        out.append("")
        out.append(f"Sag votes by {args.unit} (most first): " + ", ".join(f"{args.unit} {k}: {v}" for k, v in sag.most_common()))
    stops = collections.Counter()
    for r in reports:
        wf = r.get("WOULD_FINISH", "")
        if first_word(wf) == "no":
            chs = chapters(wf)
            stops[f"{args.unit} {chs[0]}" if chs else wf] += 1
    if stops:
        out.append("Would stop at: " + ", ".join(f"{k} ({v})" for k, v in stops.most_common()))
    hooked = collections.Counter()
    for r in reports:
        chs = chapters(r.get("HOOKED_AT_CHAPTER"))
        hooked[f"{args.unit} {chs[0]}" if chs else "never/blank"] += 1
    if any(r.get("HOOKED_AT_CHAPTER") for r in reports):
        out.append("Hooked at: " + ", ".join(f"{k} ({v})" for k, v in hooked.most_common()))

    if first_screen:
        c = collections.Counter(first_word(r.get("KEEP_GOING")) for r in first_screen)
        out.append("")
        out.append("First-screen readers: " + ", ".join(f"{k} {v}" for k, v in c.most_common()))
        for r in first_screen:
            out.append(f"  [{r.get('READER','?')}] decided at: {r.get('DECIDED_AT','')}")

    # Free text to read by hand
    out.append("")
    out.append("One-line reviews:")
    for r in reports:
        if r.get("ONE_LINE_REVIEW"):
            out.append(f"  [{r['_id']}, {r['_score']}] {r['ONE_LINE_REVIEW']}")
    if any(r.get("ONE_POINT_MORE") for r in reports):
        out.append("")
        out.append("One point more (count these by hand into themes):")
        for r in reports:
            if r.get("ONE_POINT_MORE"):
                out.append(f"  [{r['_id']}] {r['ONE_POINT_MORE']}")

    if args.markdown:
        out.append("")
        out.append("| Group | Average | n |")
        out.append("|---|---|---|")
        for g in sorted(by_group):
            out.append(f"| {g} | {avg(by_group[g])} | {len(by_group[g])} |")
        if sag:
            out.append("")
            out.append(f"| {args.unit.capitalize()} | Sagged for |")
            out.append("|---|---|")
            for k, v in sorted(sag.items(), key=lambda kv: -kv[1]):
                out.append(f"| {k} | {v} of {len(reports)} |")

    print("\n".join(out))


if __name__ == "__main__":
    main()
