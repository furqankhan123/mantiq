# Mantiq study project

**Objective:** Synthesize the course texts and produce bite-sized lessons and quizzes through which my understanding is built and tested.

## What is Mantiq?
Mantiq (منطق, Arabic/Islamic logic) is the discipline that guards the mind against error in reasoning. It studies how concepts (taṣawwurāt) are defined and how judgements (taṣdīqāt) are combined into arguments (ḥujjah, qiyās).

## Sources
| File (gitignored PDF) | Language | Role |
|---|---|---|
| Taiseer ul Mantiq (51p) | Urdu, scan | primary beginner text |
| Tashil e Taysir ul Mantiq (86p) | Urdu, scan | commentary with exercises and footnotes |
| Tamreen ul Mantiq (64p) | Urdu, scan | exercise workbook |
| Taysir al-Mantiq Made Easy, Parts One/Two | English | partial translation |
| Al-Mirqat with Al-Bushra (121p) | Arabic, scan | phase 2 |
| Explanatory Notes on Al-Mirqat (138p) | English | phase 2 |

## Layout
- `syllabus.md`: the 23 lessons with page refs in each book
- `lessons/taysir/NN-slug.md`: lessons
- `quizzes/taysir/NN-slug.json`, `quizzes/manifest.json`: quizzes
- `web/`: static study page (lessons + quizzes + progress in localStorage)
- `sources/digests/`: English digests of the scanned Urdu pages; `sources/text/`: text-layer extracts; `sources/pages/`: page renders (gitignored)
- `scripts/`: tooling; `CLAUDE.md`: conventions

## How to study
1. `python -m http.server` in this folder, open http://localhost:8000/web/
2. For each lesson: read it, take its quiz, read the explanations.
3. Use "Review missed" until the list is empty.

## Regenerating sources
Put the PDFs in the repo root, then:
```
python scripts/render_pages.py "Taiseer ul Mantiq.pdf" sources/pages/taiseer
python scripts/render_pages.py TASHIL_E_TAYSIR_UL_MANTIQ.pdf sources/pages/tashil
python scripts/render_pages.py TAMREEN_UL_MANTIQ.pdf sources/pages/tamreen
python scripts/extract_text.py "Part One - Taysir al Mantiq.pdf" "Part Two Taysir al Mantiq.pdf"
python scripts/build_manifest.py && python scripts/validate_quizzes.py
```

## Roadmap
Phase 1: all of Taysir al-Mantiq (this). Phase 2 (done): Al-Mirqat as a separate track `mirqat`, from the English explanatory notes and the Arabic scan.
