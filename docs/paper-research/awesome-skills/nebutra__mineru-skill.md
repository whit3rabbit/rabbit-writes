# nebutra/mineru-skill

URL: https://github.com/nebutra/mineru-skill
Commit: 02433d8
License: MIT (LICENSE file, Copyright 2026 Nebutra)
Category: PDF / OCR / Document Parsing

## What it is

A Claude skill that wraps the hosted MinerU API to turn PDF, Office, and image files into Markdown. It has a token-free Agent API path, a paid Standard API path, and about 17 delivery sinks for note and wiki tools. Nothing here touches writing or review.

## Worth borrowing

- A "do not claim" list next to each comparison. `references/comparison.md` ends most entries with a line such as "Do not frame X as a general win" or "Keep this benchmark visible." This is the same job as our guardrail 2 in `rabbit-papers`, applied to product claims. It would fit a novelty or comparison section in a paper: state the one claim the evidence cannot carry. Source: `references/comparison.md`, the "Verdict" and "Caveat" lines under each tool.
- Keep the cited number and the source beside each competitor claim, and label point-in-time figures as point-in-time. The file says star counts and versions "are point-in-time and not independently re-verified." Our `rabbit-papers` checker already traces numbers, so this is a weak echo, not a gap.

## Anti-slop we are missing

Nothing new. The file is a sourced comparison, and its hedges are specific, not filler.

## Scripts and resources

- `references/comparison.md`: the "do not claim" pattern above. Worth reopening only for that pattern.

## Leave behind

- Benchmark figures (OmniDocBench 90.67 and 95.69, olmOCR-Bench 82.4) are copied from other vendors' papers and dated 2026-05-31. Do not treat them as checked here.
- The file is marketing-adjacent. Its own "we beat it" lines are self-scoring.
- Parsing and PDF tooling is outside what `rabbit-writes` does.

## Red flags

None seen. The SKILL.md and comparison file make no instructions aimed at an AI reader. The free path sends files to a hosted service, which the skill states openly.

## Read

- `skills/mineru/SKILL.md` (full)
- `references/comparison.md` (first 120 lines, the rest is the same per-tool shape)

Not read: `README.md`, `README_CN.md`, `references/api_reference.md`, `references/integrations.md`, any `scripts/` file, any `tests/` file. Repository has 10 markdown files and about 40 Python files.

Verdict: low
