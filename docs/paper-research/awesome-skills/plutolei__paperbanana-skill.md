# plutolei/paperbanana-skill

URL: https://github.com/plutolei/paperbanana-skill
Commit: 9754351
License: MIT License, Copyright (c) 2026 PlutoLei
Category: Figures & Visualization

## What it is

Skills for Codex and Claude Code that send a methods description to an image model and return a scientific figure, plus an image-slide deck and an editable PowerPoint path. A separate reviewer model (Critic) scores each output. The main skill is `plugins/paperbanana/skills/paperbanana/SKILL.md`, with a Python backend that is not in this repository.

## Worth borrowing

- A recovery table that maps each observed failure to the next action. Examples: a timeout with an uncertain result means inspect the run before a retry, so a paid call is not made twice. A failed review means the image stays unreviewed and is never read as accepted. Our `rabbit-rewrites` drives a local model and has no paid call, but the table layout is worth copying for its failure paths. Source: `plugins/paperbanana/skills/paperbanana/SKILL.md`, "Recover without changing the task".
- Three separate claims in the delivery: the call succeeded, the reviewer scored it, and the result is scientifically right. The skill says these are different claims and reports them apart. `rabbit-papers` already has this idea in its strength ladder and its checker closing note, so this is a repeat. Source: same file, "Inspect and deliver".
- A required-label list for a figure. When the prompt asks for specific labels, write them out first, then check each one in the returned image. Our `figures-tables.md` asks for consistent labels but has no checklist step. Source: same file, "Generate or revise", and `docs/evaluation.md`, "For figure review".
- A table of what each check proves and what it does not. Their table has three columns: evidence, what it supports, and what it does not establish. Our checker prints findings but no matching "does not establish" column. Source: `docs/evaluation.md`, first table.

## Anti-slop we are missing

Nothing new. The repository has no prose rules, and its own docs are plain.

## Scripts and resources

- `docs/evaluation.md`: the evidence table and the reporting rule for any quality claim (date, sample count, model versions, failed cases). Worth opening again when we write a `PROOF.md`-style claim.
- `plugins/paperbanana/skills/paperbanana/references/commands.md`: not opened. Commands depend on the backend version, which the skill says to check with `--help`.
- `scripts/validate-repository.py`: not opened.

## Leave behind

- The whole product depends on a Python backend and paid image APIs. Nothing here runs offline except the editable-PPTX example.
- The archived gallery comparisons are kept for inspection only. The skill says so, and we should treat them the same way.
- Model names in the README are dated ("Nano Banana 3, as of 2026-12-09"). They will go stale, and we should not copy them.
- The editable deck path needs Bun. We have no reason to add a second runtime.

## Red flags

None seen in the files I opened. The skill tells the agent not to scan other agents' private directories and not to read credentials into the chat, which is the right rule.

## Read

- `SKILL.md` (repository root entrypoint, whole file)
- `plugins/paperbanana/skills/paperbanana/SKILL.md` (first 110 lines, which is the whole file)
- `docs/evaluation.md` (whole file)
- `docs/prompts.md` (whole file)
- `README.md` (first 80 lines)

Not opened: the slide-deck plugin, the TypeScript build scripts, the tests, `docs/providers.md`, `docs/styles.md`, the 150-plus style reference files.

Verdict: low

Best single idea: the required-label checklist for figure review, plus the "does not establish" column for checker output.
