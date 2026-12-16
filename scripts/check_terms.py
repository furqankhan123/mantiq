"""List banned calques (scripts/term_map.json 'ban') in lesson prose and quiz text.
Skips ## Matn sections and ^[...] footnotes, which quote the source. Usage: python scripts/check_terms.py [files...]"""
import json, pathlib, re, sys
sys.stdout.reconfigure(encoding="utf-8")
root = pathlib.Path(__file__).resolve().parent.parent
tm = json.loads((root / "scripts" / "term_map.json").read_text(encoding="utf-8"))
allow = re.compile(tm.get("allow") or r"(?!x)x", re.I)  # everyday-English uses of a banned word
bans = [(t["ar"], re.compile(t["ban"], re.I)) for t in tm["terms"] if t["ban"]]
BOOKS = re.compile(r"\b(Tamreen|Tashil|Taiseer|(?:al-)?Bushra|Notes|Explanatory Notes)\b")  # "Taysir NN" (lesson track) stays allowed
# source lead-ins ("the matn says", "the English text gives"): state the point, the footnote carries the source
ATTRIB = re.compile(r"\b(?:English text|Mir's)"
                    r"|\b[Tt]he (?:matn|ḥāshiyah|books?|author|commentar(?:y|ies)|notes?)(?:'s)? (?:says|answers|adds|gives|explains|states|notes|lists|defines|mentions|counts|calls|uses|describes|prefers|holds)\b"
                    r"|\b[Aa]ccording to the matn\b")
FN = re.compile(r"\^\[(?:[^\[\]]|\[[^\]]*\])*\]")
files = [pathlib.Path(f).resolve() for f in sys.argv[1:]] or sorted((root / "lessons").glob("*/*.md")) + sorted((root / "quizzes").glob("*/[0-9]*.json"))
hits = 0
for f in files:
    section = ""
    for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("## "): section = line.strip()
        if section in ("## Matn", "## Sources"): continue
        line = allow.sub("", FN.sub("", line))
        for ar, rx in bans:
            for m in rx.finditer(line):
                hits += 1
                print(f"{f.relative_to(root)}:{n}: '{m.group(0)}' ({ar})")
        # commentary books are cited in footnotes and refs, never named in the prose
        # quiz lines: check q/explanation, not the "ref" field
        prose = re.sub(r'"ref"\s*:\s*"(?:[^"\\]|\\.)*"', "", line)
        if '"ref"' not in prose:
            for m in BOOKS.finditer(prose):
                hits += 1
                print(f"{f.relative_to(root)}:{n}: '{m.group(0)}' (book named in prose; cite it in a footnote)")
            if section != "## From the ḥāshiyah":
                for m in ATTRIB.finditer(prose):
                    hits += 1
                    print(f"{f.relative_to(root)}:{n}: '{m.group(0)}' (source lead-in; state the point, cite in a footnote)")
# Reader JSON: English `translation` and `gloss` fields (skipped when explicit files are given)
def reader_texts(d):
    for sc in d.get("sections", []):
        yield "translation", sc.get("translation", "")
        for w in sc.get("words", []): yield "gloss", w.get("gloss", "")
if len(sys.argv) < 2:
    for f in sorted((root / "readers").glob("*/[0-9]*.json")):
        for field, text in reader_texts(json.loads(f.read_text(encoding="utf-8"))):
            for ar, rx in bans:
                for m in rx.finditer(allow.sub("", text)):
                    hits += 1
                    print(f"{f.relative_to(root)}: {field}: '{m.group(0)}' ({ar})")
print(hits, "hits", file=sys.stderr)
sys.exit(1 if hits else 0)
