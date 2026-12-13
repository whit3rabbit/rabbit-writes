# alphalab-ustc/researchclaw

URL: https://github.com/alphalab-ustc/researchclaw
Commit: 9d64c4b
License: MIT (2026, Yaorui Shi)
Category: Skill Suites

Mixed Chinese and English. The rules below are written in English and carry over. The triggers and the README are Chinese-first and do not carry over as written.

## What it is

A suite of six skills for an OpenClaw agent: a daily arXiv scout that ranks papers against a research profile, a deep reader that writes a markdown note on a seven-part template, a reading list with an HTML dashboard, a research-profile builder, an idea generator from several read papers, and a paper writer with four modes (outline, section draft, auto-review, rebuttal). Most of the value is in the paper-writer and paper-reader prompts.

## Worth borrowing

- Rebuttal triage. Sort each reviewer point as major (attacks a core claim), moderate (asks for an experiment or a clarification), or minor (a typo or a wording point), and quote the reviewer's point before answering it. Source: `skills/paper-writer/SKILL.md`, Sub-mode D, steps 1 and 2. Our `rabbit-papers` says rebuttal letters are not covered. If we add the mode, this triage plus the next item is the concrete part to take.
- Commit-or-not wording. Each response must say "we will add X in revision" or "this is already addressed in Section Y", and never leave the two unclear. Source: `skills/paper-writer/SKILL.md`, Sub-mode D, "Distinguish". This is a checkable split, and it stops a rebuttal from promising experiments with no owner.
- Reading-note skeleton for `rabbit-reads`. Source: `skills/paper-reader/SKILL.md`, Step 3 table. The Context, Related work, Gap, Proposal (CRGP) block for the introduction, and a one-sentence "why read" line that names the key claim and one observation, are a compact note shape. It fits a per-paper note, but `rabbit-reads` builds concept cards from books, so it needs adapting. Not a gap in the engine.

## Anti-slop we are missing

Nothing new. The repository has no prose rules. A grep for banned-phrase, avoid, and humanize language across the skill files found no writing rules.

## Scripts and resources

- `skills/paper-reader/SKILL.md`, Step 3 table: the seven-section reading note. Worth reopening as a template for the paper-reading path in `rabbit-reads`.
- `skills/paper-writer/SKILL.md`, Sub-mode B: a per-section list of what each section must do (introduction, related work, method, experiments, conclusion). Duplicates `rabbit-papers` references, so only as a cross-check.
- `templates/paper-note.html`: an HTML note template. Not needed.

## Leave behind

- The auto-review returns an overall 1 to 10 score and five 1 to 5 dimension scores. Our `rabbit-papers` audit gives no score on purpose, and that choice should stay.
- The placeholder rule says to fill any missing value with a default: URLs become `#`, text becomes `N/A`, counts become `0`. That is the opposite of our guardrail 1 and our `[MISSING: ...]` marker. A reader would see a zero or an N/A and take it as a measured value.
- The reading-note score is a base plus two bonuses, capped at 5. The bonuses reward "paradigm-shifting" insight without a test for it.
- Stock polite phrases in the rebuttal template ("We thank all reviewers for their careful reading", "We appreciate the reviewer's concern"). These are the boilerplate our catalog already flags in other contexts.
- `SKILL.md.bak` at the repository root is a 32 KB stale copy of an older skill named `research-claw`. It is committed, and it can be mistaken for the live file.
- The arXiv scout and the idea generator depend on a remote web fetch of arXiv pages. The repository has no test files at all, so the failure handling in the error tables is untested.

## Red flags

None seen in the parts read. The install section tells the user to hand a raw GitHub URL to an agent. The URL points at a different owner (`syr-cn`) than the repository's own path (`AlphaLab-USTC`). The user should check that before running the install line. The reader and writer use web fetches only for arXiv, ar5iv, and the same paper's HTML version.

## Read

- README.md (first 2,500 characters)
- skills/paper-writer/SKILL.md (all of it, in two reads of the top and tail, plus the middle span)
- skills/paper-reader/SKILL.md (first 3,000 characters)
- SKILL.md.bak (first 300 characters, size only)
- grep of all skill files and docs for writing-rule terms

Not opened: the paper-scout, reading-list, research-profile, and idea-generator skills in full, the templates, the HTML showcase pages, and the tools directory.

Verdict: low
