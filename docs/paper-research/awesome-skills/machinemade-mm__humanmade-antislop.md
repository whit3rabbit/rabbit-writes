# machinemade-mm/humanmade-antislop

URL: https://github.com/machinemade-mm/humanmade-antislop
Commit: 3ff0a78
License: MIT per the batch list
Category: Writing Quality & De-AI

## What it is
One Claude skill ("humanmade") in three layers: a banned-vocabulary and sentence-rule layer, a scientific-writing layer (IMRaD, citation styles, reporting guidelines), and a critical-thinking layer (bias, fallacies, statistics, GRADE). It ships 12 reference files and a LaTeX report style. SKILL.md calls itself original work and credits Wikipedia's AI-writing guide and K-Dense's scientific skills.

## Worth borrowing
- Statistics checklist for the reviewer pass. `references/statistical_pitfalls.md` lists 42 pitfalls. Ours missing from `rabbit-papers/references/review.md`: treating p as the probability the hypothesis is true, reading p above .05 as no effect, "significant" meaning "important", subgroup fishing, outcome switching, CI misreadings (overlapping intervals, ignoring width), and leakage before a split. Our `review.md` has "other explanations" but no statistics pass, and `evaluation.md` asks for uncertainty without checks. Add a short section to both. Most of the content is textbook, but the checklist shape is the useful part.
- Named-fallacy prompts for `review.md`. Two I would use: affirming the consequent ("symptoms improved, so the drug worked", which only a control arm rules out) and base-rate neglect. Our step 3 has the idea without the names.
- HARKing question. Ask whether each hypothesis was stated before the data came in. Named in `common_biases.md`, absent from our review pass. Medium value.
- Statistical wording. In `writing_principles.md`, "highly significant" is reserved for very small p values. Our lexicon has no entry for it. A P2 advisory with no p-value parsing is enough.

## Anti-slop we are missing
- "Highly significant" next to a modest p value. Script-checkable as an advisory. Source: `writing_principles.md`, Accuracy.
- Usage errors from the table in `writing_principles.md`: "data is" and "data are", "i.e." and "e.g.", "affect" and "effect". We have no usage lint for these. The "data is" hits in our code are token features in `stylometry.py` and `corpus.py`, not a check.
- Words from SKILL.md's banned lists that our lexicon lacks: groundbreaking, garner, exemplify, focal point, diverse array, rich heritage, "serves as a reminder", "reflects broader". Garner and exemplify are ordinary academic verbs, so they belong in a register-scoped list, not tier 1.

## Scripts and resources
None. No checker scripts. `assets/scientific_report.sty` and the `.tex` template are LaTeX styling, not checks. I did not read the `.sty` in full.

## Leave behind
- SKILL.md bans en dashes ("never use em dashes or en dashes"). `writing_principles.md` then recommends an en dash for numeric ranges (15 to 20 mg). The two rules contradict each other, and following the SKILL rule would break ranges in scientific text. Our engine should not inherit it.
- SKILL.md names a `research-lookup` step. No such skill is in the repo, so that step is a dangling dependency.
- Some claims about human writing have no source. "Flesch 60 to 70 is acceptable for scientific papers" in `writing_principles.md` is one.
- The process is paragraph by paragraph with a diff for each changed paragraph. It has no verification step of the kind `verify.py` runs, so nothing checks that an edit kept the facts, numbers, and links.

## Red flags
- None seen. SKILL.md and README.md contain no injection text. I searched `assets/` for `write18`, `\immediate`, `\openout`, `\input`, `\read`, `\csname`, `\url`, `shell`, and `http`, and found nothing.

## Read
- `SKILL.md`, full.
- `README.md`, full.
- `references/writing_principles.md`, full.
- `references/common_biases.md`, full.
- `references/logical_fallacies.md`, full.
- `references/statistical_pitfalls.md`, full.
- Not read: `imrad_structure.md`, `citation_styles.md`, `figures_tables.md`, `reporting_guidelines.md`, `evidence_hierarchy.md`, `experimental_design.md`, `scientific_method.md`, `professional_report_formatting.md`, `REPORT_FORMATTING_GUIDE.md`, `scientific_report.sty`, the `.tex` template.

Verdict: low
