# caylent/tufte-data-viz

URL: https://github.com/caylent/tufte-data-viz
Commit: 080e2fa
License: MIT (Copyright 2026 Caylent)
Category: Figures & Visualization

## What it is
An agent skill that applies Tufte's chart principles to code that renders data: Recharts, ECharts, Chart.js, matplotlib, Plotly, D3, and SVG. It is a set of rules (22 universal rules, a library quick reference, a validation checklist) plus one rule file per library, aimed at screen dashboards and web charts rather than print figures.

## Worth borrowing
- **Can I remove it test.** For each non-data element, ask whether deleting it loses information. If not, delete it. Our `figures-tables.md` has no removal pass for plots. (`rules/anti-patterns.md`, last section)
- **Don't chart what a sentence can say.** One or two numbers belong in a sentence. Three to five ranked items belong in a table. A two-bar chart is almost always worse than a sentence. Useful for a paper's results section, where a figure is often used for data a table would carry. (`SKILL.md`, rule 22)
- **Titles assert findings.** A chart title states the takeaway, and the axis description goes in a subtitle. Our `figures-tables.md` asks for a takeaway first sentence in captions but does not say the same for plot titles. (`SKILL.md`, rule 20)
- **Gray default, one accent.** Default series in neutral gray, one accent for the series that matters, and never more than four hues. Our plot rules say one color per method, which is a different rule. (`SKILL.md`, rule 8)
- **Range-frame axes in matplotlib.** Set the spine bounds to the data range with `set_bounds`, so the axis line stops at the data. Small code idea, and it works in print too. (`rules/matplotlib.md`, range-frame helper)
- **Direct labels instead of legends.** Label the series at the line end. Our plot section says "never rely on color alone" but does not say to drop the legend box. (`SKILL.md`, rule 2)

## Anti-slop we are missing
- **Topic titles with no finding.** A caption or chart title that names the axes and nothing else, such as "Results by Dataset" or "Revenue by Quarter, 2024." A regex can catch titles that lack a verb, but a model is needed to judge a verb that is only a label. Source: `SKILL.md`, rule 20. Example I made up: "Figure 4: Accuracy by Method and Split."
- **Decorative captions.** A caption that restates the axis labels instead of the reading. Same family, model judgment needed.

Prose anti-slop: Nothing new.

## Scripts and resources
- `rules/matplotlib.md`: rcParams block and the range-frame and direct-label helpers. Usable as a starting point if we ever ship a plotting helper, which the brief defers.
- `rules/anti-patterns.md`: the pie, dual axis, truncated axis, and rainbow checks, with per-library detection patterns. Good list to mirror in a figure checklist.
- `SKILL.md` validation checklist (the 22 items at the end). Most items are checkable on source code.

## Leave behind
- The off-white background (`#fffff8`) and the off-black dark mode are screen choices. In a PDF the tint shows as a filled box, and it fights the clean white canvas our figure review would want. Do not copy this default into a paper figure.
- Serif fonts for all data labels. Fine for web, but a paper's font comes from the venue template.
- Aspect ratio 1.5:1 and the sizes 600x400 and 900x600 are web sizes, not column widths.
- Dark mode, animation, responsive breakpoints, and keyboard navigation. None applies to a paper figure.
- Opinion as rules. "Never use pie charts" and "never more than four colors" are defaults the README calls opinionated. Fine as defaults, wrong as absolute rules for a paper that asks for a pie.
- Library-specific code for six chart libraries. None of them is in our stack.

## Red flags
None seen in the files I opened. The demo page `docs/index.html` loads ECharts, Chart.js, Plotly, and D3 from a public CDN, and a web font from jsDelivr. That is the demo only, not the skill, and the skill itself makes no network calls. No AI-directed text in the markdown.

## Read
- SKILL.md (full)
- rules/anti-patterns.md (full)
- rules/matplotlib.md (first 120 lines, which covers the rcParams and helpers)
- README.md (grep for links and claims, not full read)
- _docs/generate_showcase.py and examples/*.py, examples/*.js (grep for network calls and AI-directed text, not read)

Verdict: low
