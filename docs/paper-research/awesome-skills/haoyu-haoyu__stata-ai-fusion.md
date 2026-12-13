# haoyu-haoyu/stata-ai-fusion

URL: https://github.com/haoyu-haoyu/stata-ai-fusion
Commit: aca70ed
License: MIT
Category: Data Analysis & Statistics

## What it is

An MCP server (Python) that lets an agent run Stata, read logs, inspect data, and export graphs, plus a Stata skill with coding rules and per-topic reference files. The SKILL.md tells the agent to read only one to three reference files per task. The skill description is in Chinese and the body is in English.

## Worth borrowing

Nothing new for `rabbit-papers`. The one pattern that carries over is the routing rule: load one to three reference files per task and not the whole set. We already use that shape in `rabbit-papers` (read `argument.md` always, then one section file). Source: `skill/SKILL.md`, top section.

## Anti-slop we are missing

Nothing new. The repository is code generation for a statistics language, and its rules are syntax rules (missing values sort high, `=` versus `==`, local macro quoting). Those are correctness rules, not prose patterns.

## Scripts and resources

None worth opening again for our purposes. The `tests/` directory shows a defensive style (security tests on result extraction) but it is a Stata-specific MCP server and out of scope for us.

## Leave behind

- Everything about Stata execution. We have no Stata workflow and no plan for one.
- The coding-rule list is a long set of "WRONG" and "RIGHT" pairs. Fine for a reference file, not something to copy into a writing skill.

## Red flags

None seen in the Markdown and Python files I scanned for network calls and injection-like text. The repository root also ships a prebuilt `stata-ai-fusion-skill.zip`. I did not open or extract it, because archives are untrusted and nothing in this review needs it.

## Read

- `skill/SKILL.md` (first 3,500 characters)
- `skill/references/defensive-coding.md` (first 3,000 characters)
- `skill/references/error-codes.md` (first 1,200 characters)

Not opened: the MCP server source under `src/`, the other reference files, `tests/`, `vscode-extension/`, `README.md`.

Verdict: none
