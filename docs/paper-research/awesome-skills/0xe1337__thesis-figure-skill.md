# 0xe1337/thesis-figure-skill

URL: https://github.com/0xe1337/thesis-figure-skill
Commit: 0e178aa
License: MIT
Category: Figures & Visualization

## What it is
A four-skill suite for academic figures: a pre-draw design interview, LaTeX/TikZ drawing, editable draw.io drawing, and an independent figure review with a quantitative audit (print DPI, minimum print font size, overlap and routing checks on PDFs and draw.io XML).

## Worth borrowing
- **Pre-draw figure contract.** Before drawing, read the draft, then ask one or two coupled questions per round, each with a recommended answer the user can accept with "yes." End with a short locked contract (core claim, hero element, deletion list, print width). Our `rabbit-papers` plan mode has no figure step. This would fit there. (`skills/thesis-figure-grill/SKILL.md`)
- **Deletion list as an output.** The contract names the prose details deliberately left out of the figure. Our `figures-tables.md` says one message per figure but never asks for the cut list. (`skills/thesis-figure-grill/SKILL.md`)
- **Print-size gate.** Measure the figure at the target column width, not at its native size. Raster below 120 DPI fails, 120 to 199 warns, 200 and up passes, and vector PDF is preferred. Text under 6 pt at print width fails. We have no figure-size check at all. (`skills/thesis-figure-review/references/review-rubric.md`, Lens 3)
- **Data integrity rules.** Real numbers are never padded or altered. Missing values become a visible `[TODO: value]`. Illustrative numbers in a conceptual figure must be labeled as placeholders in the delivery message. Our placeholder rule covers unfilled text, not invented plot values. (`skills/thesis-figure-skill/references/data-visualization.md`)
- **Post-render ratio check.** Compare bar lengths with the value ratios in the text, for example 96.4 against 74.6 should draw near 1.29 to 1. This is a mechanical check a script could run on a bar chart's source data. (same file)
- **Severity guard.** Do not raise a user's own domain terms or naming preferences to a blocker. Only a label that contradicts an equation or another label counts. Our `review.md` has severity levels but no such exclusion. (`skills/thesis-figure-review/SKILL.md`, Step 3)

## Anti-slop we are missing
- **Filler figure labels.** Boxes titled "Architecture Overview," "Phase 1: Input Processing," or "Module A" that carry no claim. A regex over figure source (TikZ node text, draw.io `value` attributes) could flag these. Source: `review-rubric.md`, Lens 1. Example I made up: a node reading "Stage 2: Data Processing" over a box that is the only processing step.
- **Meta-jargon in captions and labels.** Same family, but a model reading is needed to judge whether a label adds a fact.

Prose anti-slop: Nothing new.

## Scripts and resources
- `skills/thesis-figure-review/scripts/review_tool.py`: one audit entry point (`audit`, `diff`, `env`, `drawio-check`). The SSIM replication diff against a reference image is the one piece worth reading again.
- `skills/thesis-figure-review/references/review-rubric.md`: the five-lens checklist and the severity table. Good reference for a figure review mode.
- `skills/thesis-figure-skill/references/data-visualization.md`: the zero-baseline and font-size floor and ceiling table.

## Leave behind
- Heavy toolchain: xelatex, draw.io desktop, PyMuPDF, and Pillow. Our test runner works on a checkout with nothing installed, so these would be new dependencies, which needs your approval.
- Duplicated code. `core/review_engine.py`, `core/pdf_qa.py`, and `core/tikz_engine.py` repeat the logic in the skill scripts. A 3,400-line audit script is hard to keep consistent.
- Chinese-specific rules (Songti fallback, 1-character CJK orphan wraps, CJK label language). These only work in Chinese. The English-carry-over ideas are the contract, the deletion list, the print-size gate, and the data integrity rules.
- Unverified claims. The README's platform list and gallery are marketing until someone runs the eval runners, which I did not open.

## Red flags
None seen. Scripts shell out to local renderers (`xelatex`, a draw.io CLI) with fixed argument lists. I found no network calls in the Python code, and no AI-directed text in the markdown.

## Read
- README.md (first part only)
- skills/thesis-figure-review/SKILL.md
- skills/thesis-figure-review/references/review-rubric.md
- skills/thesis-figure-grill/SKILL.md
- skills/thesis-figure-skill/references/data-visualization.md (first part only)
- Function list of skills/thesis-figure-review/scripts/review_tool.py and skills/thesis-figure-skill/scripts/figtool.py (grep of definitions, not the bodies)

Not opened: thesis-figure-skill/SKILL.md, thesis-drawio, design-and-review.md, the eval runners, the examples.

Verdict: medium
