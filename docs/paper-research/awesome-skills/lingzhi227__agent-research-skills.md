# lingzhi227/agent-research-skills

URL: https://github.com/lingzhi227/agent-research-skills
Commit: 9e6c085
License: none in the repo (no LICENSE file). Default copyright applies, so take ideas only.
Category: Discipline-Specific Packs

## What it is
31 Claude Code skills that cover a paper from literature search to slides, plus GitHub repo analysis. Most skills are prompt files pulled from AI-Scientist, AgentLaboratory, and similar projects, with Python helpers for PDF text, citations, and LaTeX compilation. The two ideas worth keeping are a number-to-code traceability scheme and a novelty search protocol.

## Worth borrowing
- Number traceability from paper to code. Each number the experiment code prints gets a tag, the paper cites it with a hyperlink to the tag, and a derived value is computed by the TeX engine instead of typed by hand. A verify step compares the paper's numbers with the code output. Our `rabbit-papers` says every number must trace to a script or log, but nothing checks it mechanically. Source: `skills/backward-traceability/SKILL.md`, Steps 1 to 5 and "Rules".
- Overlap scale for novelty. Five levels (none, low, medium, high, exact) rated against each paper the search finds, with any "high" meaning the idea is not novel. Our `argument.md` asks for a search record but gives no scale. Source: `skills/novelty-assessment/references/assessment-prompts.md`, "Overlap Assessment Criteria".
- Query families for a novelty search: exact technique name, component, application, method in another application, and recent preprints with a year filter. Use these as the minimum set before a novelty claim. Source: same file, "Search Query Generation Strategies".
- A per-round search log with a stop decision (continue, novel, not novel) written in a fixed template. This matches our novelty rule and makes a search repeatable. Source: same file, "Multi-Round Search Protocol".

## Anti-slop we are missing
Nothing new. The writing prompts I scanned carry no machine-writing rules. The only "avoid" lines are about results that were never run and about repetition ("unnecessary verbosity or repetition"), which our catalog already covers. Check: I read `paper-writing-section/references/section-tips.md`, `refinement-prompts.md`, and `related-work-writing/references/related-work-prompts.md` only through a keyword scan, not in full.

## Scripts and resources
- `skills/backward-traceability/scripts/ref_numeric_values.py`: `--scan` lists hypertargets, hyperlinks, orphan references, and numbers with no tag. `--verify` compares paper values with code output. I read the function list and not the matching logic, so check the tolerance rules before use.
- `skills/citation-management/scripts/validate_citations.py`: cite keys against the `.bib`, unused entries, duplicate keys and labels, missing figures. I read only the function list. Overlaps with our `paper_check`.

## Leave behind
- `validate_citations.py --fix` writes placeholder BibTeX entries for missing keys. A placeholder that looks like a real entry can ship. Our `[MISSING: ...]` marker blocks shipping, and this does not.
- `harvest_citations` runs up to 20 rounds that search, pick "the most relevant" result, and insert `\cite{}` where it fills a gap. That gives citations placed to fit prose, not chosen for the claim. Keep citation placement a human decision.
- The traceability scheme prints LaTeX into the experiment code's stdout, and it names tags by source line number. Renumbering a file breaks every tag. Use stable names.
- The review form ends in a weighted score and quotes a "NeurIPS acceptance bar ~5.9/10". That number has no source in the repo. Our `rabbit-papers` deliberately gives no score.
- The novelty prompts are copied from other projects. Their "NOT NOVEL" verdict is a model's opinion from search snippets, and the repo does not show it checked against full papers.

## Red flags
- None seen for injection text or telemetry in the files I read.
- Network calls: the search scripts call Semantic Scholar, arXiv, OpenAlex, CrossRef, and GitHub. Semantic Scholar keys are read from a local file. The SKILL passes that key on the command line, where other processes can see it.
- Hardcoded home-directory paths to the author's files appear in SKILL instructions. Harmless here, but do not copy them.
- Fabricated claims: none found. The acceptance-bar number is unsourced (see Leave behind).

## Read
- `README.md` (first 5 KB of 10 KB)
- `skills/backward-traceability/SKILL.md` (full)
- `skills/citation-management/SKILL.md` (full)
- `skills/novelty-assessment/references/assessment-prompts.md` (first 2.5 KB)
- `skills/self-review/references/review-form.md` (first 3.5 KB)
- Scripts: function lists only for `ref_numeric_values.py` and `validate_citations.py`
- Keyword scan only: three writing prompt files listed in "Anti-slop"
- Not read: the other 20 skills, `SKILLS_DESIGN.md`, `SKILLS_IMPLEMENTED.md`, `CHANGELOG.md`, and `install.sh`.

Verdict: medium
