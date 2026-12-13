# chingswy/skill-research-figure

URL: https://github.com/chingswy/skill-research-figure
Commit: db2763b
License: none (no license file, so default copyright applies and nothing here is copied)
Category: Figures & Visualization

## What it is

Claude Code skills for drawing method pipeline figures as LaTeX TikZ, compiled with pdflatex, and 3D renders through Blender. The README and the main skill are in Chinese and English. The TikZ path asks for the pipeline structure, confirms it with the user, writes the `.tex` file, compiles it, and checks the PNG.

## Worth borrowing

- Compile, rasterize, look, fix. The TikZ path compiles the figure and reads the PNG back before it reports. Our `figures-tables.md` already says to check the exported page and not the plotting window, so this is a repeat. Source: `.claude/skills/research-figure/scripts/compile_tikz.sh` (read in part).
- Two-round structure confirmation. Round one shows the extracted module chain and asks the user to name the novel modules. Round two is skipped unless the method is complex. A short confirm step before drawing is a fair pattern for a figure skill, and `rabbit-papers` has nothing like it in its figure reference. Source: `SKILL.md`, "TikZ Phase 2".

## Anti-slop we are missing

Nothing new. The repository has no prose rules.

## Scripts and resources

- `.claude/skills/research-figure/scripts/compile_tikz.sh`: pdflatex with two passes, then PNG output, with install hints when pdflatex is missing. Worth a look only if we ship a figure compile step. Read only the first 50 lines.
- `.claude/skills/research-figure/references/color_schemes.md`: five low-saturation TikZ palettes, each with a stated use. Our figure file says never rely on color alone, so a palette catalog would be a new file, not a fix.

## Leave behind

- The color schemes are chosen by taste ("never use vivid colors"), with no contrast or grayscale check. Our figures file asks for a grayscale-safe print, which this one does not.
- The Blender path needs a local Blender install and a path env var. Out of scope for a writing plugin.
- The bundled `skill-creator` folder is a copy of Anthropic's skill-creator tooling with its own license file. I did not open it, and it is not ours to ship.

## Red flags

None seen in the files I opened. The first 50 lines of the compile script call only `pdflatex`, and I did not read the rest.

## Read

- `README.md` (first 90 lines)
- `.claude/skills/research-figure/SKILL.md` (first 110 lines)
- `.claude/skills/research-figure/references/color_schemes.md` (first 60 lines)
- `.claude/skills/research-figure/scripts/compile_tikz.sh` (first 50 lines)

Not opened: the other references, the Blender utilities, the templates, the `skill-creator` scripts.

Verdict: low

Best single idea: none that we lack. The compile-and-look habit is already in `figures-tables.md`.
