# xjtulyc/awesome-rosetta-skills

URL: https://github.com/xjtulyc/awesome-rosetta-skills
Commit: 6cffda4
License: MIT (LICENSE)
Category: Discipline-Specific Packs

## What it is
About 169 research skills in 24 discipline folders, from physics to library science, plus a skill-quality standard and a template. The writing-related skills (LaTeX workflow, rebuttal writing, systematic review, grant writing) are general tutorials with code. The three `external/` folders are git submodules, and they are empty in this clone, so the about 340 external skills were not read.

## Worth borrowing
- Rebuttal structure, for when we add a rebuttal mode. Quote each reviewer comment before answering it, number responses as R1.C3 (reviewer 1, comment 3), and show the changed text next to each answer, with a latexdiff option. `rabbit-papers` says rebuttal letters are not covered yet. Source: `skills/00-universal/rebuttal-writing/SKILL.md`, "Key Principles" 3 to 5 and section 2.
- Address every comment, including the ones the authors reject. A rejected point still gets an answer that says why. Source: same file, "Key Principles" 1. This matches our guardrail 3 and suits the rebuttal form.

## Anti-slop we are missing
Nothing new. The rebuttal skill ships "polite phrase banks" for each scenario. Templated courtesy is exactly the boilerplate cluster our catalog flags (item 60), so do not copy the banks. The LaTeX skill's `\TODO{}` macro, which prints a red bracketed note, is the same idea as our `[MISSING: ...]` marker.

## Scripts and resources
- `skills/00-universal/rebuttal-writing/SKILL.md`, the Python parser that splits a raw review into comments. Worth a second look only if we build a rebuttal mode. I read the function names and not the logic.

## Leave behind
- Polite phrase banks for rebuttals, as noted above. Boilerplate by design.
- "Excessive hedging weakens your scientific position" is advice to drop hedges for persuasion. That conflicts with our calibration rules. Keep the calibrated verb.
- The rebuttal script has a branch that returns "Appeal the rejection with a strong rebuttal" as a recommendation. A verdict like that should stay with the author.
- The README's counts (169 original, 510+ ecosystem) are marketing figures. I did not verify them.
- The discipline skills are shallow tutorials. Most cover code libraries, not research methods, so they do not fit our writing focus.

## Red flags
- None seen for injection text or telemetry in the files I read.
- Two install instructions pipe a remote script straight into a shell: Docker's `curl -fsSL https://get.docker.com | sh` in `skills/23-research-workflow/containerization-research/SKILL.md`, and a commented-out elan installer in `skills/14-philosophy/formal-logic/SKILL.md`. Both point at well-known upstream scripts, but a reader should not run either without checking.
- The `external/` submodules are empty here. Their contents are unknown, so do not treat them as vetted.

## Read
- `README.md` (first 2 KB, plus line-level grep for disciplines and counts)
- `SKILL_STANDARD.md` (first 40 lines only)
- `skills/00-universal/rebuttal-writing/SKILL.md` (first 4 KB of 32 KB, plus grep for rebuttal and cover-letter lines)
- `skills/00-universal/systematic-review/SKILL.md` (first 4.5 KB of 26 KB)
- `skills/23-research-workflow/latex-workflow/SKILL.md` (first 6 KB of 24 KB)
- `skills/23-research-workflow/containerization-research/SKILL.md` (lines 70 to 90)
- Keyword scan only: every markdown and script file, for install pipes and injection-style text
- Not read: the other 165 skills, the `external/` submodules (empty), `scripts/`, and the templates.

Verdict: low
