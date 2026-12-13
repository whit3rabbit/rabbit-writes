# mattartzanthro/ai-anthropology-toolkit

URL: https://github.com/mattartzanthro/ai-anthropology-toolkit
Commit: 0972985
License: PolyForm Noncommercial 1.0.0 (non-commercial only, so nothing is copied)
Category: Discipline-Specific Packs

## What it is
A plugin and MCP server for anthropology and qualitative research: about 33 skills for planning, drafting, reviewing, anonymizing, and proof-checking journal articles, plus coding, consent, and grant work. Its writing skills are the part relevant to us. Each skill states what it will not do, and the placeholder rule and the comparison rule run as mechanical steps.

## Worth borrowing
- Anonymity pass for double-blind review. `review-anonymization` makes two copies, a master and an uploaded copy, and substitutes placeholders without rewriting a sentence. Restoring the names is the same operation in reverse. It also lists leaks a placeholder cannot fix: role descriptors, repository handles, acknowledgments, grant and protocol numbers, and file metadata. It ends with a search of the finished copy. Why: `rabbit-papers` has no anonymity check, and `packs/cs-ml.md` says the checker does not look for self-citation or name leaks. Check `ours.md` and `paper_check.py` first. A finding class that reads the title page and `.bib` for author names, and fails on the leak list, would be the first step. Source: `skills/review-anonymization/SKILL.md`, `references/placeholder-method.md`.
- Proof-stage comparison, word for word. `proof-review` compares a typeset proof against the submitted source, with normalization rules that drop ligature, hyphenation, and quote-style changes so that only real differences are reported. It also says to read the PDF annotation layer separately, because struck text in the annotations can look like printed text, and it warns that an incrementally re-saved PDF can carry a stale annotation set. Why: `rabbit-papers` checks only source. A proof is where a citation year can change without anyone noticing. Source: `skills/proof-review/SKILL.md`, `references/comparison-method.md`. Expensive, so a later release, not now.
- Cost-of-cut note when compressing an abstract. `abstract-writing` says a cut to a word limit should report what the cut costs. Why: `rabbit-papers` guardrail 3 keeps limitations, but nothing asks the author to see what a band cut removed. Overlap with `forms/abstract.md` is partial, so treat this as a small addition.
- Promise check for the abstract, beyond numbers. Each promise the abstract makes must map to a section that keeps it. Why: `paper-abstract-number` covers numbers only. `argument.md` already has a claim map, so this is a reminder to run that map against the abstract, not a new tool.

## Anti-slop we are missing
- Nothing new in pattern terms. The failure-mode tables in `research-writing` (topic description with no argument, annotated-bibliography literature reviews, chronological findings) are the same ideas as our `forms/` and `argument.md` tells. The chronological-findings row is the one I could not find in `rabbit-papers/references/evaluation.md`, and it is a structure problem, not a phrase.

## Scripts and resources
- `skills/review-anonymization/references/placeholder-method.md`: substitute, do not rewrite. It covers the master and copy, and the restoration map. Read in part.
- `skills/proof-review/references/comparison-method.md`: the three reads and the annotation-layer warning. Read in part.
- `formal/README.md`: Lean and TLA+ models of the job store. Only a pointer for us, see below.

## Leave behind
- Lean and TLA+ proofs of a job store. Correct for that server, far too heavy for a prose plugin.
- Its quality bar is written for anthropology ("if output could appear unchanged in a generic social science textbook, it fails"). Good principle, wrong discipline for us.
- Heavy routing between about 33 skills and a Friction by Design tier system. Our plugin has six skills and a simpler route.
- Tests run through a live `claude` CLI. Useful as an idea (run each scenario with and without the skill), but it needs a model to run.

## Red flags
None seen. A scan of 436 text, code, and config files found API-key and system-prompt mentions only in code, tests, and docs. Those describe key handling and test harnesses, not instructions aimed at a model. The notebook path is documented as sending data to a model API, which is expected for an LLM tool but should be stated to users with consent data.

## Read
- `README.md` (first ~1200 characters)
- `skills/DESIGN.md` (first ~2400 characters)
- `skills/research-writing/SKILL.md` (opening and the failure-mode table)
- `skills/proof-review/SKILL.md` (opening)
- `skills/proof-review/references/comparison-method.md` (first ~2400 characters)
- `skills/academic-review/SKILL.md` (opening)
- `skills/abstract-writing/SKILL.md` (opening)
- `skills/review-anonymization/SKILL.md` (opening)
- `skills/review-anonymization/references/placeholder-method.md` (first ~2400 characters)
- `agents/writing-advisor.md` (first ~2400 characters)
- `formal/README.md` (first ~2400 characters)
- Regex scan of all `.md`, `.py`, `.sh`, `.json`, `.toml`, `.yml` files for injection-like wording

Verdict: medium
