# mapika/nice-figures

URL: https://github.com/mapika/nice-figures
Commit: 220da48
License: MIT (Copyright 2026 Mark Marosi)
Category: Figures & Visualization

## What it is
A matplotlib style helper and a Claude Code skill (also usable by other agents through `AGENTS.md`) that draws figures in one house register: bold titles, soft palettes, smoothed trends with shaded bands, rounded bars, no grid, bottom and left spines only. It ships `soft_style.py` plus 16 copy-paste recipes for common plot types, and it says to render the figure and look at the PNG before delivering.

## Worth borrowing
- **Look at the render before delivering.** The skill makes this mandatory and lists what to check: legend over data, unlabeled series, clipped bars, colliding ticks, wrong font. Our figure work has no render step, so a figure goes out unchecked. (`plugins/nice-figures/skills/nice-figures/SKILL.md`, "Inspect before delivering")
- **Split the checklist.** Some items are checked in code (style called first, title helper used, PDF and PNG both saved). Others are checked on the image. Mixing them hides which step can be automated. (same file, "Code-level checklist")
- **Legible at half scale.** For a paper figure, shrink it to 50 percent and confirm it still reads. A cheap proxy for print legibility, and it pairs with a size gate for the print width. (same file, last code-level item)
- **Embedded fonts as a venue check.** The skill exports TrueType (Type 42) fonts so PDFs pass IEEE, ACM, and NeurIPS font checks. Our figure guidance says export vector but does not name font embedding. A check for Type 3 fonts in figure PDFs is a script idea. (`AGENTS.md` and `SKILL.md`, Export and Paper-column sections)
- **Paper-column scale factor.** One global scale for single-column (about 3.5 inch) and 5 to 7 inch double-column figures, with fonts and line widths following the figure size. (`SKILL.md`, "Paper-column figures")
- **Multi-series limit.** About four series per panel, then split into small multiples. A line count check is easy to script. (`SKILL.md`, Common mistakes, item 2)
- **Placeholder data by replacement.** When the user supplies arrays, drop every synthetic value. Do not mix invented placeholder data with real data. (`SKILL.md`, "If the user has actual data")

## Anti-slop we are missing
- **Plot that hides its own smoothing.** A smoothed trend and a shaded band drawn over raw points, with no note in the caption that the line is smoothed. The band can then read as measured uncertainty when it is a kernel estimate. A check could require the caption to name the smoother when the figure has one. Source: `SKILL.md` (smoothed trends with shaded bands), `soft_style.py` docstring for `rolling_band`. Example I made up: a caption that says "Accuracy over training" over a dashed curve and a shaded band, with no word about smoothing.
- **Placeholder only in code.** The skill says to mark synthetic data "as a placeholder in a comment." A code comment does not reach the reader of the figure. Our placeholder rule should apply to the figure itself. Source: `SKILL.md`, "If the user has actual data," last line.

Prose anti-slop: Nothing new.

## Scripts and resources
- `plugins/nice-figures/skills/nice-figures/scripts/soft_style.py`: the helper module (rounded bars, top legend, log ticks, save figure). Its docstring says it depends only on matplotlib and numpy. Worth opening if we ever ship a plotting helper.
- `plugins/nice-figures/skills/nice-figures/SKILL.md`: the pre-delivery render checklist and the common-mistakes list. The most reusable part.
- `plugins/nice-figures/skills/nice-figures/references/chart_recipes.md`: 16 recipes. I checked the headings only.
- `tests/test_recipes.py`: runs every recipe block in the reference file. A pattern for checking that examples still run.

## Leave behind
- The "Anthropic-style" name and the trigger phrases built on it, plus the "Anthropic-blog originals" recipe group. The skill copies a named company's blog look. We should not name a house style after another organization.
- Warm-earth palettes, Inter font, and the cream background option. House choices, not findings.
- "Reviewers will flag it" with no source. The cream-background warning is reasonable, but no venue rule is cited.
- Rounded bars. A decorative look that conflicts with a plain bar chart in a paper, where the bar height has to be read exactly.
- Smoothed fits presented in the same visual weight as measured points. See the anti-slop note above.

## Red flags
None seen. The install path is a `pip install git+...` line and a `curl -O` of one file (`AGENTS.md`, lines 18 to 21). Both fetch code from GitHub, which the user should review before running. The test file uses `exec` on code blocks from the recipe reference, which is test-only. No AI-directed text found in the files I scanned.

## Read
- plugins/nice-figures/skills/nice-figures/SKILL.md (lines 1 to 200 and 280 to 386, with lines 200 to 280 not read)
- AGENTS.md (full)
- README.md (grep for install and font lines, not full read)
- plugins/nice-figures/skills/nice-figures/scripts/soft_style.py (first 120 lines)
- plugins/nice-figures/skills/nice-figures/references/chart_recipes.md (headings only)
- tests/test_recipes.py (grep for exec, not read in full)

Verdict: low
