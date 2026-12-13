# wjgoarxiv/autoresearch-skill

URL: https://github.com/wjgoarxiv/autoresearch-skill
Commit: c4c5948
License: MIT (LICENSE, Copyright 2026 wjgoarxiv)
Category: Autonomous Research Systems

## What it is

A toolkit of ten commands built on Karpathy's autoresearch loop: edit, run a metric, keep or revert, log, repeat. Most commands target optimization and code work (fix, ship, security, debug). Two of them, `predict` and `reason`, are multi-persona or multi-judge deliberation protocols that could feed a review pass.

## Worth borrowing

- **Independent first positions, then cross-examination.** In `predict`, each persona writes its position before any persona sees the others. Why it helps: our `review.md` gives one fresh reviewer one pass, with no structure for disagreement between reviewers. File: `skills/predict/SKILL.md`, Phases 3 to 5.
- **Herd check on reviewer flips.** After rebuttals, count how many reviewers changed their side. A flip is marked as persuasion, evidence, or social pressure, and a flip for social pressure reverts. Why it helps: a rule for a simulated reviewer panel that our review mode lacks. File: `skills/predict/SKILL.md`, Phase 7.
- **Anonymized claim IDs for judges.** In `reason`, each argument gets an ID before critique, and judges see only IDs until the verdict is written. Why it helps: a blinding step for a self-review of our own draft, so a reviewer does not weight a claim by the section it sits in. File: `skills/reason/SKILL.md`, Phase 2 and Anti-Anchoring.
- **A convergence rule that rejects one unchallenged round.** `reason` will not call a position settled until it has faced at least one rebuttal. Why it helps: a stated stopping rule for the review pass in `review.md`. File: `skills/reason/SKILL.md`, Phase 6 and Edge Cases.
- **Keep the failed attempts in the record.** Their results log has a `reverted` and a `guard_violation` status next to `kept`. Why it helps: a concrete form of our guardrail 3 for an experiment log. File: `references/results-logging.md`.
- **One change per revision.** Their core principle is that a compound change makes the cause of a gain unknown. Why it helps: a stated reason for our `revise` mode's edit-by-edit approach with `paper_check.py --against`. File: `references/core-principles.md`, principle 3.

## Anti-slop we are missing

Nothing new. The repository has no prose-style rules, and its review personas do not target writing patterns.

## Scripts and resources

- `skills/reason/SKILL.md`: the blind-judge protocol and its verdict template. Worth reopening if we build a review mode with more than one judge.
- `skills/predict/persona-templates.md`: persona definitions. Not opened. I would not reuse them, since the reviewer roles should come from the venue, not from generic personas.

## Leave behind

- The "sealed" ID map in `reason` is only an instruction to the same agent that writes the file. Nothing stops it from reading the file mid-debate. The blinding is a convention, not a control, and the word "crypto-random" overstates it, since the model generates the IDs.
- The entropy formula in `predict` says "normalized to [0, 1]" but gives no normalization. A two-way split gives 1.0 and a three-way split can exceed 1.0 before normalization. The flip threshold (70%) and the diversity threshold (0.5) are unvalidated.
- The autonomy directive ("NEVER STOP", "NEVER ASK") tells an agent to run Bash in an unattended loop. It has a prompt-injection boundary, but it is still a risk we would not copy.
- The ML and optimization workflows (benchmarks, sort timing, RMSE evaluators) do not apply to papers.

## Red flags

- The root `SKILL.md` lists WebFetch and WebSearch among allowed tools, and its loop runs without stopping. It also says to treat papers, web pages, and logs as untrusted data, which is correct.
- No injected instructions seen in the files I read.
- The root `SKILL.md` quick start runs `nohup bash scripts/autoresearch-loop.sh` overnight. I did not open that script or `release.sh`.

## Read

- `SKILL.md`
- `skills/predict/SKILL.md`
- `skills/reason/SKILL.md`
- `skills/autoresearch/evaluator-contract.md`
- `references/core-principles.md`
- `references/results-logging.md`

Not read: `skills/scenario/`, `skills/ship/`, `skills/security/`, `skills/debug/`, `skills/fix/`, `skills/learn/`, `skills/plan/`, `guide/`, `examples/`, `evals/`, `scripts/`, `tests/`, `COMPARISON.md`, `README.md`. The listed `README.md` and `COMPARISON.md` were not opened.

Verdict: low
