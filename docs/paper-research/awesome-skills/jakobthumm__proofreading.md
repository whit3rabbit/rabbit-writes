# jakobthumm/proofreading

URL: https://github.com/jakobthumm/proofreading
Commit: cf2f0d7
License: MIT (from the batch list)
Category: Writing Quality & De-AI

## What it is

A Claude Code skill that proofreads a LaTeX paper against six check groups: paper structure, math notation, statistics, figures and tables, grammar and style, and abbreviations. Each rule carries a severity (ERROR, WARN, INFO) and a label for how it can be checked (HARD for tool-checkable, MIX for both, VIBE for model reading only). It has a report mode and an interactive fix mode. The README says it reflects 44 rounds of advisor feedback, and it admits that Check 5 is subjective.

## Worth borrowing

- A per-rule label for how a rule can be checked: HARD (a script can decide), MIX (a script finds candidates, a model judges), VIBE (model only). This is the split the brief asks about. Our catalog uses P0 to P2 severity and [F] and [C] tags, so a third axis would need its own name. Source: SKILL.md header, README "Contribute" step 2.
- Abbreviation discipline in the body. Introduce each abbreviation once as "full term (ABBR)" even if the abstract did, never introduce it twice, do not write the full term again after that, use "an" before letter names that start with a vowel sound, and form plurals as "NNs" not "NN's". Most of this is a regex plus a letter-name table. Source: SKILL.md, Check 6 (6.2 to 6.6). Confirm that rabbit-papers does not already do it before adding.
- LaTeX hygiene a script can enforce: `\hline` inside tabular, booktabs rules without the package, vertical bars in column specs, raster figures (png, jpg) for line art, captions with no final period, and [b], [h], or [H] float placement. Source: SKILL.md, Check 4.3 to 4.7. figures-tables.md in rabbit-papers states the booktabs and vector preferences, but I did not check whether paper_check.py enforces them. Several of these are IEEE-specific, so they need the venue switch.
- Equation lint in .tex: `\eqref` instead of typed "eq. 3", unused equation labels, `*` for multiplication, `\mathbf` on Greek letters, `\hat{f(x)}` where the accent should sit on f, and words in math without \text. All regex-able. Source: SKILL.md, Check 2.7 and 2.10.
- Roadmap cross-check: the section roadmap paragraph must name only sections that exist as \section commands and must mention every top-level section. This is a script check against the LaTeX tree. Source: SKILL.md, Check 1.4. Our introduction.md describes roadmaps only loosely.

## Anti-slop we are missing

- Single words not in our tiers: "emerges", "pioneered", "harbor". Also "calculation" for "computation" in CS text, "computationally intensive" for "computationally expensive", and "use-case" as a noun. Regex-able. Source: SKILL.md, Check 5.5. Mostly the same class as our tier lists, so add them to the lexicon if the register agrees.
- Comparative claim with no number in the same sentence ("significantly outperforms the baseline" with no figure). Model reading, or a regex for a comparative word and no digit. Our claim ladder in argument.md covers the verb, not the missing number in the sentence. Source: SKILL.md, Check 5.6.
- Enumerations that span paragraphs: "First, ... Second, ..." with the items more than one paragraph apart. Model reading. Our transition checks (#56) are close but do not look at the distance. Source: SKILL.md, Check 5.12.
- Numbers repeated verbatim in the sentence right after a table. Diff-able: compare table cells with the following paragraph. Source: SKILL.md, Check 5.9.
- Plot-level visual checks: missing axis units, y-limits that differ across similar plots, color-only series, red-green pairs, legends over data, 3D or gradient chart junk. These need a model that reads the image. We have nothing like this. Source: SKILL.md, Check 4.9.

## Scripts and resources

- scripts/extract-pdf-annotations.py: lists PDF highlights, strikeouts, and reviewer comments with page numbers. Worth opening again if rebuttal work comes up, since it is the only piece that reads reviewer markup. Needs pymupdf.
- scripts/generate_report_pdf.py: pandoc wrapper for the report. Low value. See the bug below.

## Leave behind

- Much of Check 5 is one author's taste, graded as ERROR: the Oxford comma, a ban on first-person "I", a rule that "Note that" appears at most once per section, the possessive "'s" rule for things, and "which" clause classification left to a human. The README admits Check 5 is subjective. Our P0 to P2 scale should not inherit these grades.
- Venue conventions are baked in as defaults: IEEEtran caption conflicts, a siunitx requirement graded WARN, a ban on \hline, a four-part abstract order with a 150-word cap, and a required hypotheses list (H1, H2). The rabbit-papers guardrail 5 says the venue outranks the skill. This file has no venue switch.
- Check 1.3 raises an ERROR when the word "contribut" is missing from the introduction. A keyword check like that gives false failures on papers that comply.
- The HARD, MIX, and VIBE labels and the severities are asserted, with no measurement behind them. Our PROOF.md habit would ask for one.
- scripts/generate_report_pdf.py has a real bug. Line 14 contains the macro name `warnamb` followed by two Cyrillic letters (U+0435 and U+0440), which I confirmed by reading the code points. The dictionary holding that string is never used, so nothing breaks today. Copy it into a live path and the LaTeX fails. The --engine help also says the default is xelatex, while the code defaults to pdflatex.
- The README says "over 100 checks." I did not count them.

## Red flags

None seen. No injection text in the files read. No network calls in the two scripts. The PDF script calls pandoc on a local file.

## Read

- SKILL.md (full)
- README.md (full)
- scripts/extract-pdf-annotations.py (full)
- scripts/generate_report_pdf.py (full)

Not opened: templates/output_template.md, templates/report_latex.tex, requirements.txt, .gitignore, LICENSE.

Verdict: medium
