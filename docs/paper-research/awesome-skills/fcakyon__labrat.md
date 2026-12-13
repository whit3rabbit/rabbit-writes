# fcakyon/labrat

URL: https://github.com/fcakyon/labrat
Commit: d83dd28
License: MIT (LICENSE, Copyright 2026 Fatih Cagatay Akyon)
Category: Autonomous Research Systems

## What it is

A plugin of 11 skills for ML research work: paper reproduction, experiment design, launch checklists, run comparison at a matched epoch, debugging, and paper checking. A Stop hook in Claude Code sends each final answer to a second model for a judgment on whether the conclusion fits the artifacts.

## Worth borrowing

- **Paper-check against code, as seven named checks.** Numbers, terms, code versus paper, formulas versus code, citations, eval integrity, and reviewer checklist. Each one has a short procedure. Why it helps: our `paper_check.py` covers the LaTeX and citation mechanics, but nothing in ours compares a formula to its implementation. File: `plugin/skills/paper-check/SKILL.md`.
- **Conversion penalty test for baselines.** Pass the reference annotations through the baseline's output format and back, then score them against themselves. A score under 100 means the conversion, not the model, costs points. Why it helps: a cheap check against unfair baselines, which our `evaluation.md` states as a rule but cannot test. File: `plugin/skills/paper-check/SKILL.md`, eval integrity.
- **Counts come from a script, never typed.** Cohort and class counts are generated from source labels into the same store as the metrics. Why it helps: a concrete form of our "every number traces to a source" rule. File: `plugin/skills/paper-write/SKILL.md`, Experiments.
- **Dataset as a contribution only when its release is certain.** Claiming a dataset that might not ship by camera-ready invites a reviewer to hold the paper to it. Why it helps: no current rule in ours covers contribution claims that depend on a future event. File: `plugin/skills/paper-write/SKILL.md`, Introduction.
- **Pending facts get a placeholder of the final length.** For an ethics approval or similar, reserve the exact space with a marked macro. Why it helps: our `[MISSING: ...]` marker blocks shipping but does not protect the page budget. File: `plugin/skills/paper-write/SKILL.md`, Output Format.
- **Closed API models cited by identifier and call date from saved run records.** Why it helps: a reproducibility rule our `evaluation.md` does not state. File: `plugin/skills/paper-write/SKILL.md`, Experiments.

## Anti-slop we are missing

Nothing new. This repository has no prose-style rules and no pattern catalog. Its prose guidance is about structure and claims.

## Scripts and resources

- `plugin/skills/paper-check/references/code-release.md`: sensitive-content scan and dependency audit before publishing code. We do not ship this, and it is only partly relevant, since our repository is not a research code release.
- `plugin/skills/paper-check/SKILL.md`: the seven-check procedure, worth reading again before adding an eval-integrity check to `paper_check.py`.

## Leave behind

- The reviewer-checklist step searches both PDFs for names and handles. That is an anonymity check, and a useful one, but it depends on `pdftotext` and is not scoped to LaTeX sources. It is a gap in ours, noted as deferred in `docs/paper-research/SOURCES.md`.
- The Stop hook asks a model to second-guess every conclusion. It costs a model call per turn and can loop, which the prompt tries to guard against with a `stop_hook_active` check. Not for us without a usage budget.
- The ML-specific checks (loss curves, epoch matching, run diffing) belong to a different skill set than ours.

## Red flags

- `plugin/scripts/notify.sh` sends a message with `curl` to `ntfy.sh` under a configured topic (line 26), and a second `curl -X POST` at line 35. The README says notifications are opt-in through `/labrat:setup`. I grepped the script for network calls and did not open the rest of it.
- No injection text found in the files I read.

## Read

- `README.md`
- `plugin/skills/paper-check/SKILL.md`
- `plugin/skills/paper-check/references/code-release.md` (first 40 lines)
- `plugin/skills/paper-write/SKILL.md`
- `plugin/skills/rebuttal/SKILL.md`
- `plugin/hooks/claude-hooks.json`
- `plugin/scripts/notify.sh` (grepped for network calls only)

Not read: `reproduce/`, `experiment-design/`, `launch/`, `debug/`, `compare/`, `dataset-curation/`, `literature-research/`, `paper-write/references/`, `setup/`, and the `.github/` validators.

Verdict: medium
