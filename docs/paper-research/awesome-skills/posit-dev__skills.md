# posit-dev/skills

URL: https://github.com/posit-dev/skills
Commit: da510d6
License: MIT (Copyright 2025 Posit PBC)
Category: Skill Suites

## What it is

Posit's collection of agent skills, about 130 markdown files. Most are for R, Python, Shiny, Quarto, Posit Connect, and r-lib package work. Of the skills I looked at, only the Quarto authoring references and the alt-text skill touch writing or figures. The repo has a CI validator that runs an external `skill-validator` tool on changed skills, plus two small uv-run scripts for token counts and stale names.

## Worth borrowing

- Alt text for figures, derived from the plotting code and the caption. Source: `alt-text/SKILL.md`, "Key advantage" and "Relationship to captions." Its rules: start with the chart type, name the axis variables, give values only when the code shows them, do not repeat the caption, and skip "image of" openers. We have no alt-text rule anywhere in `rabbit-papers` or `rabbit-writes`, and `figures-tables.md` covers print readability only. This is the clearest gap in this repo for us. It applies to any HTML or README figure, not only to papers.
- Length bands for alt text, by how complex the figure is (2 to 3 sentences for a single plot, 4 to 5 for faceted or layered). Source: same file, "Length guidelines." Concrete and checkable by a script for sentence count.
- Separate "almost certainly stale" from "needs a human look" in a rename check. Source: `find-stale-references.py`, module docstring. A path match is a hard hit. A bare name such as `cli` or `lifecycle` may be an ordinary word, so it is reported for review and does not fail alone. Our `check_no_stale_skill_name` is a single tier. This is a small change, and only worth it if bare-name hits start to be noise.
- A token count per skill directory, for lines and an estimated token total. Source: `count-skill-tokens.py`. Our skills are large and nobody measures them. Worth a check against `validate.py` if skill size becomes a problem.

## Anti-slop we are missing

Nothing new. The repo has no writing-quality rules. Its Quarto references describe syntax and do not name any pattern a script could find.

## Scripts and resources

- `alt-text/SKILL.md` and `alt-text/references/quarto.md`: the alt-text procedure and the fig-alt syntax for `.qmd` files. Worth reopening when we write an alt-text rule.
- `find-stale-references.py`: the two-tier rename check described above. Uses `uv run` with inline dependencies (none required for the stdlib path).
- `count-skill-tokens.py`: needs `tiktoken` and `python-frontmatter`. Not run.
- `.github/scripts/validate-skills.sh`: changed-skill detection through `git diff` against a base ref, falling back to all skills when the base is unknown. It needs the external `skill-validator` tool. Not run.

## Leave behind

- Most of the repo. R package development, Shiny, Connect deployment, and the r-lib skills are out of scope for us.
- The `quarto-authoring` references are Pandoc and Quarto syntax. We do not author Quarto, and the citation syntax there does not affect our checks.
- The CONTRIBUTING rule that skill names take a category prefix is their convention, not ours.

## Red flags

None seen in the files I read. The heads of the two Python scripts show no network calls, but I did not read either script in full, so that is unchecked.

## Read

- `README.md` (first 1,500 characters)
- `alt-text/SKILL.md` (first 4,500 characters)
- `alt-text/references/quarto.md` (first 1,500 characters)
- `quarto/quarto-authoring/references/citations.md` (first 3,000 characters)
- `quarto/quarto-authoring/references/figures.md` (first 2,500 characters)
- `find-stale-references.py` (first 1,500 characters)
- `count-skill-tokens.py` (first 800 characters)
- `.github/scripts/validate-skills.sh` (first 2,000 characters)
- `CONTRIBUTING.md` (first 1,200 characters)

Verdict: low
