# Venue: arXiv

Read from arXiv's help pages on 13 December 2026. arXiv changes its rules, and in April 2025 it replaced the build system entirely. Before a submission, open the pages below and check that nothing here has moved since, because a rule that changed under an author fails at upload time. The pages win.

- [Submit TeX/LaTeX](https://info.arxiv.org/help/submit_tex.html): processors, figures, bibliography, generated files
- [Submission overview](https://info.arxiv.org/help/submit/index.html): file names and figure formats
- [Common mistakes](https://info.arxiv.org/help/faq/mistakes.html): absolute paths, `\include` from a subdirectory
- [Metadata fields](https://info.arxiv.org/help/prep.html): title, authors, abstract, comments
- [Oversized submissions](https://info.arxiv.org/help/sizes.html): figure size

## What the checker covers

`paper_check.py main.tex --arxiv` adds the `paper-arxiv-*` findings. They read the source and the files beside it, and nothing leaves the machine.

| Priority | Finding | Rule |
|---|---|---|
| P0 | `paper-arxiv-path` | A path that is absolute, leaves the directory, is hidden, or holds a character outside letters, digits, and `_ + - . , =` |
| P0 | `paper-arxiv-case` | A file found only with other capitals. arXiv's file names are case-sensitive and a Mac's usually are not |
| P0 | `paper-arxiv-figure-missing` | An `\includegraphics` target that is not there. arXiv refuses a paper with figures left out |
| P0 | `paper-arxiv-figure-format` | PostScript mixed with PDF-mode figures, or a format neither mode reads. P1 for an `-eps-converted-to` file |
| P0 | `paper-arxiv-prebuilt` | `\printindex`, a glossary, or a nomenclature with no `.ind`, `.gls`, or `.nls` named after the main file |
| P0 or P1 | `paper-arxiv-package` | `psfig` (P0), and `minted`, `xr`, or `xr-hyper` (P1) |
| P1 | `paper-arxiv-bbl` | A `.bbl` named after another file, which arXiv ignores |
| P1 | `paper-arxiv-include-subdir` | `\include{dir/file}`, which the FAQ says fails |
| P1 | `paper-arxiv-abstract-length` | An abstract over 1,920 characters, which the metadata form refuses |
| P2 | `paper-arxiv-today` | `\today` in `\date`, or `\maketitle` with no `\date`. The printed date moves when arXiv rebuilds |
| P2 | `paper-arxiv-spacing` | Referee mode or double spacing |
| P2 | `paper-arxiv-pdfoutput` | `\pdfoutput` set by hand |
| P2 | `paper-arxiv-href` | `\#` inside `\href` |
| P2 | `paper-arxiv-comments` | Comments, which arXiv publishes with the source |
| P2 | `paper-arxiv-leftover`, `paper-arxiv-unused-figure` | Build output and figure files nothing includes |

A `.bbl` is optional now. arXiv runs BibTeX, or biblatex's own backend, when no `.bbl` named after the main file is present. Ship one only for a processor arXiv does not run, such as `bibtex8`, and then it must come from the same biblatex version arXiv uses.

## What only the author can check

- **The built PDF:** arXiv shows a preview before the submission completes. Read it page by page: figures, references, and the date.
- **The processor:** arXiv offers `pdflatex`, `latex`, `xelatex`, and plain TeX, and guesses from the source. Pick the one your own build uses.
- **The metadata form:** the title and abstract are typed into it, not read from the PDF. Expand macros, drop `~` and `\,`, and leave out the word "Abstract". List every author as "Firstname Lastname", with no "et al." and no honorifics. A generative AI tool is never an author.
- **The comments field:** pages and figures, and "submitted to" if it applies. This field is frozen with the version.
- **License and category:** both are chosen at submission. Read arXiv's [license](https://info.arxiv.org/help/license/index.html) and [endorsement](https://info.arxiv.org/help/endorsement.html) pages first. This file did not check them.
- **Figure size:** since February 2026 arXiv warns on any image over 34 megapixels. The checker does not read pixels.

## Before uploading

1. Build from a clean copy of the directory with the same processor arXiv will use.
2. Run `paper_check.py main.tex --arxiv --check` and clear every P0.
3. Strip comments with a cleaner such as `arxiv_latex_cleaner`, then build the cleaned copy again. A cleaner can break a build.
4. Upload the cleaned copy, not the working directory.
