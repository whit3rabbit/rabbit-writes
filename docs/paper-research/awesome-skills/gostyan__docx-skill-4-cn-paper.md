# gostyan/docx-skill-4-cn-paper

URL: https://github.com/gostyan/docx-skill-4-cn-paper
Commit: e3b2f7e
License: MIT (LICENSE.txt)
Category: Submission, Formatting & Conversion

## What it is

A Chinese-thesis Word skill, `docx-editor-cn`, built on the Anthropic docx skill. It creates or edits `.docx` files with Chinese academic formatting (three-line tables, auto-numbered headings, GB/T 7714 reference style), converts Markdown and LaTeX formulas to Word, and handles tracked changes and comments through XML and LibreOffice.

## Worth borrowing

- **Revise as tracked changes, not silent edits.** The XML rules say to mark only the changed tokens (`<w:del>` on "30", `<w:ins>` on "60") and never to rewrite another author's revision. Restoring someone else's deletion means adding an insertion after it, and rejecting their insertion means nesting a deletion inside it (`docx-editor-cn/SKILL.md`, "Tracked Changes"). Our `revise` mode edits in place and checks with `paper_check.py --against`. A reviewer working in Word would rather see the change than a diff. The idea is worth taking for a `.docx` input, which we do not support. For `.tex` it would be a diff, which we already have.
- **Strip manual numbers from converted input.** Markdown headings like "一、" and "1.1 " and captions like "图 3-1" are removed before Word numbering is applied, so the numbers are generated once and not typed twice (`SKILL.md`, "Markdown Number Stripping"). Our engine does not handle typed-in numbers in a source. Low value, but the same concern appears in LaTeX source that has `\section{1.1 ...}` by hand.
- **Caption numbers via SEQ fields.** Figure and table numbers are Word SEQ fields that reset per chapter (`SKILL.md`, "Caption Auto-Numbering"). Our `figures-tables.md` asks that each figure be referenced. It does not ask that numbers be generated. Nothing new for LaTeX, which already does this.

## Anti-slop we are missing

Nothing new. The repository has no prose guidance. Its example `example/markdown论文/测试论文.md` is a sample thesis, not a style reference. I did not read it.

## Scripts and resources

- `docx-editor-cn/SKILL.md`, "Tracked Changes" (around lines 557-622): the exact XML for insertion, deletion, paragraph-mark deletion, and nested rejection. Worth reopening if we ever handle `.docx` revisions.
- `docx-editor-cn/scripts/accept_changes.py`: accepts all tracked changes through LibreOffice. Read the warnings below before using it.
- `docx-editor-cn/scripts/comment.py`: adds Word comments and replies. Not opened beyond the imports.

## Leave behind

- **A timeout is reported as success.** In `accept_changes.py`, a `subprocess.TimeoutExpired` returns the message "Successfully accepted all tracked changes" (lines 76-80). The LibreOffice call may not have finished. That is a false verification. A check that did not finish should be reported as unknown, never as passed.
- **Accepting everything.** The tool accepts all tracked changes, including other authors' insertions and deletions. For a co-authored thesis that silently merges a supervisor's edits. Rejecting by author would be the safe default.
- **Writes into the LibreOffice profile.** `_setup_libreoffice_macro` installs a StarBasic macro file (`Module1.xba`) into the user's LibreOffice profile directory, and does so without asking. This is a persistent change to a program the user did not ask to modify.
- **GB/T 7714-2015 in a table.** The "common format templates" are a short table with no edge cases, the same limit as `zechang-xiong/chinese-reference-formatter-skill`. The table is not a conformance claim and should not be cited as one.
- **Scope.** Word creation, numbering, and LaTeX-to-OMML formulas are format engineering. Not part of our plugin's job.
- **Chinese-only versus carries over.** Carries over: the tracked-change rules and the timeout point. Chinese-only: the GB/T 7714 templates, the 一、二、三 heading convention, and the 三线表 table style.

## Red flags

- The macro install in `accept_changes.py` runs `soffice` with a profile path and writes a file into the user's LibreOffice macro directory. Documented in code, not in the README. This is the main concern.
- `formula.py` calls `pandoc` as a subprocess to turn LaTeX into MathML. The user is told to install pandoc. No network call.
- No network calls found in `docx-editor-cn/scripts/` other than XML namespace strings. No injection text seen in the README or SKILL.md.

## Read

- `README.md` (lines 1-120)
- `docx-editor-cn/SKILL.md` (headings, and lines 282-311, 391-421, 557-622)
- `docx-editor-cn/scripts/accept_changes.py` (lines 60-110)
- Grepped across `docx-editor-cn/scripts/` for network and subprocess calls

Not opened: the rest of `README.md`, `docx-editor-cn/README.md`, `example/`, the validators, and most scripts.

Verdict: low
