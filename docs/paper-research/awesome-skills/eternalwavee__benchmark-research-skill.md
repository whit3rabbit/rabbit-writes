# eternalwavee/benchmark-research-skill

URL: https://github.com/eternalwavee/benchmark-research-skill
Commit: b620e27
License: MIT (LICENSE, Hengtao Wu, 2026)
Category: Reading, Summarization & Q&A

## What it is

A Claude Code skill for pulling the benchmarks, datasets, metrics, and baselines out of arXiv papers. Helper scripts fetch the paper source, cut out the experiment sections and tables, search arXiv for a topic, and assemble Markdown notes into an Obsidian vault. The model does the extraction, and the scripts stay "intentionally boring."

## Worth borrowing

- Related work from the comparison graph, not from the citation list. The skill expands a survey through the methods a paper actually runs against in its result tables, then through "compare with" and "outperform" phrases, and cites the bibliography only as a last resort (SKILL.md, "Mental Model" and "Mode 2" step 6). For `rabbit-papers`, this is a checkable rule for `references/related-work.md`: every baseline in the results table should appear by name in related work, and any closest neighbor left out needs a reason. Our file already says to name the closest work, but it does not tie the list to the results.
- Tables beat prose. When a table and the surrounding text disagree about which method wins on which dataset, the skill trusts the table (SKILL.md, Rules). Our `evaluation.md` covers reporting results but does not say which source wins on a conflict. A one-line rule in `references/evaluation.md` would cover it.
- Source-first retrieval with a fallback order. The fetch script tries the arXiv source package, then PDF, then abstract page, and treats a 429 from the metadata API as a non-failure. This is an arXiv workflow detail, so it is borrowable only if `rabbit-reads` or `rabbit-papers` ever fetches papers. Not needed now.
- Never reuse stale extraction. The skill says to read an existing `benchmarks.json` before overwriting it. Our `rabbit-papers --against` guard is the same idea applied to prose.

## Anti-slop we are missing

Nothing new. The repository has no writing-quality rules. Its reports are structured extraction notes, not prose.

## Scripts and resources

- `scripts/fetch_context.py`: arXiv source and PDF retrieval, with a tar filter that drops absolute paths, `..` members, symlinks, and hard links before `extractall` (around lines 147 to 155). Only the filter is worth a look if we ever unpack an archive from the web. It is a hand-rolled check, and it does not use the stdlib `filter=` argument. I did not find a size limit in the part I read.
- `scripts/search_papers.py`: a relevance score that weights title hits at 2 and summary hits at 0.5. Simple, and not a model.

## Leave behind

- The Obsidian vault layout and `![[...]]` image embeds are tied to one user's note system.
- The config drives output paths to a personal vault. Nothing here is a fit for a plugin that ships to strangers.
- Prompts ask the model to "mirror the user's research-note style," which assumes a style that is not defined anywhere in the repository.
- The extraction is trusted as written. Nothing in the skill checks extracted numbers against the source table, and the report script only formats what it receives.

## Red flags

None seen. Network calls go only to arXiv (e-print, PDF, abs, and the Atom API), Papers with Code, and the candidate link sources in `collect_links.py`. Those calls are documented in the skill. No telemetry, no tokens, and no instructions aimed at an AI reader beyond the skill's own workflow.

## Read

- SKILL.md (full, 347 lines)
- README.md (first 60 of 238 lines)
- scripts/generate_report.py (first 90 of 422 lines)
- scripts/search_papers.py (first 80 of 228 lines)
- scripts/fetch_context.py (lines 144 to 160 only, the archive filter)
- grep only: network and token patterns across scripts/ and config.example.yaml

Verdict: low
