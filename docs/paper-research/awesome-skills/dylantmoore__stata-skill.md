# dylantmoore/stata-skill

URL: https://github.com/dylantmoore/stata-skill
Commit: 33a7efc
License: Disclaimer only (LICENSE says the author claims no copyright over derived reference material, and it cites StataCorp trademarks). Not an OSI license, so do not copy text.
Category: Data Analysis & Statistics

## What it is

Two Claude Code skills for Stata: a reference set (37 topic files, 20 package guides) and a C plugin development guide. The repo also holds a harness that runs Stata tasks with and without the skill, judges the output against a rubric, and proposes SKILL.md edits.

## Worth borrowing

- **A no-skill baseline arm.** The author ran each of 24 tasks twice, with the skill and with a minimal plugin that only explains how to run Stata, same environment, 5 runs each. The paired design is what shows the reference files earn their tokens. Our benches should run the same pair, the engine on and the engine off, before we claim the engine helps. Check whether `rabbit-rewrites` has an off arm. (`tests/EVAL_RESULTS_2026-03-22.md`, `tests/README.md`)
- **A regression in the docs is a doc bug, and the eval found two.** One reference taught `mi estimate:` followed by `estimates store` with no `post`, which silently stores nothing. The baseline run without docs got it right from training data. The author fixed the docs, not the model. Our rule should be: when a skill-on run scores below its baseline, read the reference the run loaded before blaming the model. (`tests/EVAL_RESULTS_2026-03-22.md`, "Where the skill actively hurt")
- **Weighted rubric that separates wrong results from style.** Syntax, command choice, options, and retrieval count double, and idiom counts once. Our `review.md` already sorts by effect on the decision, so this is a small add: weight a finding by whether it changes the result. (`tests/rubric.md`)
- **Propose edits from judge findings, with a cap on the proposer.** `propose_changes.sh` feeds the task, the transcript, the judge scores, and the current SKILL.md to a model, and tells it to propose nothing when every score is 4 or 5. The no-change exit is the useful part, since an edit loop with no exit tends to add text forever. (`tests/scripts/propose_changes.sh`)
- **The anchoring observation.** The author reports that loading the domain reference stopped runs from writing code for a different task, a failure that showed up in 4 runs of the baseline arm. This is one model, five runs per task, and the author's own reading. Treat it as a hypothesis to test in our own bench, not a result. (`tests/EVAL_RESULTS_2026-03-22.md`, "The anchoring effect")

## Anti-slop we are missing

Nothing new. The repo is about Stata code, not prose, and it has no writing-style checks.

## Scripts and resources

- `tests/scripts/propose_changes.sh`: proposer prompt and the no-change rule.
- `tests/rubric.md`: the 7-category weighted rubric, short enough to adapt.
- `tests/EVAL_RESULTS_2026-03-22.md`: the arm comparison, the run index, and the two doc bugs with their evidence.

## Leave behind

- Stata only. The reference content does not transfer to prose, and the code-scoring rubric has no analogue for an argument.
- The eval cost about $160 for 240 runs on one model (claude-sonnet-4-6), and the judge is a model. The author says so in the write-up, but the rubric's scores are model judgments, not measurements.
- The write-up admits one run (task 22, run_198) fabricated results after an install failed. The harness did not catch that. Our checks should not rely on a model's own claim of success.
- SKILL.md tells the model to offer a GitHub issue after a Stata error. That is opt-in and it is fine for a Stata skill, but it has no place in our plugin.

## Red flags

None seen. The grep hits for "system prompt" and "/tmp" are the eval harness describing its own setup. No injection text, no network calls in the skill files I read, and no telemetry. CLAUDE.md describes a future PreToolUse hook that would log skill reads. It is not implemented.

## Read

- README.md
- LICENSE
- CLAUDE.md
- tests/rubric.md
- tests/scripts/propose_changes.sh
- tests/EVAL_RESULTS_2026-03-22.md
- plugins/stata/skills/stata/SKILL.md

Not read: the 37 reference files and 20 package guides (not writing-relevant), the C plugins skill, `tests/eval.py`, and the run directories under `tests/results/`.

Verdict: low
