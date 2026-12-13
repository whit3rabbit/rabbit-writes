# huiyuli-2000/gen-pseudocode-skill

URL: https://github.com/huiyuli-2000/gen-pseudocode-skill
Commit: 6ba427f
License: MIT License, Copyright (c) 2026 Huiyu-Li
Category: Figures & Visualization

## What it is

A skill that turns a paper's method, or its code, into LaTeX pseudocode written with `algorithm2e`. It asks for method-level pseudocode, orders the output as rationale, LaTeX, complexity, and compile result, and runs a compile script on the result.

## Worth borrowing

- Method-level abstraction with an explicit exclude list. Keep the pipeline, the key optimization, the math, and the novel module. Drop tensor moves, framework calls, and engineering clutter. Our `method.md` says "give the design in execution order" but has no rule for what a method section leaves out. Source: `SKILL.md`, "Abstraction Level", and `references/style_guide.md`, "Anti-Patterns".
- Source priority with a stated rule. Paper methodology wins, the appendix fills gaps, and the code is used only to settle ambiguity. A conflict goes into the rationale as a discrepancy, never silently resolved. Our `method.md` has no equivalent for a method that the code contradicts. Source: `SKILL.md`, "Source Priority".
- Show the bad form next to the good one. The style guide pairs a code-translation block with a method-level block for the same loop. A pair teaches the cut faster than a rule. Source: `references/style_guide.md`, "Anti-Patterns".

## Anti-slop we are missing

Nothing new. The skill is about algorithm notation, not prose.

## Scripts and resources

- `references/style_guide.md`: per-venue notes (NeurIPS and ICML want one compact algorithm, TPAMI expects formal notation and convergence text nearby). The venue notes are a rough guide. Our `packs/cs-ml.md` already tells the author to read the venue's call first, so use this file only as a cross-check.
- `scripts/compile_algo.py`: retries compilation. Not opened.
- `scripts/test_algo.log` and `scripts/test_algo.aux`: build debris committed to the repository. Do not copy this habit.

## Leave behind

- Venue claims are stated as facts with no source. Our `packs/cs-ml.md` is right to say the venue outranks the skill and to tell the author to read the current call.
- The "Complexity Analysis" section is requested in every output, even when the method has no clear complexity. The skill lets the author "state assumptions" but does not say when to omit the section.
- Pseudocode-only scope. No work on figures, claims, or citations.

## Red flags

None seen in the files I opened.

## Read

- `SKILL.md` (whole file)
- `references/style_guide.md` (whole file)

Not opened: `README.md`, `references/notation.md`, `agents/openai.yaml`, `scripts/compile_algo.py`.

Verdict: low

Best single idea: the paper-over-code rule with a visible discrepancy note, for `method.md`.
