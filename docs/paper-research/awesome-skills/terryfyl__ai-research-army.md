# terryfyl/ai-research-army

URL: https://github.com/terryfyl/ai-research-army
Commit: 7207037
License: Apache-2.0 (LICENSE)
Category: Autonomous Research Systems

## What it is

A nine-agent pipeline for medical research, from data profiling through statistics, figures, drafting, and a quality gate to a submission package. The README is English. Most skills and methodology files are in Chinese. Its strongest piece is a deterministic statistics checker in `medical-manuscript-review`.

## Worth borrowing

- **Deterministic statistics consistency checks.** `run_symbolic_audit` flags an odds or hazard ratio whose point estimate sits outside its own interval, a CI that crosses 1.0 while the P value says significant, a table cell with the same contradiction, a P of exactly zero, a P above 1, and a sample size in the prose that does not match the sum of table group sizes. Why it helps: our checker covers citations, figures, and abstract numbers, and I could not find a check of this kind in `ours.md`. Each check is a few lines of regex. File: `skills/medical-manuscript-review/scripts/parse_manuscript.py`, lines 235 to 313.
- **Severity by decision impact.** `/qa` in `quality-gate` treats a number that differs between text and table as CRITICAL when the mismatch crosses the 0.05 threshold (p = 0.043 in the text, 0.067 in the data), and it stops the pipeline until the data value wins. Why it helps: a rule that ranks a mismatch by whether it changes the conclusion, which our P0 and P1 scheme does not do. File: `skills/quality-gate/SKILL.md`, D7.
- **Reviewer seat with a blinded slice.** One reviewer sees only Methods, Results, and Tables, with Introduction and Discussion removed, so the author's framing cannot sway it. Why it helps: our `review.md` gives a fresh reviewer the whole manuscript. Adding a results-only seat is cheap. File: `skills/medical-manuscript-review/SKILL.md`, section 2.
- **Revision QA in four layers.** Format, response-to-manuscript alignment, conflicts between responses, then accuracy of the numbers quoted in responses. Why it helps: our rebuttal work is deferred (`docs/paper-research/SOURCES.md`), and this is the most concrete checklist I have seen for it. File: `skills/paper-revision/QUALITY.md`.
- **Prescriptive results wording.** Turn "significant" into a threshold, a difference, or a population a reader can act on. Why it helps: a line for the results section that our `evaluation.md` gestures at with "what the result means". File: `methodology/actionable-findings.md`.

## Anti-slop we are missing

- **Zero p-value in a report.** `P = 0.000` (or `p=0.000`) is a reporting artifact that a reviewer will flag. A script can flag it with no judgment. The drafter's own rules say to write `p<0.001` instead. Source: `skills/manuscript-drafter/SKILL.md`, line 225, and the zero check in `parse_manuscript.py`, line 249. Our engine has no pattern for it.

Everything else I found is already covered. Causal verbs on observational data are in our strength ladder. Hedge stacks and "studies show" are in our catalog.

## Scripts and resources

- `skills/medical-manuscript-review/scripts/parse_manuscript.py`: the checks above. Worth reopening.
- `skills/medical-manuscript-review/prompts/seat_c_devil_arbiter.md`: drops any finding that has no exact page, paragraph, or table coordinate. Our review table already asks for a location and a quote.
- `skills/medical-manuscript-review/tests/test_open_source_skill.py`: tests for the parser. I did not open it.

## Leave behind

- **The AIGC score.** `/qa aigc` in `quality-gate` scores paragraphs for how machine-like they read and fits a linear map to a commercial detector. It then tells the author which rewrites lower the score. The skill says its own estimate is off by 16 to 17 percent. Its target is a detector score, not better writing, so I would not take the goal or the calibration.
- **The regex is narrow.** The P-value patterns need a leading zero, so `P < .001`, the common journal form, is not matched. The sample-size pattern takes any `N = 123` in a paragraph, so a count that is not a sample size can reach the check. I did not run the script, so these are readings of the regex, not measured misses.
- **Process overhead.** Nine agents, numbered phases, stage gates, and a tracker binary. Most of it duplicates what our skills do in a single pass.
- **Hard-coded paths.** `quality-gate` names a home-directory path for its action tracker.

## Red flags

- The README says "0 bytes uploaded" for `medical-manuscript-review`. The same skill dispatches each review seat to another model CLI when several are installed, and those CLIs are external services. I did not confirm how the dispatch works, so the claim and the design do not obviously match.
- `manuscript-drafter` describes a full-text download chain that falls back to a Sci-Hub-based tool, and a CNKI proxy with browser automation. Retrieving paywalled full text this way is a policy and licensing risk for us. Do not copy it.
- The README carries a star badge and a promotional tone. I did not weigh either.

## Read

- `README_EN.md`
- `skills/paper-revision/QUALITY.md`
- `methodology/narrative-first.md`
- `skills/medical-manuscript-review/SKILL.md`
- `skills/medical-manuscript-review/scripts/parse_manuscript.py` (lines 235 to 313)
- `skills/manuscript-drafter/SKILL.md` (lines 200 to 260 only)
- `skills/quality-gate/SKILL.md` (lines 63 to 84 and 250 to 306)
- Section headings only, not read in full: `skills/review-engine/SKILL.md`, `methodology/quality-philosophy.md`, `methodology/actionable-findings.md`, `methodology/serial-chain.md`, `skills/paper-revision/WORKFLOW.md`, `skills/quality-gate/SKILL.md`.

Not read: the other 25 or so skills, `public_release/C052/` (a worked example with a manuscript and an analysis script), `agents/*`, `install.sh`, `validators/`, `skills/statistical-analysis/scripts/assumption_checks.py`.

Chinese-only parts: the AIGC rewrite list is written around Chinese phrasing, so it does not carry over. The statistics checks, the severity rule, and the blinded slice are language-neutral.

Verdict: medium
