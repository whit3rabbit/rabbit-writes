# youngfujun/stata-graphics-skill

URL: https://github.com/youngfujun/stata-graphics-skill
Commit: fe63f27
License: none (no LICENSE file, so default copyright applies and nothing here may be copied)
Category: Figures & Visualization

## What it is
A reference set for an AI assistant writing Stata graphics code, aimed at empirical economics. A routing table sends each figure type (event study, coefficient plot, marginal effects, RD, bar and box charts) to the right reference files, and a bridge file explains how to pull stored estimates out of Stata results before plotting. The README is bilingual (Chinese first).

## Worth borrowing
- **Figures come from stored results, not retyped numbers.** The bridge file says to read the estimates from the model's stored results before plotting, and never to swap an interval endpoint for the point estimate. Our `argument.md` says every number traces to a script, but our checker only compares abstract numbers. A check could compare plotted values with the table values in the same paper. (`references/estimation-to-graph.md`, sections 1 and 2, and the rcap pitfall in `SKILL.md`)
- **Template first, then fill in.** Read the closest template, then the style files the routing table names, and write code last. Our `rabbit-papers` already routes by section, so the idea is familiar. The new part is that the routing table keys on figure type, which we do not have. (`SKILL.md`, Execution Protocol and Routing Table)
- **Freeze the export.** A live graph stays editable and changes with the scheme. An `asis` save freezes the look. Keep the editable source and an exported copy for the camera-ready version, and record which one went to the venue. (`references/export-combine.md`, section 2.3)
- **Vector for line art, raster only when the venue asks.** The decision rule is short and right. Our `figures-tables.md` says export vector for line art. This adds the case where a publisher needs a bitmap. (`references/export-combine.md`, section 1)
- **Revision notes that record silent template errors.** The README's revision history says an event-study baseline was drawn at the wrong position (`xline(2.5)` changed to `xline(4.5)`). A reference-line position check against the axis range would catch that class. (`README.md`, revision history, first entry)

## Anti-slop we are missing
Nothing new. The pitfalls are Stata syntax, not prose. The only figure-side pattern worth a check is a reference line or annotation whose position is hard-coded and never checked against the axis values. Example I made up: a dashed zero line placed at x = 2.5 on an axis whose periods run from -5 to 10. A script could compare the line position with the axis range in the source, but it would need the figure's own data.

Prose anti-slop: Nothing new.

## Scripts and resources
- `references/estimation-to-graph.md`: the bridge file for stored results across regress, reghdfe, csdid, did_multiplegt, rdrobust, and teffects. The most useful file, if the paper is empirical.
- `references/export-combine.md`: save, combine, and export rules, with the vector and raster decision.
- `SKILL.md` pitfalls list: ten Stata-specific errors. Useful only to someone writing Stata code.

## Leave behind
- The whole repository for our use. It is Stata-only, and we do not write Stata.
- No license. Do not copy any text or templates. Ideas only.
- Claims of trust in a manual ("可信参考手册," a trusted reference manual) rest on a single-user project with no tests I could find. The reference pages cite Stata 19 manual page numbers, which I did not check.
- Dependency on a third-party skill (`dylantmoore/stata-skill`) installed by copying into `~/.claude`. Not something we should replicate.
- Chinese-only README sections. The English carry-over is the technical content in the reference files, which is English.

## Red flags
None seen. The README asks the user to clone a repository and copy files into `~/.claude/`, which is a manual install step. The skill's own routing text tells the assistant which files to read before writing code. It is a mandatory read order, not a request to act outside the task. No network calls in the markdown I read. I did not find any text aimed at a model that asks for an action outside the figure task.

## Read
- SKILL.md (full)
- references/estimation-to-graph.md (first 110 lines)
- references/export-combine.md (first 80 lines)
- README.md (first 80 lines)
- Other reference files (axes, ci-bands, markers, colors, lines, legend, graph-templates, and others): not read. Titles only, from the routing table.
- CHANGELOG.md: not read. The baseline fix is cited from the README revision history.

Verdict: low
