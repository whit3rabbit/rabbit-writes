# daaf-contribution-community/daaf

URL: https://github.com/DAAF-Contribution-Community/daaf
Commit: 99ac264
License: GPL-3.0 (LICENSE file). The reference text in `agent_reference/AI_DISCLOSURE_REFERENCE.md` says LGPL-3.0-or-later, and a COPYING.LESSER file is present. The two disagree. Check before copying anything.
Category: Data Analysis & Statistics

## What it is

DAAF (Data Analyst Augmentation Framework) is a Claude Code harness for empirical data analysis. It has phased stages with human checkpoints, an orchestrator, subagents (report-writer, code-reviewer, data-verifier, citation-adjudicator, paper-reader), and a large skill library (data sources, econometrics, literature review). Its writing-relevant parts are the report-writer agent, the citation second check, the communication review checklist, and the AI-use disclosure reference. The repository is large (703 markdown files, about 120 MB with research logs). I read the files listed below and searched the rest by name only.

## Worth borrowing

- A second citation check that sees only the stored record. The adjudicator gets one bundle, no citing sentence, no summary, and returns SAME_WORK, DIFFERENT_WORK, or UNCERTAIN per dimension. UNCERTAIN is the default when the bundle cannot settle a value. It explicitly ignores what it remembers about a real paper, because a near-copy title exploits that memory. Our `--lookup` answers found or unknown and does not compare fields. A field-by-field comparison (title, first author, year, venue type) with UNCERTAIN as the fallback is the design to copy. Source: `.claude/agents/citation-adjudicator.md`, `.claude/skills/scholarly-search/references/citation-adjudication.md`.
- Record type traps. A famous book matched to a book review of it is a known failure. The rule is to check the record's type and venue together. Add a type check to `paper_check.py --lookup`. Source: the Record type paragraph in `citation-adjudication.md`.
- Every cited co-author is checked, not only the first. A wrong third author passes a first-author check. Our lookup checks the title only. Source: the Every cited author paragraph in `citation-adjudication.md`.
- Communication review pitfalls with names: Schrödinger's causal inference (the recommendation is stronger than the findings), over-caveating, under-caveating, numerical overload, and "missing the so what." Our claim-strength ladder covers the first. Over-caveating and numerical overload are not in our catalog. Source: `.claude/skills/science-communication/references/communication-review.md`.
- Report numbers trace to a source file, and a limitation must state its impact on the conclusion. Our verify guard checks numbers, but the "limitation must name an impact" rule is missing. Source: `.claude/agents/report-writer.md`, Honest Limitations and Statistics Accuracy.
- A tool is cited only when its output changed a result. The three-question test (did it produce a result, would another choice change findings, does the author deserve credit) is a usable rule for our reference list. Source: `agent_reference/CITATION_REFERENCE.md`, Citation Philosophy.

## Anti-slop we are missing

- A flat "the answer is yes" in a summary. The report-writer forces a sentence per finding that states the evidence. Our boilerplate and hedge checks do not require it. Judgment, partly scriptable: a finding sentence with no number, no source, and no hedge.
- Executive summary written last. A small process rule, but it stops the summary from outrunning the body. Process, not regex.

## Scripts and resources

- `.claude/agents/citation-adjudicator.md` and `.claude/skills/scholarly-search/references/citation-adjudication.md`: the rubric, the per-dimension allowed and not-allowed lists, and the combination rule. The lists are the reusable part.
- `.claude/skills/science-communication/references/communication-review.md`: a ten-point review checklist with pass criteria.
- `agent_reference/CITATION_REFERENCE.md`: the citation-philosophy questions and the parsimony rule.

## Leave behind

- The disclosure machinery: provider routes, env-variable probes, model-tier aliases, and GUIDE-LLM mapping. It is built for an analysis harness that calls models, and it does not fit a writing tool.
- The large tool-citation table. Most rows cite software we do not use.
- Self-citation. The framework cites itself as "Kim, B.H. (2026)" in its own templates and boilerplate. A harness that tells users how to cite it has an interest in being cited.

## Red flags

- No injection text found in the files I read. The adjudicator treats record fields as data and says so.
- The AI-disclosure reference tells the orchestrator to run `echo` on environment variables to detect the provider route. It says it checks credentials by length only. This is reasonable, but it means the harness reads the environment at disclosure time.
- The disclosure template fills some fields with fixed values ("always 'Human-in-the-loop' for Full Pipeline"). Those are claims written by default, not read from the run. The reference warns against this for routes, but not for the oversight line.
- License mismatch between the LICENSE file (GPL-3.0) and the citation text (LGPL-3.0-or-later). Ask the maintainers before reusing text.
- Dates such as "observed 2026-11-02" in agent files are not checkable from here.

## Read

- `agent_reference/AI_DISCLOSURE_REFERENCE.md` (whole file)
- `agent_reference/CITATION_REFERENCE.md` (whole file)
- `.claude/agents/citation-adjudicator.md`
- `.claude/skills/scholarly-search/references/citation-adjudication.md`
- `.claude/skills/science-communication/references/communication-review.md`
- `.claude/agents/report-writer.md`

Not read: the other agents, the 100-plus skills, `research/` (logs and reports), `benchmarks/`, `user_reference/`, `CLAUDE.md` (41 KB), tests.

Verdict: medium
