# ultimatile/arxiv-skills

URL: https://github.com/ultimatile/arxiv-skills
Commit: ade1336
License: MIT (2026, ultimatile)
Category: Literature Search & Discovery

## What it is

Two skills for arXiv. `arxiv-doc-builder` fetches a paper's LaTeX source or PDF and converts it to Markdown with pandoc. `arxiv-lookup` queries the arXiv API for a journal DOI or for IDs by title search. No writing guidance at all.

## Worth borrowing

- Commit message rule for skill text: a commit that edits `SKILL.md` or `references/` is typed by its diff shape (additions give `feat`, replacements give `fix`), and `refactor` is banned there because nothing proves an agent behaves the same after a reorganization. Source: `CLAUDE.md`, "Type selection". Why it helps us: our repo already warns about this in prose, but has no commit-type rule. Only worth it if we start a changelog convention for skill text.
- Hand-edit recovery: when a tool re-downloads and would wipe a user's edit, the doc tells the agent to read the tool output and decide whether the edit survived. Source: `skills/arxiv-doc-builder/references/source-edits.md`. Relevant to `rabbit-reads` if it ever re-extracts a source the user has annotated. Low priority.
- Failure routing: `SKILL.md` maps each exact error string to one reference file, so the agent does not improvise a fix. Source: `skills/arxiv-doc-builder/SKILL.md`. Our skills use prose for this, and a lookup table of error strings is a cheap pattern for `rabbit-papers` when `paper_check.py` errors out.

## Anti-slop we are missing

Nothing new. The repository has no writing rules and no de-AI checks.

## Scripts and resources

- `skills/arxiv-lookup/scripts/search_id.py`: arXiv API search, tab-separated output. Only if we ever need a lookup that is not our `--lookup` path.
- `skills/arxiv-doc-builder/references/source-edits.md`: the re-download trap, stated as a decision table on the fetch output.

## Leave behind

- The conversion pipeline (pandoc, PDF column splitting, vision fallback) is a paper-reading tool. `rabbit-reads` already covers reading a paper, and this is a different job.
- The `SKILL.md` is written as an agent procedure with many nested conditions. Not a model for ours.
- Requires Python 3.11 and pandoc and poppler on the host. We support Python 3.9 as a floor, so this cannot be vendored as is.

## Red flags

None seen. The `SKILL.md` files address only the agent's own conversion job. No network calls beyond arXiv and the metadata registries named in the output format reference.

## Read

- README.md
- CLAUDE.md
- skills/arxiv-lookup/SKILL.md
- skills/arxiv-doc-builder/SKILL.md
- skills/arxiv-doc-builder/references/source-edits.md
- skills/arxiv-doc-builder/references/output-format.md (first 1,500 characters)

Not opened: the converter modules, tests, and the other pandoc reference files.

Verdict: low
