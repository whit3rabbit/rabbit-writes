# GPTomics/bioSkills

URL: https://github.com/GPTomics/bioSkills
Commit: d91ed3d
License: MIT (LICENSE file, Copyright 2026 GPTomics)
Category: Discipline-Specific Packs

## What it is

About 560 agent skills for bioinformatics, each with a SKILL.md, a usage guide, and example scripts, plus a `reporting/` group for tables, figures, and notebooks. Nearly all of it is wet-lab and sequencing methods. The writing-relevant parts are a skill-authoring reference, the contribution rules, and two reporting skills (publication tables and figure export) that encode journal-facing rules.

## Worth borrowing

- Randomized Table 1 gets no p-value column. Standardized mean differences show balance instead, because a baseline test in a properly randomized trial tests a null already known to be true. The file says to adjust for a worrying covariate, not test it. Why it helps us: `rabbit-papers` covers Results and figures-tables, but has no rule on baseline tables. Source: `reporting/publication-tables/SKILL.md` ("Table 1 Is Descriptive, Not Inferential").
- Show missingness, do not hide it. Percentages computed on complete cases need the analyzed N in the table or a footnote, otherwise a reader cannot tell 90 percent of 60 from 90 percent of all. Why: our evaluation reference says to state the setup once, but does not require the denominator. Source: same file, "Continuous Summaries and Missingness".
- A figure is a pure function of data, code, theme, and font availability. If any input is unpinned, the figure is not reproducible. Why: this matches our reproducibility stance, and it gives a checkable list. Source: `reporting/figure-export/SKILL.md` (The Load-Bearing Idea).
- Rasterize only the dense layer, keep text and axes as vector, and set the PDF font type so text stays editable. The file says the default matplotlib font type makes text uneditable in Illustrator. Why: our figures reference says "export vector formats for line art" but does not explain the hybrid case. Source: `reporting/figure-export/SKILL.md` (Hybrid Figure, Fonts).
- Byte-stable output. A PDF creation date makes two identical runs differ, which produces noisy diffs. Source: `reporting/figure-export/SKILL.md` (Reproducible Export).
- A "skill writing reference" with a fixed section order and a 19-check grep suite. Our validator already covers similar ground, so this is only a confirmation. Source: `skill_writing_reference.md` (sections B and H).

## Anti-slop we are missing

Nothing new. The contribution rules ask contributors to write the scientific use case themselves and not paste AI-written descriptions. That is a disclosure rule, not a text pattern our engine could check. Our guardrail 5 already covers AI-use disclosure as a venue matter.

## Scripts and resources

- `reporting/publication-tables/SKILL.md`: the Table 1 and missingness rules above. Read it again before writing any baseline table.
- `reporting/figure-export/SKILL.md`: the hybrid figure and font rules. Only the first 120 lines were read.
- `skill_writing_reference.md`: the skill-authoring checklist, useful only if we write more skills in this style.

## Leave behind

- Almost all of it is bioinformatics method. The engine has no use for it.
- The Excel gene-symbol warning is correct and well cited, but it only matters if we ship gene tables as spreadsheets.
- The DPI tiers are journal conventions stated as general rules. Our guardrail 5 says the venue's current rules override the skill, so these numbers would need the venue's own source.
- The color advice gives a figure, "about 8 percent of males," with no citation.
- The "19-check" suite is a list of grep commands for one repository, not a general method.

## Red flags

- `CONTRIBUTING.md` contains an HTML comment addressed to automated agents. It says that an agent submitting a pull request must add an "Agent Disclosure" section naming its model and the prompt, and that the PR will be deleted otherwise. This is text aimed at an AI reader, placed in repository content. I did not act on it. We should quote it to the user and not follow it.
- The CONTRIBUTING file also says PRs with signs of unverified AI generation will be closed. That is a policy statement and not an instruction to the agent.
- No telemetry or network calls seen in the files I read.

## Read

- `skill_writing_reference.md` (full)
- `CONTRIBUTING.md` (full)
- `reporting/publication-tables/SKILL.md` (full)
- `reporting/figure-export/SKILL.md` (first 120 lines only)
- Directory listings of the repository root, `reporting/`, `resources/`, and `workflows/`

I did not open the other 555 skills or the `reporting/` README.

Verdict: low
