# Mantiq study project: conventions

Objective: synthesize the course texts into bite-sized lessons and quizzes that build and test understanding. Order and page refs: `syllabus.md`. Source digests: `sources/digests/<book>/` (books: `taysir`, `mirqat`); English text: `sources/text/`. Page images (gitignored): `sources/pages/<book>/pNNN.png` — regenerate with `scripts/render_pages.py`.

## Terms
The Key terms table gives Arabic script, transliteration, and meaning (transliteration: ṣ ḍ ṭ ẓ ḥ ʿ ʾ with macrons ā ī ū). Everywhere else in a lesson (title, prose, examples, questions) write terms in vowelled Arabic script with the English gloss, e.g. كُلِّي (universal); no transliteration outside the table. Use the same English gloss for a term across all lessons. Write fluent English, not calques: `scripts/term_map.json` lists the chosen English term per Arabic term (`use`) and banned variants (`ban`, e.g. "indication" for دَلَالَة, "definer" for مُعَرِّف); `python scripts/check_terms.py` must report 0 hits. Arabic terms use Arabic spelling (ة ي ك), never the Urdu forms (ہ ی ک).

## Lesson template (`lessons/<book>/NN-slug.md`, NN = syllabus number within the book)
```
# NN. Title
**Objective:** one sentence.
## Key terms
| Arabic | Transliteration | Meaning |
## Explanation   (300-600 words; 2-5 `### ` subheadings, one per concept; `#### ` for parallel sub-parts of a concept (kinds, members of a division), never bold lead-ins, a short recap may sit above the first)
## Worked examples
## Common confusions
## Check yourself   (2 blocks, each `:::question` + question, blank line, answer + `:::`; the page hides the answer behind "Show answer")
## Sources   (short list, one bullet per book: page range + what is on it)
```
Never invent definitions: take them from the digests. If the digests conflict or are marked [unclear], check the page image or say so in a footnote.

- **Citations are footnotes.** Put `^[Taiseer p.12.]` or `^[Mir p.34, ḥāshiyah 1.]` right after the claim; no "(Notes p.27)" in running prose. Caveats ([unclear], digest conflicts, "derived, not stated in the book") go in the footnote too. The renderer turns `^[...]` into numbered superscripts with a Notes list.
- **Don't name the commentary books in prose.** Tamreen, Tashil, Taiseer, the Notes and al-Bushra appear only in footnotes, `## Sources` and quiz `ref`. Write "A doubtful statement is تَصَوُّر.^[Tamreen p.8.]", not "Tamreen notes that ...". Where the books disagree, state the point in the text and put the disagreement in the footnote ("^[Tashil p.9 counts it كُلِّيّ; Taiseer p.12 gives it as جُزْئِيّ.]"). State the point; the footnote carries the source. No lead-ins either: not "the matn says", "the ḥāshiyah adds", "the English text gives", "the book says", "Mir's example", "the author adds". "The matn" and "the ḥāshiyah" may be named only where the contrast between text and commentary is the point (a copyist's slip, a correction: "The matn prints X; this is a copyist's slip."), in the `## From the ḥāshiyah` section, and in a quiz ḥāshiyah item's "According to the ḥāshiyah". "Taysir NN" (a course lesson) is not a book name. `check_terms.py` enforces this.
- **Book examples only.** The Explanation is a fluent rendering of the matn and commentaries. Every example comes from the sources, and each worked example ends with a footnote naming its page (and Tamreen exercise). Never invent examples or add unsourced analysis. (Quiz application items may still use new everyday examples.)
- A `## Matn` or `## Khulāṣah` section, if added, is Arabic only; the renderer sets it right to left.

## Quiz schema (`quizzes/<book>/NN-slug.json`)
`{"id":"NN-slug","title":"...","items":[...]}`, 8-12 items. Every item has `type`, `q`, `explanation`, `ref` (source pages plus lesson, e.g. `"Mir p.34, ḥāshiyah 1 (Mirqat 12); Notes p.55"`). `q` carries no source labels: no "Review (Taysir 03):" prefix and no "(Notes p.55)"; `validate_quizzes.py` rejects them. Explanations may say "Taysir 09 gave ...". Types:
- `mcq`: `choices` (list), `answer` (int index)
- `truefalse`: `answer` (bool)
- `classify`: `categories` (list), `items` [{`text`,`category` (int index)}]
- `short`: `model_answer` (self-graded)
Mix recall, application to new examples, and 1-2 items reviewing earlier lessons.

## Al-Mirqat track (`mirqat`)
Refs: **Notes** p (English *Explanatory Notes on Al-Mirqat*, printed page = PDF page), **Mir** p (Arabic scan; scan page = printed page + 1). Same template and quiz schema, plus: `## From the ḥāshiyah` after Common confusions (2-4 insights from al-Bushra, each ending in a footnote `^[Mir p.N, ḥāshiyah n.]`; the scan prints no note numbers, so count note blocks on the page as the digest does, a block carried over from the previous page being note 1) and `## Diagram` where a picture helps. Sources cite Notes and Mir pages plus a "Builds on: Taysir NN" line. Each lesson briefly recaps the Taysir lesson and links to it. Quiz JSON `id` = `mirqat-NN-slug`; quizzes include 1-2 ḥāshiyah items. Glossing: reuse the gloss in `glossary.json` for shared terms; if the Notes gloss differs, give it once in parentheses. Check conflicts with `python scripts/build_glossary.py --conflicts`.

### Diagrams in lessons
:::note
Trees, flows, tables: a ```mermaid fenced block (rendered by mermaid 10.9.1, theme follows dark mode). Venn panels and the square of opposition: inline `<svg>` in the markdown, using `stroke="currentColor"` and `fill="none"` so it follows dark mode. Label nodes with transliteration plus Arabic.
:::

## Matn reader (Mirqat)
Word-by-word reader at `#/read/<id>` (port of the nahw Hidayah reader). Pipeline: `sources/matn-text/mirqat/pAAA-BBB.txt` (matn transcribed from the scans: printed vowels only, Persian/Urdu verse in its printed letters) → each lesson's `## Matn` (Arabic only, page markers `<!-- pNNN -->`, `<!-- pNNNb -->` for a split page; `python scripts/check_matn_coverage.py` must report 0 problems) → `python scripts/export_matn.py` → `pwsh scripts/gen_readers.ps1 [-From N -To N]` (runs `C:\dapps\marginalia-reader-updated\generate.js` on the Claude subscription, context from `scripts/reader_context.py`) → `readers/mirqat/NN-slug.json` via `keep_readers.py` → `python scripts/validate_readers.py`. Never hand-edit reader JSON: put corrections in `readers/mirqat/FIXES.json` (reapplied on every keep): word fixes `{id, ar, n, set, unset}` (`note` is a list of `{kind, msg}`), text fixes `{id, replace: [old, new]}` for translations and glosses. ⚑ only for a word the book probably prints wrongly; move iʿrāb remarks and "it could be X" readings off ⚑. Placement decisions are in `readers/mirqat/PLACEMENT.md`; `validate_readers.py` writes the ⚑/◇/✎ list to `readers/mirqat/REPORT.md`.

## Workflow
`python scripts/build_manifest.py`, then `python scripts/validate_quizzes.py` and `python scripts/check_terms.py`, must pass before each commit. Serve with `python -m http.server` from the repo root, open `/web/`. Run `python scripts/build_glossary.py` after lesson key-term changes. After any change to `web/` or the data it renders, test it in the Playwright MCP browser (console errors, screenshot, exercise the changed path) before reporting done. Commit per milestone, no Claude attribution lines.

## Delegation
Digesting scans: Haiku, effort high, ~15 pages per agent, one output file each; spot-check, escalate failures to Sonnet. Lessons/quizzes: Sonnet from a written plan. Planning and review stay in the main session.
