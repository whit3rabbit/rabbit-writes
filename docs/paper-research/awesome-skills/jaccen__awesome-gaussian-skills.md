# jaccen/awesome-gaussian-skills

URL: https://github.com/jaccen/awesome-gaussian-skills
Commit: 478cff4
License: Apache-2.0 (LICENSE)
Category: Discipline-Specific Packs

## What it is
A 3D Gaussian Splatting toolbox with 18 skills, a method catalog, and a bug-pattern list. The writing piece is `skills/cg-paper-writing`, a router over about 45 reference fragments for CG and 3D vision papers. Most of the repo and the references are in Chinese. I read the writing and checking fragments.

## Worth borrowing
- Split citation checks into three scopes: identity (does the ID resolve to this title and these authors), claim support (does the cited passage say this), and publication status (is it accepted, retracted, or still a preprint). Our `paper_check --lookup` answers only the first, loosely. Source: `skills/cg-paper-writing/references/3dgs-citation-audit.md`, sections 1 and 2, and `review-integrity.md`, "Citation verification has separate scopes".
- Acronym collisions. Two papers can share an abbreviation, and the fix is the full title, not an invented suffix. A three-letter prefix or a loose token overlap must not pass as identity. Source: `3dgs-citation-audit.md`, section 1.
- Comparison caliber rule. A table may not mix numbers from different datasets, resolutions, splits, or protocols. When the caliber cannot be confirmed, rerun under one setting. Paper-reported and rerun values get separate labels. Our `evaluation.md` says to state the setup once but does not forbid mixing. Source: `SKILL.md` Rules 11 and Red Lines, and `review-integrity.md`, "Claim-evidence and numerical checks".
- Bib key versus entry check. A key such as `kim2023scenegraphs` on a 2020 first-author-Rosinol paper renders fine but misleads later maintenance. A script can compare the key's surname and year with the entry. Source: `references/latex-source-hygiene.md`, checklist item 4.
- Structural LaTeX checks. Three or more consecutive blank lines, and `\end{table*}\section{...}` on one line. Both are mechanical and cheap. Source: `latex-source-hygiene.md`, checklist items 1 and 2.
- Supplement reference check. A main-text reference such as "Supplementary Table S4" must fall inside the supplement's numbered range, and the supplement must declare its `S` prefix. Source: `latex-source-hygiene.md`, item 5.
- Repeat-run discipline in claim strength. Single-seed, single-scene results get "preliminary" wording. Significance wording requires multiple seeds and a stated test, and a p-value must come from the run, never from a template. Source: `polishing-protocol.md`, "claim 强度校准" table.

Chinese-only, does not carry over: the per-journal format specs for 17 Chinese core journals, the Chinese-language sentence rules (for example, "本文" and "由此" conventions), and the Extension Protocol that adds a new journal by fetching its Word template.

## Anti-slop we are missing
- Word list for AI traces. The repo's list ("Furthermore," "Moreover," "leverage," "seamless," "cutting-edge") overlaps our lexicon almost completely. Nothing new.
- A numbered-citation order check. The `markdown-draft-format-audit.md` file checks first-appearance order of citations in a numbered style, and it flags orphan figures. I read only the index entry for it, so I cannot confirm more. Our paper check may not cover citation order.

## Scripts and resources
- `skills/cg-paper-writing/references/latex-source-hygiene.md`: lists the consistency checks and their severity levels. Worth reading again for the checklist, not for the script, which is not in the distribution.
- `skills/cg-paper-writing/references/3dgs-citation-audit.md`: the three-layer protocol, with exit codes (0 metadata found, 1 invalid input, 2 unresolved). Worth reading again for the wording of its limits.

## Leave behind
- Claims in the repo that a rule is "non-skippable" or that a stage gate exists are only as good as the code behind them. I did not check any gate in code.
- The Chinese journal format files (17 venues) carry format rules that only apply to Chinese core journals. They do not carry over to our English-language plugin, and their exact rules change yearly.
- The AI-trace table in `polishing-protocol.md` is generic next to our catalog. Its one useful line says to keep the author's words when a term is uncertain, which our safe-fix mode already does.
- A large generated methods file (`3dgs-methods-overview.md`, about 250 KB) and a daily-scan changelog. Heavy context, no use for us.

## Red flags
- Injection text: none seen. `CLAUDE.md` addresses the AI reader, but its directives are repo conventions (search the references first, cite arXiv IDs in one format), not instructions to act outside the task.
- Network calls: the citation auditor and freshness checker query arXiv and use cached records. The writing skill tells the agent to fetch journal templates from the web. I did not open either script, so I cannot tell what is sent.
- Fabricated claims: none found, but the repo claims 1,164 methods and 104 bug patterns, which I could not verify.

## Read
- `skills/cg-paper-writing/SKILL.md` (lines 1 to 260, the rest not read)
- `skills/cg-paper-writing/references/polishing-protocol.md` (full)
- `skills/cg-paper-writing/references/3dgs-citation-audit.md` (full)
- `skills/cg-paper-writing/references/latex-source-hygiene.md` (full)
- `skills/cg-paper-writing/references/review-integrity.md` (full)
- `CLAUDE.md` (first 90 lines)
- Index entries only: `markdown-draft-format-audit.md`, `experiment-claim-verification.md`, `reviewer-perspective.md`
- Not read: the other 14 skill folders, `3dgs-paper-reader`, all scripts, `data/`, and the 250 KB methods overview.

Verdict: medium
