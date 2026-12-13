# Shiba-hua/create-research-experiment-repo

URL: https://github.com/Shiba-hua/create-research-experiment-repo
Commit: c739e75
License: MIT (LICENSE, Copyright 2026 create-research-experiment-repo)
Category: Autonomous Research Systems

## What it is

A skill for a principal investigator who hands experiments to a human, agent, or instrument team. It fixes the report, figure, directory, and approval duties in a signed-off document before a Git repository is created. The skill's prose is in Chinese. The `example/` folder reruns two GSM8K experiments with their data and an export manifest.

## Worth borrowing

- **Minimum evidence chain, written out.** A report conclusion must trace to analysis data and figure data, then to raw observations, then to the protocol, config, input, code version, environment, and operator. Why it helps: our `paper_check.py` checks that a number matches its source file, but nothing requires the chain to reach a run ID. File: `SKILL.md`, section 3.
- **Retries get a new run ID and never overwrite a failure.** Why it helps: a rule our `results` handling does not state, and it is the thing reviewers ask for when a table has silently dropped runs. File: `SKILL.md`, section 3.
- **Three separate verification tiers.** Material check, re-computation on old data, and a fresh rerun are reported apart. A script exiting cleanly is not a scientific pass. Why it helps: our `evaluation.md` asks for uncertainty but does not split "the files check out" from "the result reproduces." File: `SKILL.md` (section 4) and `VALIDATION.md`.
- **A rebuilt artifact does not inherit the original's identity.** A redacted export keeps its own hash and must not claim byte identity with the original. A new commit SHA cannot stand in for a historical one. Why it helps: a rule for supplementary data and code releases. File: `example/PROVENANCE.md`.
- **Count the cost of failed retries when comparing models.** Cost per useful result includes retries and rework, not only the per-token price. Why it helps: a fair-comparison point for the cost axis in `evaluation.md`. File: `SKILL.md`, section 1 (cost routing).
- **Each key figure gets a spec before it is drawn.** Compared quantities, axes and units, denominators, error bar meaning, and how missing or failed runs appear. Why it helps: partly in our `figures-tables.md`, which covers captions and plots but not the spec step. File: `SKILL.md`, section 1.

## Anti-slop we are missing

Nothing new. The skill has no prose-style checks and no pattern catalog.

## Scripts and resources

- `scripts/check_package.py`: the export check named in `example/PROVENANCE.md` and `VALIDATION.md` (hashes, local Markdown links, secret patterns, scope). I did not open it.
- `template/readme2machine/git-workflow.md`: a merge-with-no-fast-forward flow with frozen SHAs. Not for us, since it is a lab process.

## Leave behind

- Most of the skill is about who approves what, polling intervals, and multi-agent roles. None of that fits a paper-writing plugin.
- The GSM8K example's reported results are self-reported in `validation-runs/`. I did not check them, and the README admits one reproduction threshold was missed.
- The README pushes a GitHub star. That is marketing and carries no weight here.
- The install instruction runs `npx skills@1.7.0 add` against a third-party package. Not for us to run.

## Red flags

- None seen in the files I read. The install line in `README.md` runs a pinned third-party `npx` package, which is a supply-chain step for the user to decide on, not an injection.
- The `unattended-experiment-orchestrator` skill is a second bundled skill with its own install line. I did not open it.

## Read

- `SKILL.md` (Chinese, read in full)
- `README.md`
- `example/PROVENANCE.md`
- `VALIDATION.md`

Not read: `template/` (only the path list), `references/remote-access.md`, `skills/unattended-experiment-orchestrator/SKILL.md`, `scripts/check_package.py`, `validation-runs/`, `example/` beyond PROVENANCE.

Chinese-only parts: none of the borrowable ideas depend on the Chinese wording. All six carry over to English.

Verdict: low
