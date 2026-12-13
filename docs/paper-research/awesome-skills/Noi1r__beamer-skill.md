# Noi1r/beamer-skill

URL: https://github.com/Noi1r/beamer-skill
Commit: f3d62c0
License: MIT (LICENSE file, Copyright 2026 Noi1r)
Category: Submission, Formatting & Conversion

## What it is
A Claude Code skill for building, compiling, and reviewing Beamer slide decks. It has a create workflow with phase gates, a quality score, a set of review actions (review, audit, pedagogy, visual-check, validate, extract-figures), and TikZ rules. Most of it is slide layout and talk design. The `example/` folder holds sample decks and third-party paper PDFs.

## Worth borrowing
- Reuse a figure only with its source on the page. The extract-figures action requires a `Source:` line with a `\citet` key under every figure taken from another paper. Source: `beamer/references/review-actions.md`, "extract-figures", Rules. Our `figures-tables.md` says nothing about attributing reused figures. A check is partly scriptable: a figure environment or `\includegraphics` path outside the paper's own figure folder, with no `\cite` nearby.
- Reject low-resolution raster figures before they ship. The skill warns when an extracted image is under 800 px wide and suggests a vector or redrawn figure. Source: `beamer/references/review-actions.md`, extract-figures, Rules. Fully scriptable from the image header. This fits `paper_check.py`, which does not look at figure resolution.
- Never hardcode a point that sits on a plotted curve. Compute the coordinate from the same function. Source: `beamer/SKILL.md`, section 2.6. This is a TikZ rule, but the principle (derived values come from one source) matches our `figures-tables.md`, which says a placeholder must not contain made-up curves. Only worth it if we review TikZ figures.
- A pagination rule for long tables: repeat the header row, mark the continuation in the title, split only at a group boundary, and never leave a last page with fewer than three rows. Source: `beamer/SKILL.md`, section 3e. Our tables guidance does not cover splitting, but a paper table rarely needs to split, so the gain is small.

## Anti-slop we are missing
Nothing new. The one candidate, conversational hedging such as "wait, not exactly" (`beamer/references/create-workflow.md`, 3a), is already our pattern 31, narrated candor.

## Scripts and resources
- `beamer/references/review-actions.md`: a clean 5-category review table (grammar, typos, overflow, consistency, academic quality) with a Current / Proposed / Severity issue format. Worth one reopen as a comparison with our `paper_check.py` output.
- `beamer/references/tikz-standards.md`: not opened. Only relevant if we add figure linting.

## Leave behind
- The numeric quality score with deductions (for example, -100 compile failure, -15 per overflowing diagram, -5 per sparse slide) and the "score below 90, loop up to three times" rule. The weights have no basis in evidence, and we have a rule against scores.
- The word limits and slide density numbers (7 bullets, 2 equations, 5 new symbols per slide) are talk-specific. They do not carry over to papers.
- `example/` commits third-party paper PDFs and figure PNGs taken from those papers (for example, a 2025 Bünz et al. paper and a clinical study). That is a copyright problem for the repo, and it is not something to copy.
- The skill requires XeLaTeX only and bans overlays. Both are talk rules.

## Red flags
None seen in what I read. The skill does not ask the model to fetch URLs or send data. It writes its visual-check output to `/tmp`, which is a minor hygiene point and not a risk.

## Read
- beamer/SKILL.md (all of it)
- beamer/references/review-actions.md (all of it)
- beamer/references/create-workflow.md (all of it)
- Repository file listing for the other five markdown files (not opened)

Verdict: low
