# yeap531/word-format-skill

URL: https://github.com/yeap531/word-format-skill
Commit: b4515a2
License: Apache 2.0 (per the batch list, I did not open LICENSE)
Category: Submission, Formatting & Conversion

## What it is
A macOS-only skill that copies the look of a reference .docx (fonts, sizes, indents, spacing, page setup, styles, theme, headers) onto new content. It has the AI edit Word's own exported HTML, not write HTML from scratch, then pastes the result into Microsoft Word through UI automation. A "continue" mode appends to a copy of the reference file so the page setup and styles carry over. The README is in Chinese.

## Worth borrowing
- Append to a copy of the reference file instead of rebuilding its formatting. The README says a paste pipeline cannot carry page setup, style sheets, the theme, or headers, but appending to a copy of the reference keeps all of them. Source: `README.md`, "两种工作模式" (the two working modes). This carries over to English. Our `rabbit-papers` skill does not format a manuscript for submission, and this is the reason a formatting step should start from the venue's own template file, not from a regenerated one.
- Let the model edit only the text inside an exported structure, and never invent the markup. Source: `README.md`, "它解决什么问题" and "致谢" (acknowledgements), which say the AI should not write HTML or OOXML from scratch. Our `--against` guard enforces the same discipline on text, so this is a second instance of an idea we have.

## Anti-slop we are missing
Nothing new. The repository has no prose rules.

## Scripts and resources
- `skills/word-format/scripts/docx_to_html.py`: exports a .docx to inline-CSS HTML through Word. Not opened.
- `skills/word-format/scripts/render_and_paste.sh`: the paste pipeline. Not opened.
- `skills/word-format/SKILL.md` (first 90 of 187 lines, read): the model-facing prompt. It says that the best way to edit is to change only the text nodes of the exported HTML and leave every inline style in place, and it bans markdown syntax and invented font names inside HTML text. It also says why the HTML is pasted rather than imported: Word's HTML importer clamps line height and indents and handles font fallback differently.

## Leave behind
- The install needs macOS Automation and Accessibility permissions for the terminal host, and the script drives Word, Chrome, and System Events through AppleScript. The README asks the user to grant these. That is a broad grant to a terminal host, and we should not copy the approach.
- The user must not touch the mouse or keyboard for 5 to 7 seconds while the script runs. A fragile design, and it steals focus.
- Clipboard paste through a browser is a lossy path. The README admits that only character-level direct formatting passes through it.
- Count mismatch: the README says the model must follow 8 hard constraints, but the prompt block in SKILL.md lists 5. One of the two is out of date.
- Chinese-only: the README and the prompt are in Chinese. The points about inline styles, pt units, and centred tables are specific to Word's exporter and do not carry over.

## Red flags
None seen in the README. It does not ask the model to fetch or send anything. The permission grant described above is the one thing to know before running it, and it is the user's decision.

## Read
- README.md (all 141 lines)
- skills/word-format/SKILL.md, lines 1 to 90 only

Verdict: low
