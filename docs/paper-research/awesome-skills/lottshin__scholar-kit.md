# lottshin/scholar-kit

URL: https://github.com/lottshin/scholar-kit
Commit: 07fa6ce
License: MIT (Copyright 2026 Scholar Kit Contributors)
Category: Literature Search & Discovery

## What it is

A large academic toolkit (version 1.26.0) for Claude, Codex, Cursor, and similar agents. Python scripts do search across CNKI, OpenAlex, PubMed, arXiv, and others, screen venues against journal rankings, slice theses, build summary and regression tables, format citations, and patch Word files. The agent does the reading and writing. Its main language is Chinese, and most of the writing rules target Chinese academic prose.

## Worth borrowing

- Keep hedges that match the evidence. `references/style-audit.md`, section 3, forbids the rewrite that turns "提示" (suggests) into "证明" (proves) and calls that over-assertion. Our anti-slop catalog flags hedge stacks (pattern 41), and a revise pass could strip a hedge the data earned. The idea for `rabbit-papers`: `revise` names the hedges it must not touch when the cited evidence supports them, and an edit that raises a verb's strength counts as a guardrail-2 question. Example I made up: "The data suggest a small effect" becoming "The data prove a large effect" is the bad edit to catch.
- Report what the guard kept, not only what it lost. Section 7 ends each edit with a count of untouched numbers, citations, and formulas. Our `paper_check.py --against` reports losses (P0) and new items (P1). A kept-count line would show the author the guard ran over the whole file. Small, but cheap to add.
- Promise-to-support check for proposals. Section 5 says each commitment in a grant proposal needs prior work, a plan, or team capacity behind it, and missing support is flagged for the author rather than filled in. We have no grant or proposal form. If we add one, this is the check to copy. Source: `references/style-audit.md`, section 5, the grant-proposal bullet.

## Anti-slop we are missing

- Scare quotes on ordinary words. Section 2.8 flags quotation marks used to signal a special meaning for a common word. English example I made up: `The "ecosystem" is in trouble.` Our catalog covers curly quotes (pattern 58) but not scare quotes. A script can list quoted single common words as P2 questions, but whether the quote marks a defined term needs a model or the author. Source: `references/style-audit.md`, 2.8.
- Nominalization chains. Section 2.6 flags stacked "-性" and "-化" nouns. The English form is a run of "-ization", "-ability", and "-ment" nouns in one clause, such as "the standardization of reporting consistency." A script can count nominal suffixes per sentence as a density signal. The judgment about whether a verb would work is a model reading. Source: `references/style-audit.md`, 2.6.
- Stacked premodifiers. Section 2.7 flags long attributive chains. English example I made up: "cross-departmental collaboration coordination mechanism." Our pattern 54 covers bullet lists of bare noun phrases, not the same stack inside prose. Only a model reading catches this well. Source: `references/style-audit.md`, 2.7.

## Scripts and resources

- `references/style-audit.md`: worth reopening for the hedge rule (section 3), the evidence repair table (section 4), and the change-log template (section 7).
- `references/workflows.md`: the review and thesis workflows. I read only the search section.
- `scripts/literature.py`: the CLI entry point. I did not open it.

## Leave behind

- The audit method is credited to two MIT projects (`academic-humanizer` and `blader/humanizer`) and says so. Much of its pattern list overlaps ours, so it adds little beyond the Chinese-specific rules.
- Chinese-only rules (for example the 60-character sentence check, the 的 counting, and the 第一人称 notes) do not carry over to English.
- The surface is very large: 17 tests, about 30 Python files, many venue lists. Most of it has nothing to do with prose.

## Red flags

- The skill tells the agent to rerun commands with "escalation" when a sandbox blocks network or browser access (`SKILL.md`, the sandbox and fallback bullet). It says to use the host's standard authorization and not to skip it. Still, a writing plugin should not adopt instructions that widen its own permissions.
- Stores CNKI login state in `~/.scholar-kit/` (`cookies.json` and a browser profile), shared across projects (`SKILL.md`, state directory table). I did not check the file format or permissions.
- No injection text, and the skill tells the agent not to bypass CAPTCHAs. It also forbids inventing references, which is the right rule.

## Read

- `SKILL.md` (first 200 lines, full frontmatter and body)
- `references/style-audit.md` (full)
- `references/workflows.md` (first 120 lines)
- `README_EN.md` (first 100 lines)

Not read: `setup.md`, the other references, all `scripts/`, all `tests/`.

Verdict: low
