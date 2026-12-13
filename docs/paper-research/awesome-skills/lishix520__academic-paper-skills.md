# lishix520/academic-paper-skills

URL: https://github.com/lishix520/academic-paper-skills
Commit: c325557
License: MIT
Category: Academic Writing & Drafting

## What it is

Two Claude Code skills for planning and drafting philosophy and interdisciplinary papers. A "strategist" skill finds a venue, a gap, and an outline. A "composer" skill writes chapter by chapter with a quality gate after each one. Two Python scripts each hold scoring templates. The examples are philosophy papers on consciousness and AI ethics.

## Worth borrowing

- Per-section word budgets from the outline, with a gate at plus or minus 10 percent. The composer's Quality Gate 4A checks word count against the target set in the outline, and `composer/scripts/chapter_quality_check.py` (`analyze_word_count`) computes the variance. We have document-level bands in `skills/rabbit-writes/references/forms/` and nothing per section. A budget checked by a script is cheap and does not depend on a model's opinion. Our `skills/rabbit-papers/SKILL.md` would be the place to add it.
- A gap typology with three kinds: complete (nothing addresses it), partial (something does, incompletely), and controversy (the literature disagrees). Source: `strategist/scripts/gap_analysis.py`, `validate_gap`. Our `skills/rabbit-papers/references/argument.md` splits gaps by structural versus quantitative, which answers a different question (what kind of fix). The controversy kind is missing from ours and worth a row in the gap section, since a controversy gap calls for a different claim verb.
- Evidence count per gap: a gap needs at least three sources, and five earns full marks. This is a weaker form of our "no evidence, no claim" rule in `argument.md`. Worth adopting only as a prompt to read the list, not as a pass mark, because a count says nothing about whether the sources support the gap.
- Recency mix in the reference list. `strategist/scripts/evaluate_samples.py` (`evaluate_time_distribution`) counts recent, current, and classic sources and recommends a mix. A year histogram of the `.bib` file is easy to add to `paper_check.py`. Advisory only.

## Anti-slop we are missing

Nothing new. The repository contains no prose-pattern checks. Its quality concerns are structural (gaps, word counts, section completeness), not sentence-level.

## Scripts and resources

- `strategist/scripts/gap_analysis.py`: required-field and evidence-count checks on gap records. Only the field list and the three-source floor are worth reusing.
- `composer/scripts/chapter_quality_check.py`: the `analyze_word_count` function only. The rest is a score sum (see below).
- `strategist/references/search_strategy.md`: keyword expansion across disciplinary and historical variants (for example, "phenomenological self" AND "consciousness"). Useful as a checklist before a novelty search, and it matches our rule that a novelty claim needs a recorded search. It does not record a date or a search log, which ours does require.

## Leave behind

- Every quality gate is a model's own score. The five chapter dimensions (1 to 4 each) and the seven final dimensions (1 to 10 each) are typed in by the model. `calculate_chapter_score` sums them and compares the total to 16 of 20. The script checks arithmetic, not prose. This is the failure our `review.md` and the engine's design avoid: "a model checking its own work checks nothing."
- Internal inconsistency. `README.md` describes a "7-dimension, 35-point" reviewer simulation with an outline threshold of 28 of 35. `composer/references/writing_standards.md` and `composer/SKILL.md` use 7 dimensions at 10 points each, 70 total, with a failure line of 56 of 70. The two cannot both be right, and the README is the one a reader sees first.
- Fixed section word targets for every paper (for example, an introduction of 1,500 words). Venue limits outrank this, and our guardrail 5 already says so.
- The "Decision Point" interactive flow. It asks the author to approve each step, which is fine, but it is most of the 840-line `composer/SKILL.md`.

## Red flags

None seen in the files read. No hidden text, no network calls in the scripts read, and no instructions aimed at an AI reader beyond the normal skill workflow. The README's install line uses a placeholder username (`yourusername`), which is a stub, not an attack.

## Read

- `README.md` (full)
- `composer/SKILL.md` (headings, and lines 187 to 222)
- `composer/references/writing_standards.md` (headings, and lines 155 to 167)
- `composer/scripts/chapter_quality_check.py` (lines 1 to 80, plus the function list)
- `strategist/SKILL.md` (headings)
- `strategist/scripts/gap_analysis.py` (lines 33 to 60, plus the function list)
- `strategist/scripts/evaluate_samples.py` (function list)
- `strategist/references/search_strategy.md` (grep for recording terms)
- `examples/ai-ethics-paper.md` (first 12 lines)
- `LICENSE` (first 5 lines)

Not read: `composer/scripts/final_evaluation.py`, `strategist/references/quality_standards.md`, `composer/references/section_guides.md`, `CONTRIBUTING.md`, and the bodies of both SKILL.md files.

Verdict: low
