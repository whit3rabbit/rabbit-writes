# ndpvt-web/latex-document-skill

URL: https://github.com/ndpvt-web/latex-document-skill
Commit: a10a340
License: none (no license file)
Category: Submission, Formatting & Conversion

## What it is
A broad LaTeX skill that creates, compiles, and converts documents of almost any kind: resumes, theses, posters, cheat sheets, forms, mail merge, latexdiff, and PDF-to-LaTeX. It ships about 34 markdown files, many templates, and a compile script that wraps pdflatex, xelatex, and lualatex. Most of it is document production, not writing.

## Worth borrowing
- A compile-clean silent failure class. The skill warns that `<` and `>` in LaTeX text mode compile without error and print inverted question marks in the PDF. Source: SKILL.md, "Escaping Special Characters". Our `paper_check.py` checks undefined references and hidden text, but it does not flag a character that compiles and renders wrong. A small check on `.tex` text spans would fit `rabbit-papers`, since `skills/rabbit-writes/scripts/rwlib/latex_text.py` is already in progress and would be the place for it.
- A package-dependency table that maps each command to the package it needs and the exact error it gives without it (`\rowcolor` needs colortbl, `[H]` needs float). Source: SKILL.md, "Package Dependency Errors". Useful as a fixture list for our LaTeX test suite (`skills/rabbit-writes/tests/test_latex.py`), since each row is a failing case.
- A "compile in nonstop mode, then read the log" choice, so a first pass that only warns still yields a PDF. Source: SKILL.md, "Compilation Environment". Reasonable, but it is a build-tool choice and not one we need.

## Anti-slop we are missing
Nothing new. The repository has no prose-quality rules. The long-form anti-pattern file is referenced (`references/long-form-best-practices.md`) and I did not open it, so I cannot say what it contains.

## Scripts and resources
- `scripts/compile_latex.sh`: multi-pass and engine auto-detection. Not opened. Worth a read only if we ever build a LaTeX compile step.
- `.chktexrc`: a suppression list for chktex lint. Not opened in full.

## Leave behind
- The compile script auto-installs TeX Live, poppler, and other system packages if they are missing. SKILL.md says so. A skill that installs system software from a prompt is a larger action than this plugin takes, and it should not be copied.
- The skill's trigger description lists 51 use cases. It will fire on almost any document request. Our skill descriptions are narrower on purpose.
- Some features depend on other skills (`generate-image`) and on remote services. Those dependencies are not in this repository.
- The claim "empirically optimized scaling" (1 to 10 pages single agent, 21 plus batch-7 pipeline) has no data in the files I read. Treat it as the author's assertion.

## Red flags
None seen in SKILL.md. It calls an external image generator (`generate-image`) and Mermaid and Pandoc, which is normal for the task. It does not ask the model to fetch URLs or send data. README.md (770 lines) was not opened, so I cannot speak to it.

## Read
- SKILL.md (all 416 lines)
- Repository file listing only for the other 33 markdown files

Verdict: low
