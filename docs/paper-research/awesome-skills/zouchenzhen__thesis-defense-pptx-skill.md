# zouchenzhen/thesis-defense-pptx-skill

URL: https://github.com/zouchenzhen/thesis-defense-pptx-skill
Commit: 7cf83b6
License: Apache 2.0 (per the batch list, I did not open LICENSE), NOTICE names Copyright 2026 zouchenzhen
Category: Submission, Formatting & Conversion

## What it is
A skill that builds an editable thesis defense deck from a thesis PDF or LaTeX project, starting from the school's own .pptx template so the cover, colours, and navigation stay as they are. It exports slides to PNG, makes a contact sheet, and uses PowerPoint COM to check for text overflow. The README is bilingual (English and Chinese). This pass covered the English README only.

## Worth borrowing
- A stale-template text scan before delivery. The skill scans the output deck for leftover words from the template and for unfilled placeholders. Source: `README.en.md`, "What It Does" and "How It Works", step 7. Our `paper_check.py` checks unfilled `[MISSING: ...]` markers and template-like brackets in `.tex`, and it does not check for leftover text carried over from a prior template or a prior paper. A check that a revised paper still contains no phrase from an earlier version is possible with the `--against` copy. Small, but it fits.
- Keep every generated object editable and put the content into the template's own slides, not into images. The README says the deck must stay editable (`Builds editable .pptx decks instead of image-only slides`). This is a slide concern and does not carry to a paper.

## Anti-slop we are missing
Nothing new. The README asks for "conservative academic presentation wording over generic AI presentation copy", but it names no patterns and ships no rules I could read.

## Scripts and resources
- `examples/minimal_markdown/run_example.py`: a runnable example. Not opened. Only worth a look if we build a slide pipeline.
- The other example images and the template .pptx were not opened.

## Leave behind
- The main path needs Microsoft PowerPoint on Windows for COM-based export and overflow checks. The README says so. That is a hard dependency we cannot assume.
- It ships a real university template (`examples/templates/zhengzhou-university-midterm-blank-template.pptx`). The README asks users to confirm they may use school templates, which is fair, but the file itself sits in a public repository and is not ours to redistribute.
- The README's comparison with `ppt-master` is marketing for the author's own tool. Useful as a list of related work, not as evidence of quality.

## Red flags
None seen. The README makes no network calls and asks the model to do nothing unusual. It does not include injection text in what I read. The README says the example images come from a real university template and that they are renders, which is disclosed.

## Read
- README.en.md (first 120 lines)
- NOTICE (all)
- LICENSE, COMMERCIAL.md, CONTRIBUTING.md, README.md (Chinese), and the other 5 markdown files: not opened

Verdict: low
