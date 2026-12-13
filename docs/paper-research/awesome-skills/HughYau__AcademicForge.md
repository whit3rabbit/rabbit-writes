# HughYau/AcademicForge

URL: https://github.com/HughYau/AcademicForge
Commit: 1947106
License: MIT (LICENSE file, copyright 2024 Academic Forge Contributors)
Category: Skill Suites

## What it is
A selector and installer for academic skills across Claude Code, OpenCode, and Codex, with a website and a registry. Most of the 63 markdown files are a bundled "claude-science" set (protein tools, genomics, literature review, dossiers) and a scientific-visualization skill. Only the figure material and one narrative skill touch our scope.

## Worth borrowing
- Render-then-verify for figures (skills/claude-science/figure-style/SKILL.md, section 9.1). After saving, it checks every visible text box for overlap with other text and with spines, and asserts that all text stays inside the figure bounds. Why it helps us: our `figures-tables.md` says "check the exported page" but nothing checks it. A geometry check is scriptable for matplotlib output. It is outside `paper_check.py` unless we add a plotting hook, so treat it as a candidate, not a gap in the prose engine.
- Data-fidelity rules for figures (figure-style, section 1). Excluded rows never enter a summary statistic. Every summary mark states n and the unit of replication. Every title must hold for every category on the axis. Each quantitative claim has one canonical value across panels, caption, and abstract. Our `argument.md` consistency section covers the last point. The first three are not in `rabbit-papers` and fit `figures-tables.md`.
- Whole-deck editor pass (claude-science/paper-narrative/SKILL.md). Given the abstract and every caption, one pass names the arc, the missing panels, and a kill list of figures that should be demoted. Our `figures-tables.md` plans one figure per message, but nothing asks whether the set of figures tells the story. Worth one paragraph in `figures-tables.md` or the plan mode.

## Anti-slop we are missing
Nothing new. The skills in this repository are research and figure skills, and their writing guidance is about citations, not patterns of machine prose.

## Scripts and resources
- `skills/claude-science/figure-style/SKILL.md`, section 9.1 (bbox overlap code) and section 8 (anti-patterns such as an excluded row entering a summary statistic). Worth opening again.
- `skills/claude-science/paper-narrative/SKILL.md`. The arc and kill-list output shape.
- `skills/claude-science/indication-dossier/references/06-writing-style.md`. Link-specificity rules for sourced claims: link to the exact page, cite both sources when they conflict, and do not write "studies show" without naming them. Our `vague-attribution` rule catches the phrase, and this file names the fix.

## Leave behind
- The indication-dossier writing style asks for inline links on every claim and an "industry-trained analyst" voice. That is a pharma-dossier register, not an academic one.
- Most of the bundled science skills (AlphaFold, ESMFold, Boltz, DiffDock, and others) are tool wrappers with no bearing on prose or on checking papers.
- The paper-narrative kernel is a set of schema builders. The model does all the judging, and the convergence test ("would_send_for_review == yes") is the model grading itself.

## Red flags
- The project website (site/src/layouts/Layout.astro, lines 20 and 45 to 50) loads Google Analytics (`googletagmanager.com`, a fixed property ID) on every page of the site. This is telemetry on the project's website. It is not in the skill files, and the skills themselves make no network calls that I read.
- No injection text found in the files read. A search for ignore-previous phrasing and fetch commands returned only the expected hits in README and site code.

## Read
- README.md (first 30 lines, Chinese-language, with the Claude Science feature note)
- skills/claude-science/figure-style/SKILL.md (sections 1, 8, 9)
- skills/claude-science/paper-narrative/SKILL.md
- skills/claude-science/indication-dossier/references/06-writing-style.md
- skills/scientific-visualization/SKILL.md (headings only)
- skills/scientific-visualization/references/publication_guidelines.md (headings only)
- site/src/layouts/Layout.astro (grep for script and analytics lines)
- Repo-wide search for injection and network terms (no files opened from that search beyond the above)

The README is in Chinese. Its ideas that carry over to English are the figure checks and the whole-deck pass above. The install-platform material is Chinese-facing and does not carry over.

Verdict: low
