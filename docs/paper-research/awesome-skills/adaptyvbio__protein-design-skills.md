# adaptyvbio/protein-design-skills

URL: https://github.com/adaptyvbio/protein-design-skills
Commit: 59dd633
License: MIT
Category: Discipline-Specific Packs

## What it is

A marketplace of 24 Claude Code skills for computational protein design. It covers structure prediction, design tools (RFdiffusion, ProteinMPNN, BindCraft), QC scoring, and wet-lab validation, plus a pipeline that chains them. Its docs state that in-silico metrics are filters and not affinity predictors.

## Worth borrowing

- Treat a computed score as a filter, and say so where the score is reported. The QC reference says the in-silico metrics "are filters, not affinity predictors" and must be validated experimentally. Our `rabbit-papers` guardrail 2 covers claim strength in general, so the specific habit is new only for quantitative proxies: a ranking score should carry the same scope words as any other claim. Source: `skills/protein-design-workflow/references/qc-checklist.md`, "Metric limitations".
- Calibrate a composite score's weights against outcomes and state that the weights were fitted. The composite-scoring reference includes a step that updates weights after experimental feedback. If a paper uses a hand-weighted index, a reviewer check would ask whether the weights were chosen before the outcome data or after. Our `evaluation.md` has no line about composite indices. Source: `skills/protein-qc/references/composite-scoring.md`, "Integration with experimental feedback".

## Anti-slop we are missing

Nothing new in the sense of the pattern catalog. One structural defect is worth a checker rule for any paper: a table of predictive power numbers (ROC AUC values for each metric) with no citation for where the numbers came from. The reference presents these as settled and gives no source. A script can flag a numeric table with no citation in its caption. Only a model reading can decide whether the number is plausible.

## Scripts and resources

- `skills/protein-qc/references/composite-scoring.md`: the weighting rationale for each term. Worth a second look only if we ever discuss composite scores in a paper.

## Leave behind

- The composite weights (0.30, 0.20, 0.20, 0.15, 0.15) are given without a validation study. The file gives a rationale for each term, not evidence that the weights rank designs well.
- The AUC table (ipTM about 0.64, PAE about 0.65, ESM2 about 0.72) has no source in the file I read. Do not copy numbers like these into any paper without a citation.
- Domain thresholds (pLDDT above 0.85, ipTM above 0.50) stated as rules. They may be right for one tool and wrong for another. Not our concern, but the same caution applies to any threshold a paper quotes.

## Red flags

None seen. The repository's `curl` and `wget` lines fetch public structure files (RCSB, AlphaFold DB, a design-tool checkpoint) and a Foldseek search API from documentation examples. These are user-run commands in docs, not instructions aimed at an AI reader. I did not run any of them.

## Read

- `README.md`
- `skills/protein-design-workflow/references/qc-checklist.md` (first 3,000 characters plus the "Metric limitations" section)
- `docs/experimental-validation.md` (first 2,000 characters)
- `skills/protein-qc/references/composite-scoring.md` (first 1,500 characters, plus the search for sourcing and calibration terms)

Not opened: the 20 other skill folders, `CONTRIBUTING.md`, `CHANGELOG.md`, `plugin-manifest.json`.

Verdict: low
