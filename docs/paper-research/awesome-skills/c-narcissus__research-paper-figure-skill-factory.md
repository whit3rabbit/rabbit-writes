# c-narcissus/research-paper-figure-skill-factory

URL: https://github.com/c-narcissus/research-paper-figure-skill-factory
Commit: b9cc581
License: MIT No Attribution (MIT-0), Copyright 2026 OpenAI
Category: Figures & Visualization

## What it is

A meta-skill that builds a reusable figure-making skill for one class of paper figure (method framework, pipeline, taxonomy, and so on). It gates the build through a corpus plan, evidence extraction, a taxonomy, and a locked skill package. The rendering path is image generation, not code drawing.

## Worth borrowing

- Evidence sufficiency labels on a taxonomy: `full`, `thin`, `pilot`, `fallback`. Only the first can support a production-grade lock, and the others need the user to accept the limit in writing. Our `argument.md` has a strength ladder for claims but nothing that grades the whole evidence base. A `rabbit-papers` plan could carry one label per section. Source: `references/evidence-extraction-first-protocol.md`.
- Multi-label counts for figures. One figure can count toward several roles, and the file says to store counts per label. Useful if `rabbit-papers` ever inventories figures from a corpus. Source: same file.
- A review rubric with a "caption boundary" row: is detail pushed into the caption instead of the figure body. Our `figures-tables.md` says a reader who skips the body should not be misled, but it does not ask whether the figure body carries detail the caption should own. Source: `references/review-and-iteration-rubric.md`.
- "Regenerate only when a caption or minor label edit cannot fix it." A short stop rule for figure revision. Source: same file, "When to regenerate".

## Anti-slop we are missing

Nothing new. The repository covers figure design and image prompts. It has no prose rules.

## Scripts and resources

- `references/review-and-iteration-rubric.md`: the 12-row figure review table and the revision-type list (conservative, structural, style, thesis, slot repair). Worth opening again when we write a figure review step.
- `references/evidence-extraction-first-protocol.md`: the evidence gate and label set above.

## Leave behind

- The whole gate machinery: about 20 reference files, 14 examples, and state-footer rules. It is written for a chat host, and most of it has no place in a plugin that runs scripts.
- The gates are mostly prose. The `SKILL.md` lock rules name state fields that a reader would have to check by hand. I did not open the repo's scripts, so I cannot say whether any of them enforce the gates.
- Image generation is the only renderer. It cannot produce a figure that a LaTeX reviewer can edit, and our users need that.
- Requires a live image model and a specific host (ChatGPT web, Codex `$imagegen`). Not portable to our target.

## Red flags

None seen in the four files I opened.

## Read

- `README.md` (first 120 lines)
- `SKILL.md` (first 120 lines)
- `references/review-and-iteration-rubric.md`
- `references/evidence-extraction-first-protocol.md`

Not opened: the other 15 reference files, the examples, the templates, `publish/`, `metadata.json`.

Verdict: low
