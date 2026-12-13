# terryfyl/claude-statistical-analysis-skill

URL: https://github.com/terryfyl/claude-statistical-analysis-skill
Commit: 82d1042
License: MIT
Category: Data Analysis & Statistics

## What it is

A Claude Code skill that acts as a statistical consultant. It profiles the data and checks assumptions before it picks a method, switches to a non-parametric test when normality fails, and says so in the output. Every analysis is meant to produce an APA table, a figure, and a results paragraph.

## Worth borrowing

- Disclose a method switch at the point it happens. The SKILL.md shows a note that names the failed test, its p value, and the replacement. Our `references/method.md` already asks for every choice to be reported, so this is a formatting detail, not a new practice. Nothing new.

Nothing else new. Our `references/evaluation.md` already covers setup, uncertainty, ablations, and results that went against the authors.

## Anti-slop we are missing

Nothing new. The skill's paragraph templates are fixed frames ("revealed a significant difference in ... between ..."). That is the template-phrase pattern we already flag as #39 in `patterns.md`, so the repository is a bad example of the thing we already catch.

## Scripts and resources

- `references/methods-index.md`: method selection tables. Useful only if we ever write statistics guidance. Not needed for prose.

## Leave behind

- Hard-coded power-analysis numbers in SKILL.md (for example, a t-test sample size per group for each effect size). These are copied values, not computed here, and the file does not say which software or formula produced them.
- Normality decided by a sample-size cutoff plus skewness and kurtosis thresholds. Reasonable as a default, but it is a rule of thumb presented as a procedure.
- Results language that equates p below .05 with "significant" in code. That is a naming choice the paper should make, not a template default.
- The "output triple" check is claimed in the README as enforcement. I did not open the code that implements it, so I cannot say it works.

## Red flags

None seen. No network calls, no instructions aimed at an AI reader.

## Read

- `README.md`
- `SKILL.md` (about 14,000 of its characters)
- `references/methods-index.md` (first 2,500 characters)

Not opened: `references/full-workflow.md`, `references/code-patterns.md`, `references/table-formats.md`, `assets/report-template.md`, `docker/`.

Verdict: low
