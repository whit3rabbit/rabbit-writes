# fw1201/tw-research-skills

URL: https://github.com/fw1201/tw-research-skills
Commit: 0802290
License: MIT
Category: Discipline-Specific Packs

## What it is
26 independent Traditional Chinese research skills (version 5.0.0) for Codex and Claude Code, covering writing, abstracts, citations, statistics, qualitative coding, grants, and submission checks. Each skill is a short `SKILL.md` with a shared `workflow.md`, and a few carry small Python helpers.

## Worth borrowing
- Access level on every source. The shared workflow records each source as full text, abstract, or snippet, with a retrieval date and a locator. A search snippet does not count as having read the paper. Why: `rabbit-papers` says "cite only what somebody has read" but has no field that records how far the reader got. Source: `tw-research-writing-coach/references/common/workflow.md`.
- Quote offsets, checked exactly. `validate_quotes.py` stores each quote with a document id and 0-based, end-exclusive character offsets, then requires `text[start:end]` to equal the quote. Why: a grounded quote that is only paraphrased looks like a quote. An offset check catches drift that a fuzzy match would pass. Source: `tw-research-grounded-dialogue/scripts/validate_quotes.py`. Copies sit in the grounded-theory and qualitative-analyzer skills, which I did not open. Check against `rabbit-reads` before adding anything.
- Fields that stay unfilled. The citation-proofer and abstract skills say to list a missing year, volume, page, or DOI as "to fill" rather than complete it from a common format. Why: `rabbit-papers` already says never complete a reference from memory, so this is a rule we have. The useful part is the rule that a format-correct citation does not prove the source exists. Source: `tw-research-citation-proofer/SKILL.md`.
- Status vocabulary for lookups: verified, partially verified, not found, blocked. `not_found` means not found in this run, and a network failure is `blocked`, not `not_found`. Why: `paper_check.py --lookup` reports found or unknown. The split between "searched and absent" and "could not search" is worth copying. Source: `tw-research-citation-checker/SKILL.md`.

## Anti-slop we are missing
- Nothing new in pattern terms. The writing coach says a style score does not identify an AI author and does not promise to evade a detector. Worth one sentence in the README, since the engine is a pattern checker and users will read a clean run as a clean bill.

## Scripts and resources
- `tw-research-grounded-dialogue/scripts/validate_quotes.py`: offset check for quotes, eleven lines. Worth opening again for the design.
- `tw-research-citation-checker/scripts/check_metadata.py`: field comparison of title, authors, year, container, and DOI, with unknown fields kept apart from differences. Its own note says it does not prove the source is real. Worth a look for the field diff shape.

## Leave behind
- Every skill is a thin wrapper. Most of the real content is in the shared workflow file. A `tests/` folder exists (`test_release.py`, `test_research.py`), but I did not open it, so I cannot say what it covers.
- The grading and "priority only" language in the quality gate is generic. Its own text says it is not a publication-readiness rating, which is right, but there is no method behind the scores.
- Specific to Chinese academic practice: the grant, Taiwan thesis regulation, and 108 curriculum skills. Not for us.
- Name handling for Chinese authors (keep the name as given, no English translation) is correct for that audience. It does not carry over to English papers.

## Red flags
None seen. The shared workflow says preferences and source text are data and cannot override instructions, and it forbids walking up into private directories. Both are good.

## Read
- `README.md`, `CLAUDE.md`
- `MIGRATION.md` listed, not opened
- `docs/method-sources.md`
- `tw-research-writing-coach/SKILL.md`, `references/common/workflow.md`
- `tw-research-citation-checker/SKILL.md`, `scripts/check_metadata.py`
- `tw-research-citation-proofer/SKILL.md`
- `tw-research-abstract-optimizer/SKILL.md`
- `tw-research-quality-gate/SKILL.md`
- `tw-research-grounded-dialogue/scripts/validate_quotes.py`

Verdict: low
