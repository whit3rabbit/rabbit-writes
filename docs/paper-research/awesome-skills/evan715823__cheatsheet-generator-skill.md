# evan715823/cheatsheet-generator-skill

URL: https://github.com/evan715823/cheatsheet-generator-skill
Commit: c33d9ac
License: MIT
Category: Reading, Summarization & Q&A

## What it is

A Claude Code skill that turns course materials (PDF, PPTX, Markdown, images) into a dense, color-coded LaTeX exam cheatsheet. A local form collects layout choices, then a local browser editor lets the student request edits in plain language and attach screenshots.

## Worth borrowing

- A blocking local loop for review: the agent waits on a request from the browser, applies the edit, and posts the new file back. Our `rabbit-papers` review and revise modes work only in chat. This would help a reviewer who wants to mark passages in place, but it is a large build for a small gain. Source: `skills/cheatsheet-generator/SKILL.md`, Step 3.2, and `scripts/editor_server.py`.
- Compile the output after each edit and show the first page as a preview image. For LaTeX papers this would catch a broken build before the author reads the PDF. Source: `scripts/editor_server.py`, `compile_preview()`, which runs `latexmk` and `pdftoppm`.
- Clean up extraction folders as the last step of a run. Our skills should check they leave no temporary files behind. Source: `SKILL.md`, Step 3.3.

## Anti-slop we are missing

Nothing new. The generation rules push for density, not for prose quality. The rules ask for "extreme-density" output that "fills the entire page" and for abbreviations such as "w/", "s.t.", and "WLOG". Those are the opposite of what our `academic` register is for.

## Scripts and resources

- `skills/cheatsheet-generator/scripts/editor_server.py`: the blocking request queue and the `compile_preview()` function. Worth opening again only if we build a live review loop.

## Leave behind

- The prompt asks for "extreme density" and says to keep writing until the page is full. That rule would pad a cheatsheet with filler, and a model following it would add content to fill space.
- Abbreviation rules (thm, def, w/, s.t.) trade readability for space. That suits a cheatsheet and would not suit a paper.
- The skill has no tests and no validation of the generated LaTeX beyond the compile step.
- Sample materials and three screenshots in `examples/` total about 4.9 MB. We do not need them.

## Red flags

None seen. The two servers bind to 127.0.0.1 on a random port. The `subprocess` calls run fixed `latexmk` and `pdftoppm` commands. A grep-style search of the scripts found no outbound HTTP calls.

## Read

- `skills/cheatsheet-generator/SKILL.md` (full)
- `skills/cheatsheet-generator/scripts/editor_server.py` (lines 55 to 82, and the `st` hits)
- `README.md` (searched with `st` for fetch, send, upload, and telemetry strings)
- `scripts/config_server.py` and `templates/cheatsheet_base.tex` (searched with `st`, not read in full)

Verdict: low
