# chicagohai/neurico

URL: https://github.com/chicagohai/neurico
Commit: 1f7a5d7
License: Apache 2.0
Category: Autonomous Research Systems

## What it is

NeuriCo is an autonomous and human-in-the-loop research framework. It takes a structured idea, finds literature and baselines, runs experiments, scores results, and can draft a LaTeX paper. The paper side lives in `templates/skills/` (paper-writer, peer-review, literature-review) and `templates/paper_writing/`.

## Worth borrowing

- Outline before prose, saved to a file for review. The paper-writer skill makes `paper/OUTLINE.md` a gate before any sentence is written. We already do this in plan mode, so this confirms it. Nothing new.
- Put a `[MISSING]`-style marker in the outline wherever a citation is needed, then insert citations while writing. We have `[MISSING: ...]`. Nothing new.
- Reproducibility checklist for empirical ML papers (`templates/skills/peer-review/references/review_checklist.md`): "hyperparameter selection method described" and "baselines use same evaluation protocol" as separate items. Our cs-ml pack covers both in substance. Nothing new.
- A red-flag list for reviewers that includes "results seem too good." Our review.md has no line for implausibly large effects. This is a small add: one check that asks whether the effect size is larger than the baseline class could plausibly reach, and whether the authors report anything that would explain it.

## Anti-slop we are missing

- A quantity hedge: "a number of" where the count is known or can be stated. The lab's own style guide (`templates/paper_writing/lab_style_guide.md`, section on common fixes) calls it weak. Made-up example: "A number of runs failed." Scriptable: yes, a regex on the phrase. Source: `lab_style_guide.md`. Candidate for `clarity_phrases`.
- "It can be seen that" as filler before a claim. Same source, same table. Made-up example: "It can be seen that the loss plateaus." Scriptable: yes. Candidate for `clarity_phrases`.
- "Methodology" used where "method" is meant. Same source. This is a word swap, and our catalog would flag it only as a register choice. Scriptable: yes, but it is a P2 advisory at most, since "methodology" is correct in some fields.

## Scripts and resources

- `templates/skills/paper-writer/references/writing_guidelines.md`: section-by-section checklists, a verb-tense table by section, and a weak-to-strong fix table. The tense table is the one thing here we do not have. Worth reading again only for the tense table.
- `templates/skills/peer-review/references/review_checklist.md`: per-paper-type checklists. Useful as a list of questions, not as a scoring system.

## Leave behind

- The 1 to 4 scoring rubrics for soundness, significance, novelty, and presentation. We chose no score on purpose.
- A fixed significance sentence required at the end of the abstract. That slot invites the inflation patterns we already catch (items 11 and 28).
- Fill-in templates such as "[Topic] is important because [reason]. However, existing approaches [limitation]." They produce the formula openers our catalog flags.
- The lab's own quantitative example ("8.97% over baselines") as a style target. It is a sample of one lab's prose, and it encourages precision without a source.
- Bold-question organizers (`{\bf what is ...?}`) as a required style. That is one lab's habit.
- A LaTeX skeleton that hardcodes a conference style package. Venue rules should win, and this skeleton has no venue check.
- Tooling depends on a full autonomous run. We do not want a paper generator, only a checker.

## Red flags

- The README suggests `curl -fsSL` piped into `bash` from a raw GitHub URL for installation. I did not open `install.sh`, and I did not run it.
- GitHub publishing asks for a classic token with `repo` scope. Optional, and the README says to skip it for local work.
- No injection text seen in the files I read.

## Read

- `README.md` (first 90 lines)
- `templates/skills/paper-writer/SKILL.md`
- `templates/skills/paper-writer/references/writing_guidelines.md`
- `templates/skills/peer-review/references/review_checklist.md`
- `templates/paper_writing/lab_style_guide.md` (first 150 lines)

Verdict: low
