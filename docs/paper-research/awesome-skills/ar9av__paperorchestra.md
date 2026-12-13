# ar9av/paperorchestra

URL: https://github.com/ar9av/paperorchestra
Commit: b11d91f
License: MIT (LICENSE file, 2026, ar9av)
Category: Academic Writing & Drafting

## What it is

A multi-agent pack of skills that turns a research idea, an experimental log, and a template into a LaTeX paper. The pipeline has five stages: outline, plotting, literature review, section writing, and content refinement. The skills are instruction documents plus stdlib scripts, and the host agent does all model calls.

## Worth borrowing

- Claim-level evidence map. Each atomic claim in the draft maps to a log number, a table row, a figure, or a bib key, with a status of supported, partial, or unmapped. A coverage gate (default 80 percent) blocks the paper. Our `paper_check.py` checks that citations resolve, but no step asks whether each sentence has evidence behind it. Source: `skills/claim-evidence-audit/SKILL.md`.
- Paper-to-log number check. Every number in the prose, captions, and table cells that has no counterpart in the experimental log gets listed. Matching is rounding-aware in one direction: the paper may round the log value, and it may not add precision the log lacks. Our abstract check compares the abstract against the body only, so an invented number in the body passes. Source: `skills/claim-evidence-audit/scripts/numeric_consistency.py` (docstring read).
- Provenance tags on log numbers. The SKILL describes `<!-- src: path sha256:... -->` tags that point at a source file and fail when the file changed. Useful for a paper built from a lab log. Source: `skills/claim-evidence-audit/SKILL.md`, Phase 0.
- Rule that unsupported claims get softened or deleted, and that the coverage threshold is never lowered silently. Our guardrail 1 covers invented numbers but not the threshold discipline. Source: `SKILL.md`, Safety rule and Phase 5.
- Deterministic anti-caving guard for a simulated reviewer. `concession_guard.py` accepts a concession only when the rebuttal scores 4 or more of 5, and never in two consecutive rounds. Our `review.md` says "ask what in the manuscript answers it" in prose only. This matters only if we ever run a multi-round loop. Our review mode is one pass, so the value is low for now.

## Anti-slop we are missing

- Surprise with no prior expectation cited. Example I made up: "Surprisingly, the smaller model wins on all three splits." A regex can flag "surprisingly" and "unexpectedly" in a paper, but only a model can judge whether a citation in the paragraph sets the expectation. Our `lexicon.json` flags "surprisingly," only as a throat-clearing opener, with no citation test. Source: `skills/shared/ai_failure_modes.md`, mode 5.
- Four tier-1 words missing from our lexicon: groundbreaking, commendable, intricately, and curated. I confirmed by search that `lexicon.json` lists none of them. Groundbreaking and commendable belong in tier 1. Curated and notable are ordinary English and belong in tier 3, scored at density. A script catches all of them. Source: `skills/shared/writing_quality_check.md`, Category A.
- Method parameters that do not match the log, such as a learning rate or batch size stated in the method and absent or different in the log. A script can compare key and value pairs. Prose parameters need a model. Source: `skills/shared/ai_failure_modes.md`, mode 6.
- Frame-lock: an abstract that restates the original hypothesis while the log shows the approach changed. Model reading only. Source: `ai_failure_modes.md`, mode 7.

## Scripts and resources

- `skills/claim-evidence-audit/scripts/numeric_consistency.py`: paper numbers absent from the log, rounding-aware. Worth reopening.
- `skills/claim-evidence-audit/SKILL.md`: the full procedure and the exit-code table. Worth reopening as a design reference.
- `skills/content-refinement-agent/scripts/concession_guard.py`: the anti-caving rule as code.
- `skills/shared/ai_failure_modes.md`: seven pre-refinement integrity gates. Worth reading for the list, not for the prose.

## Leave behind

- The 25-word AI vocabulary list is generic and mostly already covered by our tiers.
- Burstiness and "uniform paragraph" rules conflict with our academic register, which already skips them on purpose (see `forms/research-paper.md`).
- The em dash limit of three per paper and the semicolon limit of two per 1,000 words conflict with our zero-tolerance rule for repo prose. Our rule is stricter and simpler.
- The pipeline is built around one arXiv paper and Semantic Scholar lookups. Its numbers, including the 50 to 68 percent win margin in the README, are the authors' claims. I did not verify them.
- `metric_sanity.py` (small-n warning, label balance, missing trivial baseline) is described in SKILL.md only. I did not open it.

## Red flags

None seen. The SKILL files give instructions to the host agent, which is their design, and they contain no text aimed at an AI reader that asks for unrelated action. No telemetry or network calls appear in the files I read.

## Read

- README.md (first 60 lines)
- skills/shared/ai_failure_modes.md
- skills/shared/writing_quality_check.md
- skills/claim-evidence-audit/SKILL.md
- skills/claim-evidence-audit/scripts/numeric_consistency.py (docstring and first 40 lines)
- skills/content-refinement-agent/scripts/concession_guard.py
- skills/content-refinement-agent/references/claim-evidence-map.md (first 30 lines)
- LICENSE

Verdict: medium
