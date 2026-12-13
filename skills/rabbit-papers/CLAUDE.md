# rabbit-papers

Skill for planning, drafting, auditing, revising, and reviewing research papers in LaTeX or Markdown.

## Commands

```bash
# Check a paper (main file, includes are followed)
python3 skills/rabbit-papers/scripts/paper_check.py main.tex

# Add arXiv's TeX submission rules
python3 skills/rabbit-papers/scripts/paper_check.py main.tex --arxiv

# Start a paper from a form's slots (never overwrites)
python3 skills/rabbit-papers/scripts/new_paper.py drafts/name --form research-paper --format tex

# Guard a revision against the version before it
python3 skills/rabbit-papers/scripts/paper_check.py main.tex --against old/main.tex

# Check that quotes appear in the source they claim to quote
python3 skills/rabbit-papers/scripts/quote_check.py source.txt --quotes quotes.txt

# Run the skill test suite
python3 skills/rabbit-papers/tests/run.py
```

## Structure

- `SKILL.md`: five modes (`plan`, `draft`, `audit`, `revise`, `review`), guardrails, and the checker.
- `scripts/paper_check.py`: the `paper-*` findings plus the engine at register `academic`, one suppression pass per file.
- `scripts/bib.py`: BibTeX parsing and entry defects.
- `scripts/lookup.py`: the only network code in this skill, reached through `--lookup`.
- `scripts/quote_check.py`: whether each quote is in an extracted source text. No network.
- `scripts/arxiv_rules.py`: the `paper-arxiv-*` checks, imported by `paper_check.py --arxiv` only.
- `scripts/new_paper.py`: a skeleton whose sections are read from a form file's `## Slots`.
- `scripts/_bootstrap.py`: engine lookup, copied from `rabbit-agents-md`.
- `references/`: `argument.md`, one file per section, `figures-tables.md`, `review.md` (handed to a fresh subagent), `packs/` for field conventions, and `venues/` for one venue's dated submission rules.

## One home per fact

- What slots a paper, abstract, review, or thesis chapter has: `rabbit-writes/references/forms/`. Section files here say how to fill them and never restate the list.
- Citation formats: `rabbit-writes/references/citations/`.
- Reading LaTeX, including what counts as concealed text: `rwlib/latex_text.py` in the engine, so `scan.py` and this checker cannot disagree.

## Gotchas

- **Calibration, on the 19-paper academic corpus** (`docs/academic-corpus/`, no methods sections and no tables): `paper-abstract-number` 18 hits in 7 papers, `paper-claim-significant` 9 in 5, `paper-claim-novelty` 2 in 2, `paper-claim-strength` 2 in 2. Bare "significant" was in 17 of 19, which is why the rule asks for a result word after it. The abstract number is high partly because the corpus lacks the sections that state those figures. Remeasure before raising any of these above its priority.
- **The four arithmetic and leftover rules, on the same corpus:** `paper-p-value` 1 hit in 1 paper, a real `p = 0.000` in `journal-pone-0355724`. `paper-ci-estimate` parsed 73 intervals and flagged none, and `paper-ci-null` paired 20 of them with a p value and flagged none. `paper-duplicate-paragraph` and `paper-todo-marker` 0. `TK` is left out of the marker list because it is a gene symbol, and the corpus has too little genetics to show that. `test_mechanics.py` holds a corpus-form decoy for each guard in `CI_RX`, and each one fails when its guard is removed.
- **The corpus is published text, so it cannot show manuscript-only forms.** Review found five false P1s it never could: `P = 5.2 × 10^-8` read as 5.2 (genetics), `dropout p = 0.0` (ML settings), a year before an interval read as its estimate, a bare `XXX` that redacts a name in a double-blind draft, and "Word count: 2998" on a title page. Each has a decoy in `test_review_fixes_stay_quiet_where_the_text_is_right`. A new rule needs a decoy from a submission-stage form, not only from the corpus.
- **The P2 mechanics, on the same corpus:** `paper-process-residue`, `paper-float-position`, and `paper-abstract-no-result` 0. The no-result rule first hit a scoping review whose findings are passive ("were identified"), and a comparison ("longer than guidance") in a test, so `RESULT_RX` carries passive and comparative forms. "as an AI" left the residue list after a hit in a human README. The acronym rules give 6 findings in 3 papers, each a real body use before the body defines it, or a second definition. The abstract is masked out because it defines its own acronyms. `paper-abstract-hedge` gives 0 at `HEDGE_PAIR_OVERLAP` 0.5. At 0.4 it paired a merged two-clause abstract sentence with one clause in the body. `paper-table-number` is uncalibrated: the corpus has no tables.
- **`tests/test_seeded.py` plants each defect alone in `journal-pone-0351822`** and requires exactly that id and nothing else, then plants the decoys together and requires silence. Neutering `check_table_numbers` fails it. It measures the checker only, never the review pass, and passes with a note when `docs/` is absent, as in the skill zip.
- **`retracted` comes from a second Crossref request**, `filter=updates:{DOI}`, spaced at `QUERY_GAP`. Only an `update-to` that names the cited DOI counts, and a withdrawal or removal counts the same as a retraction (`RETRACTING`). A near title match is never asked about, because it may be a different work. The same holds for a published version: arXiv's `arxiv:doi` or `arxiv:journal_ref`, or Crossref's `relation.is-preprint-of`, is reported only on a `found` record (by DOI, arXiv id, or exact title). A near match always differs, so it is a `mismatch` and says nothing about versions. A title search asks Crossref for `relation` in `SELECT`, or a title match could never carry one. Authors compare as a family-name list. An entry ending in "and others" is checked only up to that point.
- **`paper-against-meaning` counts words through `rwlib/drift.py`**, the same lists the model rewrite gate and `verify.py` use. It stays P1: an author may have changed the claim on purpose.
- **P0 is reserved for mechanical facts**: an undefined key or label, a missing file, the gap marker this skill writes, and the engine's safety band. No claim-word finding is ever above P2.
- **Includes and declared `.bib` files stay inside the main file's directory.** `--bib` is the user's own choice and is not confined.
- **arXiv's rules were read on 2026-12-13, from the current system.** In April 2025 arXiv replaced AutoTeX and began running BibTeX and biblatex itself. Context7 still serves the legacy page saying it never runs BibTeX, so a `.bbl` is not required and the checker only flags one named after another file. Re-read the pages linked in `references/venues/arxiv.md` before changing a rule. The rules have no corpus to calibrate on: the academic corpus is extracted text with no LaTeX sources. `test_arxiv.py` breaks one thing per case in a paper arXiv would take, and requires exactly that id.
- **`new_paper.py` reads the form file, never a list of its own.** The bundle carries the forms under `references/forms/` beside this skill, and the repo keeps them in `rabbit-writes`, so `forms_dir` tries both. A slot whose text says "Governed by the venue" becomes an unnumbered section with a gap marker. `test_new_paper.py` requires a fresh skeleton to report nothing but its own gap markers, under `--arxiv` too.
- **A new field pack is a new file** under `references/packs/`, with a line in `SKILL.md`. Nothing parses it.
- The Script CLI section in `SKILL.md` restates the argparse definitions by hand. Keep it, the Commands block here, and `add_argument` calls in step.
