"""Check that the Mirqat lessons' ## Matn sections together reproduce the full transcription.

Source: sources/matn-text/mirqat/pAAA-BBB.txt ("=== pNNN" blocks, verified against the scans).
Lessons: each ## Matn is made of segments that start with a page marker <!-- pNNN --> (or
<!-- pNNNb -->, <!-- pNNNc --> for the 2nd, 3rd piece of a page split between lessons).
All segments of all lessons, sorted by marker, must give each page's words exactly once, in order.
Exit 1 on any missing, duplicated or changed word.
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = re.compile(r"<!--\s*p(\d{3})([a-z]?)\s*-->")


def words(s):
    s = s.replace("|", " ").replace("**", "")
    s = re.sub(r"^\s*#{1,6}\s*", "", s, flags=re.M)
    return [w for w in s.split() if not re.fullmatch(r"[-:]{3,}", w) and w != "(no matn)"]


def source_pages():
    pages = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "sources", "matn-text", "mirqat", "p*-*.txt"))):
        cur = None
        for line in open(f, encoding="utf-8"):
            m = re.match(r"=== p(\d{3})", line)
            if m:
                cur = m.group(1); pages[cur] = []
            elif cur:
                pages[cur] += words(line)
    return pages


def lesson_segments():
    segs = []  # (page, suffix, lesson, words)
    for f in sorted(glob.glob(os.path.join(ROOT, "lessons", "mirqat", "*.md"))):
        t = open(f, encoding="utf-8").read().replace("\r\n", "\n")
        m = re.search(r"^## Matn\n(.*?)(?=^## |\Z)", t, re.S | re.M)
        if not m:
            continue
        body, name = m.group(1), os.path.basename(f)[:2]
        parts = MARK.split(body)
        if words(parts[0]):
            segs.append(("???", "", name, words(parts[0])))
        for i in range(1, len(parts), 3):
            segs.append((parts[i], parts[i + 1], name, words(parts[i + 2])))
    return segs


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    src, segs = source_pages(), lesson_segments()
    errs, got, owners = [], {}, {}
    seen = set()
    for p, suf, lesson, ws in sorted(segs):
        if p == "???":
            errs.append(f"lesson {lesson}: text before the first page marker"); continue
        if (p, suf) in seen:
            errs.append(f"p{p}{suf}: marker used twice (lesson {lesson})")
        seen.add((p, suf))
        got.setdefault(p, []).extend(ws)
        owners.setdefault(p, []).append(lesson + suf)
    for p, ws in sorted(src.items()):
        g = got.get(p)
        if g is None:
            if ws: errs.append(f"p{p}: not in any lesson ({len(ws)} words)")
            continue
        if g != ws:
            i = next((k for k in range(min(len(g), len(ws))) if g[k] != ws[k]), min(len(g), len(ws)))
            errs.append(f"p{p} ({','.join(owners[p])}): differs at word {i}: lesson {' '.join(g[i:i+4])!r} vs source {' '.join(ws[i:i+4])!r} ({len(g)} vs {len(ws)} words)")
    for p in sorted(set(got) - set(src)):
        errs.append(f"p{p}: marker for a page with no source block")
    lessons = sorted({s[2] for s in segs})
    print(f"{len(src)} source pages, {len(segs)} segments in {len(lessons)} lessons, {len(errs)} problems")
    for e in errs: print(" ", e)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
