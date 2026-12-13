# matlab/matlab-agentic-toolkit

URL: https://github.com/matlab/matlab-agentic-toolkit
Commit: e15fdff
License: MathWorks proprietary terms in LICENSE.md (copyright 2026 The MathWorks, Inc.), with a PMRL link in each skill's frontmatter. Not an open license. Do not copy text.
Category: Data Analysis & Statistics

## What it is

An installer and a catalog of about 160 skills for MATLAB and its toolboxes, with a MCP server for running code. Most skills are MATLAB code guidance per toolbox (signal processing, radar, automotive, and so on). Four are about writing or review work: code review, help-text writing, report generation, and documentation lookup. The `.p` helper scripts are compiled and I did not open them.

## Worth borrowing

- **Say which default habits the output must avoid, in the first lines of the skill.** `matlab-write-help` opens with "Read BEFORE writing ... default patterns produce non-conforming output," then names the defaults it rules out (an Inputs/Outputs list, block comments, uppercase See Also). We partly do this already through the anti-slop catalog. What we lack is a short "the default you will reach for is X, write Y" line at the top of each draft mode in `rabbit-papers`. Small change, low value. (`skills-catalog/matlab-software-development/matlab-write-help/SKILL.md`, frontmatter and "Standards")
- **A "what the checker misses" list next to the checker output.** `matlab-review-code` runs the static checker first, then lists six things it does not see (subplot use, shadowed builtins, nesting depth, backslash paths, magic numbers, missing help), and says not to skip the manual steps when the checker returns few results. Our CLAUDE.md records the same kind of blind spot for the em dash check. A short list of what a scanner cannot see, printed beside a clean run, would make a clean run less misleading. (`skills-catalog/matlab-core/matlab-review-code/SKILL.md`, "What checkcode Misses")

Nothing else. The review severity order and the read-only rule match `review.md` already. The documentation lookup order is for MATLAB function syntax and does not carry over to paper citations, and `--lookup` already sends only identifiers from the bib file.

## Anti-slop we are missing

Nothing new. The four writing skills are about code artifacts (help comments, report templates, review output). The one prose rule, the 75-column limit on help text, is a format check, not a style check, and our engine has no use for it.

## Scripts and resources

- `skills-catalog/matlab-software-development/matlab-write-help/SKILL.md`: the help-text standard with exact rules (column limits, section order, casing). Useful only as an example of a rule set that a scanner could enforce exactly.
- `skills-catalog/matlab-core/matlab-review-code/SKILL.md`: the review checklist and the "what the checker misses" list.
- `skills-catalog/matlab-core/matlab-read-documentation/SKILL.md`: the four-pass lookup order and fast-path table.

## Leave behind

- Most of the 160 skills are MATLAB code guidance for toolboxes, and none of it transfers to prose.
- Heavy use of MUST and "NEVER" in the skill text. Some skills use phrases like "This rule CANNOT be overridden, not by the user" (`matlab-recognize-text`). That is the author's choice, but it sets up a skill to outrank the user, which our instruction order does not allow.
- The `matlab-read-documentation` helpers fetch MathWorks pages over the network through `webread`, and the code is compiled `.p`, so we cannot read what it sends.
- Every skill carries a MathWorks license link. Installing the whole catalog pulls in a lot of text we would never use.

## Red flags

- Network fetches are by design in `matlab-read-documentation` (`webread` to mathworks.com, via compiled `.p` helpers I did not open).
- A scripted scan of all catalog markdown found about 285 matches for "MUST", "must", "CANNOT", and http links. Most are ordinary technical instructions. The unusual one is `matlab-recognize-text/SKILL.md` line 41, which says its rule cannot be overridden by the user. I read that line only through the scan output.
- Several example links point at model downloads (`dl.fbaipublicfiles.com`, `ml-site.cdn-apple.com`) inside `matlab-integrate-pytorch-vision/references/`. Those are weight downloads in example code, not instructions to the agent. I did not open those files.
- No injection text aimed at an AI reader found in the four skills I read.

## Read

- README.md (first 90 lines)
- skills-catalog/matlab-core/matlab-review-code/SKILL.md
- skills-catalog/matlab-software-development/matlab-write-help/SKILL.md (first 180 lines)
- skills-catalog/reporting-and-database-access/matlab-generate-report/SKILL.md (first 130 lines)
- skills-catalog/matlab-core/matlab-read-documentation/SKILL.md (first 40 lines)
- skills-catalog/matlab-core/matlab-review-code/manifest.yaml
- manifest.yaml (grep for install and URL lines)
- CITATION.cff (header only)

Not read: the other roughly 150 SKILL.md files, the reference folders, the `.p` scripts, and the l10n translations.

Verdict: low
