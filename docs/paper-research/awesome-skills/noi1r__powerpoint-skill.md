# noi1r/powerpoint-skill

URL: https://github.com/noi1r/powerpoint-skill
Commit: a39cd8c
License: MIT (LICENSE file, Copyright 2025)
Category: Submission, Formatting & Conversion

## What it is
A skill that builds PowerPoint decks from papers or notes with PptxGenJS. It renders LaTeX formulas as native Office math through pandoc, with an image fallback, and has a diagram pipeline (Graphviz, Mermaid, TikZ). It is the PowerPoint sibling of the Beamer skill from the same author.

## Worth borrowing
- A formula manifest that every equation passes through, with one entry per formula and a check that blocks delivery when any entry carries an error. Source: `powerpoint-slides/formula-rendering.md`, sections 1 to 3: "Entries with `error` must be fixed (correct the LaTeX) or replaced with plain text." Our checker finds undefined references and citations, but it does not check that each equation in a manuscript compiles or renders. A per-equation manifest is a small, scriptable step, and it fits `paper_check.py` if the paper's LaTeX is compiled.
- Route each formula to the cheapest faithful renderer, and keep the rule in one place. Source: `formula-rendering.md`, "Two rendering pipelines". This is a slides concern and does not carry to a paper, where the output is LaTeX.

## Anti-slop we are missing
Nothing new. The repository has no prose rules beyond the density and review checks, and those are slide-specific.

## Scripts and resources
- `powerpoint-slides/formula-rendering.md`: the manifest contract (the render fields and the error rule) is the one piece worth a reopen.
- The other reference files (`diagram-rendering.md`, `pptxgenjs-reference.md`) and the 826-line SKILL.md were not opened.

## Leave behind
- Heavy host dependencies: Node, pandoc, MacTeX, Graphviz, LibreOffice, and optional Mermaid and Ghostscript. The README lists them as "required". A plugin that makes a reader install all of these is a poor fit for us.
- The README quotes a 29-rule set and a numeric quality score (start at 100, deduct per issue). The score has no evidence behind the weights, and we avoid scores.
- The `fg_color` option and the image fallback exist only because slides need a colored background. Not relevant to a paper.

## Red flags
None seen in what I read. The README asks the user to install a fork of a third-party pdf-mcp server (`claude mcp add pdf-mcp --scope user pdf-mcp`). That is a normal install step, but it adds a server with user scope, and the user should choose that knowingly.

## Read
- README.md (first 120 lines)
- powerpoint-slides/formula-rendering.md (first 110 lines)

Verdict: low
