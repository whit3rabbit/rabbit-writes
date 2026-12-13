# openraiser/paperfit

URL: https://github.com/openraiser/paperfit
Commit: dc6b8cf
License: MIT (LICENSE file, Copyright 2026 PaperFit)
Category: Submission, Formatting & Conversion

## What it is
A LaTeX layout agent. It compiles a paper, renders each page to an image, has a model find visual defects (orphan lines, empty column space, floats far from their text, table and equation overflow), edits the source, and re-renders. Every candidate edit is kept or rolled back by a gate. It targets layout, not prose. The repository is large (77 markdown files, well over 100 scripts, and many configs), and I read only the parts about content protection and writing rules.

## Worth borrowing
- Classify every span of the manuscript, and give each class its own edit rule. Source: `config/content_boundaries.yaml`. Classes run from layout code (free to change) to metadata (format only), captions (punctuation only), citation keys, equations, data, claims, and bibliography entries (no change). Our `--against` guard in `rabbit-papers` treats loss as one flat P0. A per-span class (for example, a caption may change punctuation but not its content) would let a revise pass be stricter where it matters and looser where it does not.
- Change budgets with automatic rollback. Source: the same file, `violation_thresholds`. A change under 5 percent of words is logged, 5 to 15 percent needs a manual check, and over 15 percent, or a deleted key sentence, rolls back. Our guard checks facts and numbers, not how much prose moved. A word-change percentage per section, measured against the `--against` copy, is scriptable and cheap.
- Render the pages and check the layout that a text checker cannot see. Source: `CLAUDE.md`, "视觉反馈闭环" and the A5 column-void check (`scripts/detect_column_void.py`, an ink-projection pass over the page image). Our `paper_check.py` reads text and never looks at the PDF. Orphan and widow lines and empty column space are measurable from a rendered page, so a render step would add a check we lack. It needs the PDF to be built, which is a larger ask than our current checker.
- A ban on the layout hacks that hide a problem. Source: `CLAUDE.md`, "禁止伪排版" and `config/layout_rules.yaml`, `table.forbid_resizebox`. The rule bans `\resizebox` on tables, `\vspace` and `\newpage` used to force alignment, and a smaller table font to fit. Each is a regex on the `.tex`. Useful for `paper_check.py`, since a fixed table scaled down hides a number that the reader should see.
- Section-level tense rules. Source: `config/writing_rules.yaml`, `tense`. Introduction and results in present, method and experiments in past. Our `method.md` and `introduction.md` say nothing about tense. This is a house convention, and venues differ, so it should be a profile setting and not a default.

## Anti-slop we are missing
- Terms that must not vary. Source: `config/writing_rules.yaml`, `terminology.preferred`, a short table of preferred and avoided words such as "method" over "approach" or "framework". Our `argument.md` asks for one name per concept, but nothing checks it. A per-paper term table that the checker reads is scriptable and needs no model. Ours already has the `patterns.md` list of vague words, so this is a per-document extension, not a new pattern.
- Nothing else new. Filler phrases such as "It is worth noting that" are already in our `clarity_phrases` list. I did not see a contraction rule in the part of `ours.md` I read, so that may be a gap, but I have not confirmed it against the engine.

## Scripts and resources
- `config/content_boundaries.yaml`: the class table and thresholds. Worth reopening when we design the revise guard.
- `config/layout_rules.yaml`: page and float thresholds. Useful only if we add a render check.
- `scripts/detect_column_void.py`: column-void detector. Worth reopening only if we add a render check. Needs OpenCV.
- `scripts/scientific_integrity.py`: not opened.

## Leave behind
- The install path. `package.json` runs `scripts/postinstall.js` on install, and the README suggests a global npm install and a global host install (`paperfit-install --target claude`). A plugin should not write into a user's global host configuration from an install hook. I did not open `postinstall.js`, so I cannot say what it writes.
- A scheduler template for launchd (`scripts/paperfit.scheduler.plist.template`, `install_launchd_scheduler.py`) is a background job on the user's machine. Not something to adopt.
- Depends on a multimodal host to judge the page images, and on a separate VLM evaluator. Our checker is deterministic and should stay that way.
- The numbers (15 percent, 800 px, 30 percent void) are config values with no evidence shown in the files I read.

## Red flags
None seen in the files I read. No text in the CLAUDE.md, agent, or config files asks the agent to fetch URLs, change settings, or send data. The install hook and the global-install flow are noted under Leave behind, not as injection.

## Read
- README.md (first 140 lines)
- CLAUDE.md (first 200 lines)
- config/content_boundaries.yaml (first 150 lines, all of it)
- config/writing_rules.yaml (first 120 lines, all of it)
- config/layout_rules.yaml (first 60 lines)
- Searched package.json scripts block (postinstall line)

Verdict: medium
