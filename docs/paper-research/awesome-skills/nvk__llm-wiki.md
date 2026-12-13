# nvk/llm-wiki

URL: https://github.com/nvk/llm-wiki
Commit: d60674f
License: MIT
Category: Reading, Summarization & Q&A

## What it is

An LLM-compiled knowledge base that ships as plugins for Claude Code, Codex, OpenCode, and other agents. It ingests raw sources, compiles them into linked wiki articles with frontmatter, and runs a lint pass that checks structure, provenance, freshness, and index consistency. Many of its roughly 1,000 files are test fixtures and per-runtime copies of the same skill text.

## Worth borrowing

- Keep "compiled" and "human-verified" as separate dates. Compilation, lint, and fetches update `updated`. Only a human review may set `verified`, and no tool may advance it. If our `rabbit-reads` notes lack such a field, a reader cannot tell a checked claim from a drafted one. I did not check the templates. Source: `plugins/llm-wiki/skills/wiki/references/wiki-structure.md`, "Volatility Classification", and `linting.md`, C15 auto-fix.
- Tag each note with a volatility tier (hot, warm, cold) that sets how fast its freshness score decays. A paper's benchmark numbers would be hot, and its method description cold. Source: `wiki-structure.md`, "Volatility Classification", and `librarian.md`, "Decay Curves by Volatility".
- Never auto-remove a provenance entry. When a source path is ambiguous, warn and leave it for a person. I did not find a provenance rule in our safe-fix path. Source: `linting.md`, "Auto-Fix Rules", the "Fuzzy or dangling source reference" row.
- Flag a raw source that no note cites, and a note that cites no source, as separate findings. Our `paper_check.py` reports unreferenced figures and tables. I did not confirm whether it flags uncited `.bib` entries. Source: `linting.md`, C4b and C18.
- Check Markdown footnotes both ways: a reference with no definition, and a definition with no reference. Our `paper_check.py` covers LaTeX `\cite` and `\ref`. A search of our scripts for "footnote" finds only the docx reader, so Markdown footnotes look unchecked. Source: `scripts/llm-wiki`, `check_footnotes()`.

## Anti-slop we are missing

- A `verified` stamp with no recorded check behind it. Made-up example: `verified: 2026-03-02` in frontmatter, with no reviewer, no changelog line, and no source. A script can flag the key whenever no review record sits next to it. Most of the prose side is already our item 10, "Vague third-party validation," but the metadata side is new.

## Scripts and resources

- `plugins/llm-wiki/skills/wiki/references/linting.md`: the check catalog with checkboxes and an auto-fix table. The best template if we add a lint pass to `rabbit-reads`.
- `plugins/llm-wiki/skills/wiki/references/librarian.md`: the staleness formula and the two-tier scan (cheap metadata first, deep read only for low scores).
- `claude-plugin/commands/ll.md`: a rule to replace secrets with typed placeholders such as `[REDACTED:api-key]` before anything is written. Worth borrowing for any note that quotes code or config.

## Leave behind

- The repository is mostly generated copies. The same skill text appears under `claude-plugin/`, `plugins/`, and `scripts/`, and it must be kept in sync by a sync script.
- The freshness score uses fixed half-lives (30, 90, 365 days). I found no measurement behind them.
- Its CLAUDE.md and AGENTS.md give operational detail that belongs in a changelog, such as GitHub auth steps and curl flags.
- Cryptocurrency addresses sit at the top of the README.

## Red flags

- README lines 161, 413, and 423 tell the reader to run `curl -sL` against a raw GitHub URL and redirect the output over `~/.config/opencode/AGENTS.md` or a project's `AGENTS.md`. That replaces a user's agent instruction file with remote content. We should never suggest that pattern.
- Three cryptocurrency addresses (BTC, ETH, SOL) appear in the README header. Not an injection, but a reader should know it is there.
- I did not check what the compile and query commands send to the agent model, or whether the README says anything about data handling.

## Read

- `plugins/llm-wiki/skills/wiki/references/linting.md` (outline, C4b, C15, C18, auto-fix table)
- `plugins/llm-wiki/skills/wiki/references/wiki-structure.md` (Volatility Classification, lines 515 to 526)
- `plugins/llm-wiki/skills/wiki/references/librarian.md` (lines 36 to 52, and line 86)
- `README.md` (lines 1 to 45, and the curl lines found with a search)
- `CLAUDE.md` (lines 1 to 30)
- `claude-plugin/commands/ll.md` (lines 1 to 25, and the redaction rule found with a search)
- `scripts/llm-wiki` (`check_footnotes`, lines 1560 to 1575)
- Searched the whole tree with `st` for prompt-injection phrases, secrets, and network calls. Most hits were fixture data or documentation.

Verdict: low
