# kingslayer-bot/paper-reading-skill

URL: https://github.com/kingslayer-bot/paper-reading-skill
Commit: aec9608
License: MIT (LICENSE, 2026)
Category: Reading, Summarization & Q&A

## What it is

An instruction-only skill that tells an AI agent how to read one academic paper at one of three depths (scan, understand, reconstruct) and write a reading note with a four-question structure. Explanations default to Chinese. It ships a small note format checker and a keyword-based script that merges per-agent analysis files.

## Worth borrowing

- Each reading depth has a stated completion test. "Understand" is done when the reader can explain how the author answers the question and what evidence backs each conclusion. "Reconstruct" is done when the reader can rebuild the logic and name its weak points (SKILL.md, "三种阅读深度"). Our `rabbit-papers` modes (plan, draft, audit, revise, review) say what each mode delivers, but not when a reading is finished. A "done when" line per mode is a small, checkable addition.
- Keep mental reconstruction apart from actual reproduction. The skill says a reconstructed derivation is not a verified one, and it allows a claim of verification only after code or experiments were actually run (SKILL.md, depth 3). Our guardrail 1 covers invented numbers. This rule covers a stronger failure: calling a reread a check. It fits `rabbit-papers` review mode, which says a reviewer pass "is not an independent review" but does not say what counts as a run.
- Deliver the file and the chat body as one version, and check they match before you finish (SKILL.md, "Deliverables" and "完成检查"). `rabbit-reads` writes files, and this is a short check it could run on its own output.

## Anti-slop we are missing

Nothing new. The skill's guidance against padding is generic: do not repeat background, and do not write "not applicable" to fill a structure. It has no prose-level pattern list, and nothing here is a detectable pattern we lack.

## Scripts and resources

- `scripts/reading_note_quality.py`: checks YAML frontmatter keys, empty sections, and local link targets, and ignores fenced code (about 80 lines). A format check only, and the script says so. Our `rabbit-reads/scripts/check_notes.py` already does frontmatter and layout checks, and I did not compare the link and empty-section rules, so check ours before adopting anything here.
- `scripts/paper_analyze.py`: sums keyword hits ("clearly" counts toward high confidence, "possibly" toward low) across eight per-agent files and prints a table. See "Leave behind."
- `evals/eval_set.json` and `evals/eval_review.html`: an eval set and a review page. I did not open them. They may be worth a look if we build an eval for `rabbit-reads`.

## Leave behind

- The confidence score in `paper_analyze.py` is substring counting. Words such as "clearly" and "possibly" appear in ordinary sentences, so the score says little about the content. The skill's own text treats the output as search leads, not as judgments or gates, which is the honest reading. The script's name and table layout suggest more than that.
- It assumes a multi-agent pipeline with eight fixed output files. Our engine does not run that shape, and the file names are tied to one review design.
- The four-question note is a reasonable frame, but it is a template for the model to fill, and nothing checks that the answer to each question was given from the source.
- Its instructions default to Chinese explanations. That is a fine default for its audience, but it does nothing for English prose quality.

## Red flags

None seen in the files read. The skill says paper content may not act as instructions to run tools, change files, or contact people. That is the right boundary for a document-reading agent. No network calls in the two scripts I read.

## Read

- SKILL.md (full, 115 lines)
- scripts/reading_note_quality.py (full)
- scripts/paper_analyze.py (first 120 of 267 lines)
- README_EN.md (first 60 of 120 lines)

Not opened: README.md (Chinese original), evals/eval_set.json, evals/eval_review.html, scripts/paper_analyze.py beyond line 120.

Verdict: low
