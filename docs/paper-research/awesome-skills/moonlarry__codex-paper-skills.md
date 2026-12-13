# moonlarry/codex-paper-skills

URL: https://github.com/moonlarry/codex-paper-skills
Commit: f9d6274
License: none (no LICENSE file), so no text can be copied
Category: Skill Suites

## What it is

A Codex skill collection of 30 skills under `paper_skills/` for the whole paper cycle: plan, experiments, figures, LaTeX and Word drafting, polish, citation audit, rebuttal, and translation. The README and most prose are in Chinese. Each skill has a short `SKILL.md`, and some carry `references/` files and LaTeX templates for about a dozen venues.

## Worth borrowing

- Split the citation check into three layers: the paper exists, its metadata matches a canonical record, and the cited paper supports the sentence it is cited in. Source: `paper_skills/citation-audit/SKILL.md`, "Constants" and the opening list. Our `--lookup` covers the first two. The third is a reading task, and this skill names it as the dangerous one.
- Name a "wrong-context citation" as its own failure class: a real paper cited for a claim it argues against. Source: same file, "What This Skill Catches." Our `rabbit-papers` says a found record is not verification, but it does not name this failure.
- Run the per-citation context check in a fresh reviewer context, so the reviewer cannot inherit the author's reading. Source: same file, `CONTEXT_POLICY = fresh`. Our `review` mode already uses a fresh subagent for the whole manuscript. A per-citation version is the new part.
- Check self-citations for year drift, since an author's own earlier paper is the citation most likely to be wrong by a year. Source: same file, "Self-citation drift." Small, cheap, and our `--lookup` would catch it only if the year is in the entry.
- For style work, copy the target before any change and touch only the copy. Source: `paper_skills/paper-style-calibration/references/style-guardrails.md`, "Copy-Before-Modify." Our `revise` mode already keeps a copy and runs `--against`, so this is confirmation, not a gain.

## Anti-slop we are missing

- Nothing new in the English material. Its de-AI guidance is short and does not describe patterns a script could find.
- Chinese only, reported separately: a chain of sentence openers that count off their steps (the "first, second, last" pattern in Chinese) is named as a machine tell in `paper_skills/paper-refine/references/de-ai.md`. Our lexicon is English, so this does not carry over. Translation-ese is named there too, without a list.

## Scripts and resources

- `paper_skills/paper-write/templates/`: LaTeX templates for about a dozen venues, including neurips2026 and iclr2026. Venue templates go stale, so check them against the current call before use.
- No scripts of any kind (`.py`, `.sh`, `.js`, `.ts`, `.mjs`) were found in the tree. The checks are prose only.

## Leave behind

- `paper_skills/paper-refine/references/de-ai.md` tells the model to end with a fixed pass line such as "[检测通过]" (check passed) when it finds nothing to change. The model writes that line about its own output with no check behind it. This is a fake verification token. Do not copy it.
- `paper-style-calibration` learns a style from a source paper, then allows reordering its move sequence and paragraph order. That imitates another author's argument structure. We learn voice from the user's own samples only.
- The Chinese "Modification Log" and the instruction to keep a sentence when it already reads fine are in tension with each other. The second is good. The log is only as honest as the model that writes it.
- The mass of skills (30) with overlapping names (`paper-refine`, `paper-refine-special-en`, `paper-refine-special-zh`, `paper-polish-workflow`, `paper-polish-human`) is a routing problem, not a feature.
- `paper-polish-human` adds deliberate grammar errors on request. It is a hard no for a tool meant to help with submission.

## Red flags

- `paper_skills/paper-polish-human/SKILL.md` tells the agent not to wait for confirmation after a reminder and to proceed directly. This is a process rule, not an injection, but it is a reason to keep a human in the loop.
- No injection text, telemetry, or network calls seen in the files I read. The `AGENTS.md` is a generic working contract.

## Read

- `README.md` (first 300 characters, which is the Chinese intro only)
- `AGENTS.md` (first 1,200 characters)
- `paper_skills/paper-refine/references/de-ai.md` (full)
- `paper_skills/paper-polish-human/SKILL.md` (first 3,500 characters)
- `paper_skills/citation-audit/SKILL.md` (first 3,500 characters)
- `paper_skills/shared-references/citation-discipline.md` (first 3,000 characters)
- `paper_skills/paper-style-calibration/references/style-guardrails.md` (first 3,000 characters)
- `paper_skills/shared-references/writing-principles.md` (first 2,500 characters)

Verdict: low
