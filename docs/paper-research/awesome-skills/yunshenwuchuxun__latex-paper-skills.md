# yunshenwuchuxun/latex-paper-skills

URL: https://github.com/yunshenwuchuxun/latex-paper-skills
Commit: 7965fbc
License: MIT (per the batch list, and a THIRD_PARTY_NOTICES file is also present)
Category: Academic Writing & Drafting

## What it is

A Codex and Claude Code skill bundle for writing ML and AI papers in LaTeX, from topic to compiled PDF. It has an empirical-paper writer, a results back-fill skill, a literature-review writer, a rhythm refiner, and two skills that call other model CLIs as co-pilots. Work is gated by `plan/` and `issues/*.csv` files. Two showcase papers are included.

## Worth borrowing

- A gated hypothesis marker. `empirical-paper-writer/SKILL.md`, Phase 2.5, lets a pre-result draft say "(hypothesis)" and clears that tag only when every experiment row behind the claim is verified in the matrix. A partly verified claim keeps the tag on the open part. Our `[MISSING: ...]` marker blocks shipping, but it cannot say which evidence is still open or clear itself. A checker that matches a claim tag to the experiment matrix would close the gap between a plan and a finished draft.
- Numbers only from result files. `results-backfill/SKILL.md`, rule 1 and rule 3, says every factual claim needs a number from a result file, and the file must be on disk. Our `argument.md` says never fill an evidence cell from memory, which is the same rule in prose. A check that every number in a claim traces to a file under `results/` would make it mechanical.
- Candidates are not citations. `.codex/skills/_shared/collaboration-base.md` says output from a second model is an unverified candidate until it passes a registry check before it enters `ref.bib`. Our "never invent a citation" rule covers the principle. This file states the workflow for a co-pilot model.

## Anti-slop we are missing

- Wordiness entries missing from our lexicon. The rhythm refiner lists "for the purpose of," "a large number of," "in spite of the fact that," "at the present time," "in this regard," and "it should be noted that." I checked `lexicon.json` and `patterns.md`, and none of these is there. Our `clarity_phrases` has "in order to" and "due to the fact that," so these fit there with substitutions such as "to," "many," and "although."
- Filler substitutions as a rewrite table. Each entry maps a phrase to a plainer one. Our rules say what to remove, but not what to put in its place. A small table in the lexicon would let the fixer offer the replacement.

## Scripts and resources

- `.codex/skills/latex-rhythm-refiner/SKILL.md`: the filler and transition list. Worth reopening for the list only.
- `.codex/skills/results-backfill/SKILL.md`: the non-negotiable rules for results. Worth reading.
- `.codex/skills/empirical-paper-writer/SKILL.md`: Phase 2.5 (claim upgrade) and Phase 3 (QA gate). Worth reading for the gate order.
- `.codex/skills/results-backfill/scripts/discover_results.py`: matches result files to matrix rows. Not opened.

## Leave behind

- The rhythm refiner prescribes sentence lengths in three bands (5 to 12, 13 to 22, 23 to 35 words) and "stochastic" variation. That is manufactured rhythm, the failure our academic register exists to avoid. Papers have even sentence lengths on purpose.
- The same skill asks for paragraph lengths in set ranges (2 to 3, 4 to 5, 6 to 8 sentences). Same problem.
- A full LaTeX compile with zero overfull-box warnings is a layout gate. It is a reasonable check, but it is outside our plugin, which does not compile.
- The showcase papers were written with a model the authors name, and the README says the work has "undiscovered bugs." We should not treat the showcase output as evidence the workflow works.

## Red flags

- Two skills, `collaborating-with-claude` and `collaborating-with-gemini`, call other model CLIs through bridge scripts with a 10-minute timeout. I did not open them, so I cannot say what they send or where. Check before installing.
- No injected instructions, telemetry, or network calls seen in the files I read. `ARCHITECTURE.md` is a design note, not an instruction to the reader.

## Read

- README.md (first 25 lines)
- ARCHITECTURE.md (first 40 lines)
- .codex/skills/latex-rhythm-refiner/SKILL.md
- .codex/skills/results-backfill/SKILL.md (first 60 lines)
- .codex/skills/empirical-paper-writer/SKILL.md (headings, Phase 2.5 step 1, Phase 3)
- .codex/skills/_shared/collaboration-base.md (first 30 lines)
- File list of the bundle only

Not read: the arXiv writer, the paper-from-zero router, the collaborator skills, the Python scripts, and the Chinese README.

Verdict: medium
