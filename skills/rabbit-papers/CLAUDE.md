# rabbit-papers

Skill for planning, drafting, auditing, revising, and reviewing research papers in LaTeX or Markdown.

## Commands

```bash
# Check a paper (main file, includes are followed)
python3 skills/rabbit-papers/scripts/paper_check.py main.tex

# Guard a revision against the version before it
python3 skills/rabbit-papers/scripts/paper_check.py main.tex --against old/main.tex

# Run the skill test suite
python3 skills/rabbit-papers/tests/run.py
```

## Structure

- `SKILL.md`: five modes (`plan`, `draft`, `audit`, `revise`, `review`), guardrails, and the checker.
- `scripts/paper_check.py`: the `paper-*` findings plus the engine at register `academic`, one suppression pass per file.
- `scripts/bib.py`: BibTeX parsing and entry defects.
- `scripts/lookup.py`: the only network code in this skill, reached through `--lookup`.
- `scripts/_bootstrap.py`: engine lookup, copied from `rabbit-agents-md`.
- `references/`: `argument.md`, one file per section, `figures-tables.md`, `review.md` (handed to a fresh subagent), and `packs/` for field conventions.

## One home per fact

- What slots a paper, abstract, review, or thesis chapter has: `rabbit-writes/references/forms/`. Section files here say how to fill them and never restate the list.
- Citation formats: `rabbit-writes/references/citations/`.
- Reading LaTeX, including what counts as concealed text: `rwlib/latex_text.py` in the engine, so `scan.py` and this checker cannot disagree.

## Gotchas

- **Calibration, on the 19-paper academic corpus** (`docs/academic-corpus/`, no methods sections and no tables): `paper-abstract-number` 18 hits in 7 papers, `paper-claim-significant` 9 in 5, `paper-claim-novelty` 2 in 2, `paper-claim-strength` 2 in 2. Bare "significant" was in 17 of 19, which is why the rule asks for a result word after it. The abstract number is high partly because the corpus lacks the sections that state those figures. Remeasure before raising any of these above its priority.
- **`paper-against-meaning` counts words through `rwlib/drift.py`**, the same lists the model rewrite gate and `verify.py` use. It stays P1: an author may have changed the claim on purpose.
- **P0 is reserved for mechanical facts**: an undefined key or label, a missing file, the gap marker this skill writes, and the engine's safety band. No claim-word finding is ever above P2.
- **Includes and declared `.bib` files stay inside the main file's directory.** `--bib` is the user's own choice and is not confined.
- **A new field pack is a new file** under `references/packs/`, with a line in `SKILL.md`. Nothing parses it.
- The Script CLI section in `SKILL.md` restates the argparse definitions by hand. Keep it, the Commands block here, and `add_argument` calls in step.
