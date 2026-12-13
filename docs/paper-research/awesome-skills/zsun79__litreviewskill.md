# zsun79/litreviewskill

URL: https://github.com/zsun79/litreviewskill
Commit: a53cd41
License: none (no license file)
Category: Literature Search & Discovery

Nothing from this repository may be copied. With no license, default copyright applies.

## What it is

One skill, `write-literature-review`, for an iterative review workflow: draft up to ten keywords, build a seed set from OpenAlex, expand by backward and forward citations, screen by title and abstract until no new papers appear, rank, read up to thirty full texts, build a concept graph, and write a review grounded only in the final included references. A Python script (`lit_review_pipeline.py`) runs the search, expansion, dedup, and ranking steps. The writing reference is a section template with a short rule list.

## Worth borrowing

- Saturation as a stopping rule. The workflow repeats expansion and screening until a round adds no new relevant papers, and it logs the count at each round. Source: `skills/write-literature-review/references/workflow.md`. Our tools do not search, so this matters only if `rabbit-papers` ever grows a search step. Write the rule down in the plan mode of `rabbit-papers` as a question to the author.
- Write-up gate: every cited paper must be in the final included list. Source: `skills/write-literature-review/references/review_writing.md`, "Final Checks". Our `paper_check.py` checks that each citation key resolves in the `.bib` file, but nothing checks that a cited paper was in the reviewed set. For a systematic review that is a real gap. It is a P1 check at most, because only the author knows the included set. Possible to add as a `--included <file>` option.
- Do not treat citation counts as quality. Source: `review_writing.md`, "Drafting Instructions". Our rules already say claim strength follows evidence, but no rule names citation counts. A one-line addition to the `rabbit-papers` review pass would cover it.

## Anti-slop we are missing

Nothing new that a script can catch cleanly. One candidate, with a note on its weakness:

- Citation-count praise as evidence. A sentence such as "a widely cited study shows" or "highly cited work finds" uses citation count as the reason to believe a claim. Detectable by a regex on "highly cited", "widely cited", "well cited", and "most cited" in a sentence with a claim verb. A model reading is better, because the regex will catch the phrase but not the reasoning. Source: `review_writing.md`, "Drafting Instructions" (the rule against it). This is a candidate for the `vague-attribution` family, not a new pattern.

## Scripts and resources

- `skills/write-literature-review/references/review_writing.md`: the section template and the final-checks list. Short and worth reopening for `rabbit-papers` review mode.
- `skills/write-literature-review/references/workflow_logging.md`: a per-step audit log with required fields (action, inputs, outputs, counts, next decision). Our `rabbit-papers` has no run log. Worth reopening if we add a multi-step plan mode.
- `skills/write-literature-review/scripts/lit_review_pipeline.py`: the search and expansion client. Read only the headers. It uses `urllib` with no third-party packages, which matches our floor. It was not run.

## Leave behind

- The review template is a generic nine-section outline (introduction, background, framework, review, synthesis, evaluation, gaps, future work, conclusion). It is what most review guides say. Our `literature-review.md` form already names what each section must do.
- "Avoid padding the list just to reach 10" and similar lines are instructions to the model with no test behind them.
- The install section points to `Zsun79/LitReviewAI`, which does not match this repository's name. Someone who clones from the README gets a different repository.
- The workflow relies on LLM screening at every round. The cost and the variance of that step are not stated.

## Red flags

None seen. The pipeline calls OpenAlex and CORE, and it sends a contact email with the requests when the user supplies one. No instructions aimed at a model beyond the workflow. The `SKILL.md` asks the agent to write only into named folders, which is a clean boundary.

## Read

- README.md (first 1,500 characters)
- skills/write-literature-review/SKILL.md
- skills/write-literature-review/references/workflow.md (first 2,000 characters)
- skills/write-literature-review/references/review_writing.md
- skills/write-literature-review/references/review_template.md
- skills/write-literature-review/references/workflow_logging.md (first 1,200 characters)
- skills/write-literature-review/scripts/lit_review_pipeline.py (first 1,500 characters, plus a grep for network and key lines)

Not opened: the citation-format folder (six style files), `build_knowledge_graph.py`, and the agent manifest.

Verdict: low
