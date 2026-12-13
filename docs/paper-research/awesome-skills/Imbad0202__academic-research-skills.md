# Imbad0202/academic-research-skills

URL: https://github.com/Imbad0202/academic-research-skills
Commit: 961215c
License: CC BY-NC 4.0 (NonCommercial). Copying text into this MIT plugin is ruled out. Ideas only.
Category: Skill Suites

## What it is

A large Claude Code research-to-publication pipeline (v3.24.6 in the README): paper writing, a simulated peer-review panel, literature search, and about 500 Python files, most of them checkers and state contracts. The writing layer is agent and reference files. The mechanical layer is scripts that verify citations, acronyms, claim provenance, and pipeline state.

## Worth borrowing

- Tortured-phrase screen on own drafts and cited titles and abstracts. A deterministic, offline matcher against a phrase list, with output limited to "phrase-list match requiring review." Zero matches say "absence is not a clean certification." Source: `scripts/tortured_phrase_screening.py` and `docs/design/2026-08-10-660-tortured-phrase-screening-spec.md`. We have no paper-mill screen. Cost: the runtime reads a named local snapshot, and the spec forbids redistributing phrase-list content, so we would author our own list.
- Protected hedges across compression. When a body claim says "may" or "suggests" and the abstract drops it, the abstract overclaims. Their fix marks hedges as protected through the abstract step. Our `paper_check.py` compares abstract numbers to the body, and it could compare hedge words the same way. Source: `shared/references/protected_hedging_phrases.md`. Script-detectable with a hedge lexicon.
- Acronym check per scope. Body, English abstract, and Chinese abstract each define their own acronyms. Three rules: undefined, defined after first use, defined twice. An allowlist covers DNA, DOI, and similar. Source: `scripts/check_acronyms.py`. Our academic register has no acronym rule. Fully script-detectable for Latin text. The Chinese rules matter only if we add a zh-TW academic register.
- Failure-mode checklist before submission. Seven modes, including a plausible bug, a result that exists only in prose, and methods that describe runs that did not happen. Two signals fit a script: effect sizes that land on exact round values, and error bars identical across conditions. Source: `academic-pipeline/references/ai_research_failure_modes.md`. Our `argument.md` requires numbers to trace to a script, but nothing checks these shapes.
- Four-state gate output: CLEAR, SUSPECTED, INSUFFICIENT EVIDENCE, NOT APPLICABLE, each with a block rule. Our `review` mode uses a status per finding, so this is a refinement. Source: the same failure-mode file.

## Anti-slop we are missing

- Tortured phrases, the paper-mill tell where a standard term is swapped for an odd synonym. Made-up pair: "pensive vehicle" for "car." Script-detectable with a curated list. Source: `scripts/tortured_phrase_screening.py`. Not in `ours.md`.
- Dropped hedges in an abstract. Made-up pair: body "may reduce error," abstract "reduces error." A script can flag a body hedge with no matching abstract hedge. Source: `protected_hedging_phrases.md`. Not in `ours.md`.
- Undefined or late-defined acronyms. Made-up example: "the RCT was run" with no earlier "randomized controlled trial (RCT)." Script-detectable for Latin text. Source: `scripts/check_acronyms.py`. Not in `ours.md`.

Nothing new in the rest of `writing_quality_check.md`. Its vocabulary, throat-clearing, meta-commentary, rule-of-three, mirror-structure, and synonym-cycling items already appear in `ours.md`, and its adjacent-statement item is already in `rabbit-papers`.

## Scripts and resources

- `scripts/tortured_phrase_screening.py`: hermetic phrase matcher with a fixed output vocabulary.
- `scripts/check_acronyms.py`: per-scope acronym definition check. Its docstring is a good spec for edge cases.

## Leave behind

- Size (more than 100,000 tokens of instructions per run) and simulated review panels that output scores. Our `review` mode already refuses a score.
- The heavy contract layer (JSON schemas, passport format). It fits their state machine and nothing we ship.
- The "Post-LLM-inflection preprint heuristic" in the signal file. I did not open its definition, so I cannot say what it measures. Its label suggests a claim about when text was written, which we should not ship without a validated basis.

## Red flags

None seen in the files read. Notes, not flags:

- File names show network clients for arXiv, OpenAlex, Crossref, Semantic Scholar, and a Chinese literature source. I did not open them, so I cannot confirm what they send. Check before running the pipeline on an unpublished manuscript.

## Read

- README.md (first 25 lines), LICENSE (head)
- academic-paper/references/writing_quality_check.md, writing_judgment_framework.md
- academic-paper/references/anti_leakage_protocol.md (first 30 lines)
- academic-pipeline/references/ai_research_failure_modes.md
- academic-pipeline/agents/integrity_verification_agent.md (search hits only)
- scripts/check_acronyms.py (docstring), tortured_phrase_screening.py (header)
- scripts/bibliographic_integrity_signals.py (search hits only)
- shared/references/protected_hedging_phrases.md (first 3,500 characters)
- docs/design/2026-08-10-660-tortured-phrase-screening-spec.md (first 2,500 characters)
- academic-paper-reviewer/references/statistical_reporting_standards.md (first 40 lines)

Not read: the other 1,150 files, including the other reviewer and pipeline agents, the evals, and the Chinese READMEs.

Verdict: high
