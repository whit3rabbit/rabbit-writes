# lambenthan/paper-discipline-skills

URL: https://github.com/lambenthan/paper-discipline-skills
Commit: 53d4382
License: MIT (the skills). The README says the companion book is closed.
Category: Academic Writing & Drafting

## What it is

Twelve Chinese-language Claude Code skills for thesis and paper work. Each is a checkpoint the agent runs before an action: protect terms, back up a `.docx` before editing, pilot a batch, check before handoff. Each carries a "Rationalization Table" that answers the excuse for skipping it. The skills are markdown only and tied to one book's case studies.

## Worth borrowing

- A claim-propagation check after a core claim changes. When the research question, the main conclusion, or the causal wording changes, the agent scans the whole paper for the same anchor phrases and lists every hit for the author to keep or change. The agent lists the hits and does not decide them. Our `paper_check.py --against` reports lost citations, labels, equations, and numbers, but not a changed claim that survives in the abstract while the conclusion still states the old version. This is the best idea in the repo and it fits our `revise` mode. Source: `paper-logical-consistency/SKILL.md`, the anchor table and the "Red Flags" list.
- A protected-term list for cross-file edits. Before the edit, the agent lists the terms it must not touch, the author confirms, and afterward the agent checks that the count of protected terms did not change. Our fixer masks quoted, URL, and path spans (`rwlib/fixes.py`), but no user-declared term is protected, and `verify.py` checks facts, numbers, and links only. A per-project term list with a before-and-after count would fit `verify.py`. Source: `paper-protect-terminology/SKILL.md`.
- A pilot on three or five chosen samples, one common, one edge, and one that must not change, before a batch of 30 or more. We already have dry runs (`--apply-safe` without `--write`, and the dry run in `rabbit-rewrites/SKILL.md`), which show every edit. What we lack is the human review of chosen samples before the full run. This is a process rule, so it is low value for a tool. Source: `paper-pilot-before-batch/SKILL.md`.

## Anti-slop we are missing

Nothing new. The English-applicable ideas in this repo (absolute claims, explicit connectives, agentless passives) already appear in `ours.md` as patterns 27 (confidence calibration), 55 (agentless passives), and 56 (transition phrases).

Chinese-only, reported separately as the brief asks. The four-character set phrases and the weighted AIGC score belong to a `chinese-de-aigc` tool that this repo calls but does not ship. Neither carries over to English.

## Scripts and resources

None shipped. The skills call `markitdown` and the external `chinese-de-aigc` skill, neither of which is in the repo.

## Leave behind

- The 42-point pass mark in the handoff checklist has no source in the repo. Do not adopt a threshold without one.
- The "Rationalization Table" format is a useful device for a skill, but its entries are slogans, not evidence of a failure. Keep such a table only where a real failure is on file.
- The ten-item handoff checklist ties several items to the AIGC tool. Some items can only be checked by hand, so the checklist is hard to run as written.
- The parallel-audit skill shows a shard-and-resume pattern with a 156-item example and a rate-limit story. The pattern is generic, and it is not something our skills need documented again.
- The "backup before Word" rule does not apply to our engine, which edits markdown and LaTeX. `scan.py --write` makes no backup copy (no backup logic in `scan.py` or `rwlib`), so the one relevant point is a gap in our write path, not a copied idea.

## Red flags

None seen. The skills ask the agent to use `Edit`, `Write`, `Bash` (for `cp`), and sub-agents, and the README says so. None contains text addressed to an AI reader beyond its own workflow instructions.

## Read

- README.md (full)
- paper-writing-discipline/SKILL.md (full)
- paper-verify-before-handoff/SKILL.md (full)
- paper-logical-consistency/SKILL.md (full)
- paper-protect-terminology/SKILL.md (full)
- paper-backup-before-word/SKILL.md (full)
- paper-parallel-audit/SKILL.md (full)
- paper-pilot-before-batch/SKILL.md (full)

Verdict: low
