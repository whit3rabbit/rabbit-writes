# alessandrocaforio/academic-writing

URL: https://github.com/alessandrocaforio/academic-writing
Commit: 4de944c
License: MIT
Category: Academic Writing & Drafting

## What it is

A Claude Code setup for one author's empirical economics thesis: a long `CLAUDE.md` project memory, eight always-on rules, eleven slash-command skills, and seventeen sub-agents. It is a worked example, not a reusable plugin, and its skills hardcode one author's machine paths.

## Worth borrowing

- Every direct quote needs a page locator, and the rule is written down as a hard requirement. Our `paper_check.py` checks for undefined citations but does not check quote locators. A script could flag a quoted span that is followed by `\citep` or `\citet` with no `[p.` or `[pp.` argument. Source: `.claude/rules/literature-citations.md`.
- A "DO" and "DO NOT suggest" list inside the project memory file, with the rejected option named and the reason beside it. It stops a long project from re-proposing approaches the author already ruled out. Our `rabbit-papers` has no per-project memory of this kind. Source: `CLAUDE.md`, "Important Reminders."
- Unknown locators get a marker to verify later, not a guess. This is the same idea as our `[MISSING: ...]`, applied to page numbers. Source: `.claude/rules/literature-citations.md`, rule 4.

## Anti-slop we are missing

- First-person plural in a single-author draft. The thesis forbids "we" and asks for "I." A script can count `\bwe\b` against a per-profile person setting. Example: "We estimate the model on eighteen groups" in a thesis written by one person. Script detectable. Source: `.claude/skills/write-section/SKILL.md`, the style table. This belongs in the voice profile, not the pattern catalog.

Everything else in the repo's style rules is already in `ours.md`: hedge chains, inline enumeration versus bullets, interpretation inside results, advisory quality scores, and the "Forbidden" list of stock openers.

## Scripts and resources

None worth opening again. `.claude/skills/verify-claims/scripts/query_rag.py` is a ChromaDB bridge that needs a local 105-paper index, and I did not open it.

## Leave behind

- Hardcoded absolute paths in every skill (`/Users/alessandro/...`). Nothing here runs on another machine without edits.
- A roughly 600-line `CLAUDE.md` that carries results tables and a session log. The README says the file is "persistent memory," but numbers in it go stale as soon as a notebook reruns. Our approach of keeping results out of the instruction file is safer.
- Quality scores with a 1 to 10 scale. The repo calls them advisory, which is right, but a number invites comparison between drafts that do not share a rubric. We already omit scores.
- The "Opus escalation" idea. It is cost tuning for one author's budget, not a writing practice.
- The writing protocol asks for a five-pass process with "Pass 1: RESEARCH" and so on. It is generic and adds ceremony without a check.

## Red flags

None seen. The rules and skills contain no text addressed to an AI reader beyond their own instructions. The README names the author's university and supervisor, which we should not copy.

## Read

- README.md
- CLAUDE.md
- .claude/rules/verification-protocol.md
- .claude/rules/quality-gates.md
- .claude/rules/literature-citations.md
- .claude/skills/proofread/SKILL.md
- .claude/skills/verify-claims/SKILL.md
- .claude/skills/write-section/SKILL.md

Verdict: low
