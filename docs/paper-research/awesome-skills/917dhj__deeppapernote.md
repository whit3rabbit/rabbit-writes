# 917dhj/deeppapernote

URL: https://github.com/917dhj/deeppapernote
Commit: 8c20006
License: MIT License, Copyright (c) 2026 dingdingcar
Category: Reading, Summarization & Q&A

## What it is

A Claude Code skill that writes one deep-reading note per paper into an Obsidian vault. It runs a gated pipeline: acquire the PDF, extract raw sections, plan the note, lint grounding, draft, lint the style, run two reviews, then save. Chinese-first, with an English profile. Roughly 250 files, most of them tests and eval cassettes.

## Worth borrowing

- Core questions per paper type, each answered in one of four states: `answered`, `not_reported_stated` (the note says the paper does not report it), `missing`, or `misframed` (the answer contradicts the paper, invents a result, or treats an unreported item as a fault). Our `rabbit-reads` fixes one doc template per book type (concept, practices, anti-patterns, tests) and has no per-type question list and no "not reported" state. Source: `evals/note-quality-rubric.md`, "Core Questions", and `skills/deeppapernote/references/note-quality.md`.
- The paper-type table sets what a complete note covers: method, system, theory, position, benchmark, survey, qualitative, and others, each with its own core question. Our `research-paper.md` form has one shape for every paper. Source: `evals/note-quality-rubric.md`, "Paper Type".
- A plan before the draft. The agent writes a short JSON plan (storyline, must-cover items, key numbers, claims with the evidence for each, and what each claim does not prove) before any prose. The plan is checked by a linter before drafting. Our `rabbit-papers` plan mode outlines first, but it has no machine-checked plan. Source: `references/evidence-first.md`, "Explicit Note Plan".
- Bind each lint result to the exact bytes it checked. Every lint artifact stores a hash of the note or plan, and any edit after lint makes the result stale. The `rabbit-papers` checker described in `ours.md` does not bind its output to a file hash. Source: `skills/deeppapernote/SKILL.md`, "Workflow", and the paragraph after the step list about `note_plan_sha256`.
- Reporting phrases that claim only what happened. "Draft written" is not "passed lint", and "passed lint" is not "saved". Source: `skills/deeppapernote/SKILL.md`, "Reporting".

## Anti-slop we are missing

- Generic limitations such as "future work can use more data" are a named failure in the note-quality checks. Our `discussion.md` says a limitation list that threatens nothing reads as evasion, but it does not name the generic form. Source: `references/note-quality.md`, "Bad signs". Only a model reading can judge this.
- Takeaways that would fit any paper. Our portability test in `ours.md` already covers this.

## Scripts and resources

- `evals/note-quality-rubric.md`: a blind pairwise rubric. The evaluator never learns which note is the baseline, and it may not patch either note. Worth reading before we build any `rabbit-rewrites` comparison.
- `skills/deeppapernote/references/evidence-first.md`: the source bundle and plan shape.
- `skills/deeppapernote/scripts/lint_note.py`, `lint_grounding.py`: not opened. The pipeline depends on them.

## Leave behind

- The pipeline has eleven numbered steps with sub-gates, a Zotero client, an Obsidian vault writer, and external metadata calls (Semantic Scholar, OpenAlex, publisher PDFs). Too heavy for us. The reporting rules are the part worth keeping.
- Chinese-only style gates (no English clauses in `zh-CN` prose). They fit this repository's audience, not ours.
- Heavy reliance on eval cassettes and expectation files. We would need our own corpus first.

## Red flags

None seen in the files I opened. The network calls (Zotero local API, Semantic Scholar, OpenAlex, publisher PDF sources) are part of the stated design, not hidden. The skill writes to `~/.deeppapernote/` and to a user's Obsidian vault.

## Read

- `skills/deeppapernote/SKILL.md` (first 120 lines, which reaches the Reporting section)
- `skills/deeppapernote/references/note-quality.md` (first 110 lines)
- `skills/deeppapernote/references/evidence-first.md` (first 90 lines)
- `evals/note-quality-rubric.md` (first 110 lines)

Not opened: `README.md`, `CLAUDE.md`, `AGENTS.md`, the paper-type reference, the scripts, the tests, the eval cassettes and expectation files.

Verdict: high

Best single idea: a per-paper-type core question list with a four-way status, `not_reported_stated` included, for `rabbit-reads` output.
