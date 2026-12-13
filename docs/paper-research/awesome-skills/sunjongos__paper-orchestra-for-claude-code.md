# sunjongos/paper-orchestra-for-claude-code

URL: https://github.com/sunjongos/paper-orchestra-for-claude-code
Commit: dfe4cf2
License: none (no license file in the repository)
Category: Academic Writing & Drafting

## What it is

A single large `SKILL.md` (about 1,400 lines, mostly Korean) that asks Claude Code to run twelve named agent roles for an SCI-style paper: brainstorming, venue analysis, novelty search, story arc, plotting, citations, writing, statistics checks, adversarial review, translation, and submission checks. It has four human checkpoints. The `test_run/` folder holds output from one generated paper.

## Worth borrowing

- A statistics checklist for uncertainty labels. The Stats Sentinel role (`SKILL.md`, the A08 section) checks whether standard deviation and standard error are labeled, whether a confidence interval or p-value is reported, and whether a comparison has matched parameter counts and seeds. Our `evaluation.md` asks for uncertainty, and `figures-tables.md` says to say which spread or interval a plot shows. Nothing checks either. A script can flag a "±" with no SD or SE label in the same table or caption, and a results section with no interval or test. This is the best idea in the repo for us.
- Section-scoped structure rules. The A07 writing rules say no labels in the abstract, no bullet lists in Results or Discussion, and bullets only for contributions in the introduction. Our register checks flag excess structure in general (pattern 53) but do not scope it by section. A section-aware check would be cheap.
- Parameter and compute parity as a fairness line. The A08 checklist asks whether baselines get the same conditions, and whether parameter counts or FLOPs can be compared. Our `evaluation.md` asks for equal tuning budgets, but has no line for compute or parameter count.

## Anti-slop we are missing

Nothing new in the vocabulary sense. The repo has no word lists and no pattern rules. Its section-scoped structure rules, listed above, are the one candidate, and a script can match bullet lines by section heading.

## Scripts and resources

- No scripts are shipped. The skill calls curl against the Semantic Scholar, OpenAlex, and Crossref APIs with the paper's keywords.
- `test_run/logs/stats_report.md`: an example stats report. Not opened.
- `test_run/logs/adversarial_review.md`: an example review. Not opened.

## Leave behind

- The benchmark table in the README ranks other systems with check marks and no source. That is marketing, not evidence.
- The README says "zero hallucinated citations." The skill has no check that could prove it. Our guardrail 1 and `paper_check.py` are narrower and honest about what they check.
- Persona review scores (1 to 10, weighted) and an acceptance prediction with a percentage. Our `review.md` forbids scores and accept or reject verdicts, and that is the better rule here. A percentage like this has no basis.
- Three reviewers with fixed weights in one pass is theater. A single careful pass that says it shares the model's blind spots is more honest.
- The skill sends paper keywords to three public APIs with no opt-in step. Our `--lookup` sends only a DOI, arXiv identifier, or title, and only on request.
- No license file. We could not copy from it even if we wanted to.

## Red flags

- Marketing claims with no evidence: "exceeds Google," "zero hallucinated citations," "free," and a ranking of rival systems.
- Fixed acceptance-probability output, which invites the reader to trust a number nothing produced.
- Network calls to three public APIs, sent from the skill's own curl commands.
- No injected instructions, and no text aimed at an AI reader, in the files I read.

## Read

- README.md (first 120 lines)
- SKILL.md: headings (all), the A07, A08, and A10 sections, the transparency declaration block
- SKILL.md search for risk terms (curl, http, hallucinated, AI disclosure)
- test_run/logs/: file list only

Not read: the test-run logs and generated paper sources, and most of SKILL.md's Korean prose outside the sections named above.

Verdict: low
