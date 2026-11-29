# Mantiq study project: conventions

Objective: synthesize the course texts into bite-sized lessons and quizzes that build and test understanding. Order and page refs: `syllabus.md`. Source digests: `sources/digests/<book>/` (books: `taysir`, `mirqat`); English text: `sources/text/`. Page images (gitignored): `sources/pages/<book>/pNNN.png` — regenerate with `scripts/render_pages.py`.

## Terms
The Key terms table gives Arabic script, transliteration, and meaning (transliteration: ṣ ḍ ṭ ẓ ḥ ʿ ʾ with macrons ā ī ū). Everywhere else in a lesson (title, prose, examples, questions) write terms in vowelled Arabic script with the English gloss, e.g. كُلِّي (universal); no transliteration outside the table. Use the same English gloss for a term across all lessons.

## Lesson template (`lessons/<book>/NN-slug.md`, NN = syllabus number within the book)
```
# NN. Title
**Objective:** one sentence.
## Key terms
| Arabic | Transliteration | Meaning |
## Explanation   (300-600 words)
## Worked examples
## Common confusions
## Check yourself   (2 blocks, each `:::question` + question, blank line, answer + `:::`; the page hides the answer behind "Show answer")
## Sources   (Taiseer / Tashil / Tamreen page refs)
```
Never invent definitions: take them from the digests. If the digests conflict or are marked [unclear], check the page image or say so in the lesson.

## Quiz schema (`quizzes/<book>/NN-slug.json`)
`{"id":"NN-slug","title":"...","items":[...]}`, 8-12 items. Every item has `type`, `q`, `explanation`, `ref` (source page ref). Types:
- `mcq`: `choices` (list), `answer` (int index)
- `truefalse`: `answer` (bool)
- `classify`: `categories` (list), `items` [{`text`,`category` (int index)}]
- `short`: `model_answer` (self-graded)
Mix recall, application to new examples, and 1-2 items reviewing earlier lessons.

## Al-Mirqat track (`mirqat`)
Refs: **Notes** p (English *Explanatory Notes on Al-Mirqat*, printed page = PDF page), **Mir** p (Arabic scan; scan page = printed page + 1). Same template and quiz schema, plus: `## From the ḥāshiyah` after Common confusions (2-4 insights from al-Bushra, each cited "Mir p.N, ḥāshiyah n") and `## Diagram` where a picture helps. Sources cite Notes and Mir pages plus a "Builds on: Taysir NN" line. Each lesson briefly recaps the Taysir lesson and links to it. Quiz JSON `id` = `mirqat-NN-slug`; quizzes include 1-2 ḥāshiyah items. Glossing: reuse the gloss in `glossary.json` for shared terms; if the Notes gloss differs, give it once in parentheses. Check conflicts with `python scripts/build_glossary.py --conflicts`.

### Diagrams in lessons
:::note
Trees, flows, tables: a ```mermaid fenced block (rendered by mermaid 10.9.1, theme follows dark mode). Venn panels and the square of opposition: inline `<svg>` in the markdown, using `stroke="currentColor"` and `fill="none"` so it follows dark mode. Label nodes with transliteration plus Arabic.
:::

## Workflow
`python scripts/build_manifest.py` then `python scripts/validate_quizzes.py` must pass. Serve with `python -m http.server` from the repo root, open `/web/`. Run `python scripts/build_glossary.py` after lesson key-term changes. After any change to `web/` or the data it renders, test it in the Playwright MCP browser (console errors, screenshot, exercise the changed path) before reporting done. Commit per milestone, no Claude attribution lines.

## Delegation
Digesting scans: Haiku, effort high, ~15 pages per agent, one output file each; spot-check, escalate failures to Sonnet. Lessons/quizzes: Sonnet from a written plan. Planning and review stay in the main session.
