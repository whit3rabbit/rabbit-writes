# claude-world/notebooklm-skill

URL: https://github.com/claude-world/notebooklm-skill
Commit: e609435
License: MIT (LICENSE, Claude World, 2026)
Category: Reading, Summarization & Q&A

## What it is

A Python CLI, pipeline runner, and 13-tool MCP server that drives Google NotebookLM through the unofficial `notebooklm-py` web API. It creates notebooks from URLs, files, and text, asks cited questions, runs web research, and generates or downloads NotebookLM artifacts (audio, slides, reports, quizzes, and so on).

## Worth borrowing

- Partial is not success. Its automation rules say to treat `partial` as review-required, and its pipelines roll per-item results up to `ok`, `partial`, or `failed` (scripts/pipeline.py, status logic around lines 311 to 322). Our `rabbit-papers` findings already carry a status each, but a batch roll-up that never reports clean while one item failed is a small, checkable habit. Source: references/pipeline_recipes.md, "Automation rules".
- Evidence questions before drafting. The article pipeline asks a fixed set of research questions against the sources, then drafts only from those answers, with the instruction to preserve citations and acknowledge uncertainty (scripts/pipeline.py, around lines 147 to 161). For a paper, the equivalent is a claim-by-claim evidence pass before any prose. We already have this in `references/argument.md`, so this is a confirmation, not a gap.
- Stop on nonzero exits and parse JSON, never scrape stderr. Source: SKILL.md, "Core CLI" and "Exit codes". Relevant only if we add a machine-readable mode to `paper_check.py`, which `--json` already covers.

## Anti-slop we are missing

Nothing new. This repository is a NotebookLM wrapper and has no writing-quality rules. Its README and SKILL.md contain no de-AI guidance.

## Scripts and resources

- `references/pipeline_recipes.md`: recipes that show the `partial` handling and the bounded-concurrency rule. Short, worth one reread if we build a batch mode for `rabbit-reads`.
- `SECURITY.md`: a clear threat model for a tool that holds a logged-in session. Useful wording for any future `SECURITY` text in our own packaging, though `SECURITY_CLAWHUB.md` already covers the scanner-facing side.

## Leave behind

- It depends on an unofficial web API that the vendor can change without notice. The repository says so, but it means any workflow built on it is fragile. We should not depend on a scraped session for a plugin.
- It stores Google session cookies on disk and documents that they must not leave the machine. That is the right warning, and also a reason we should not copy its auth model.
- Its research-to-article and research-to-social pipelines generate prose through a remote notebook. None of that prose passes our engine, so it bypasses every check this plugin makes.

## Red flags

None seen in the files read. Its docs say pipelines "do not publish" and it refuses HTTP mode on non-loopback hosts. Its MCP delete tool requires `confirm=true`.

## Read

- SKILL.md (full)
- SECURITY.md (full)
- references/pipeline_recipes.md (first 118 lines, which is the whole file)
- README.md (first 80 of 221 lines)
- scripts/pipeline.py, grep hits only (status logic and question prompts), not opened in full

Verdict: low
