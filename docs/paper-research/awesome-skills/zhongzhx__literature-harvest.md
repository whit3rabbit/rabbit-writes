# zhongzhx/literature-harvest

URL: https://github.com/zhongzhx/literature-harvest
Commit: bd41d26
License: MIT (2026, zhongzhx)
Category: Literature Search & Discovery

## What it is

A bundled Python pipeline that searches PubMed and PMC, Europe PMC, Crossref, and OpenAlex by keyword. It builds a candidate table, downloads whatever full text it can reach, retries HTML pages for PDF links, and deduplicates the result into a folder with a manifest. The skill has a `SKILL.md`, a config template, and a prompt template for handing the job to another agent. The shipped config is tuned to one fungal topic despite the "any keyword" claim.

## Worth borrowing

Nothing new for prose. Two process points carry over:

- Do not label a file by what you hoped it is. The skill says "Do not claim HTML/XML is PDF" and keeps a separate count for true PDFs, HTML/XML, and pending. Source: `SKILL.md`, "Constraints" and "Report". Our `rabbit-reads` extraction could report source type per file the same way, so a reader can tell an extracted PDF text layer from a scanned page.
- Keep the failure rows. Failed downloads stay in the table with their reason rather than disappearing. Source: `SKILL.md`, "Do not silently drop failed downloads". Our `--lookup` already returns `unknown` for this, so this is a confirmation and not a gap.

## Anti-slop we are missing

Nothing new. The repository has no prose checks.

## Scripts and resources

- `literature_harvest/scripts/merge_and_deduplicate.py`: merges four source CSVs and normalizes DOI, PMCID, PMID, and title before dedup. Worth reopening only if we ever need a bibliography merge. Read only its opening section, so the dedup order is unchecked.
- `references/prompt_template.md`: a short handoff prompt with deliverables listed. Useful as a template for a `rabbit-reads` run plan.

## Leave behind

- The `SKILL.md` says the toolkit is "not restricted to Aspergillus", but `literature_harvest/scripts/config_search_terms.yaml` (JSON-shaped despite the extension) names the tool `aspergillus_literature_harvest` and points at a merged dataset from a different project. A reader who copies that config inherits both.
- Grep shows `download_fulltexts.py` checks only the URL scheme before fetching a URL that a search response supplied. No host allowlist was seen. The file itself was not read in full.
- The English guide describes Windows and PowerShell, and the Python code depends on pandas. Our floor is Python 3.9 with no third-party dependencies in the validator path.
- The skill promises "legally accessible" downloads. Nothing in the files read checks a license. The script fetches what the host serves.

## Red flags

None seen in the files read. The network calls go to the four bibliographic services named in the skill, plus the publisher URLs the search returns. The shipped config has an `email` field, which the code appears to use for API contact. In the copy read it is set to an empty string.

## Read

- SKILL.md
- README_EN.md (first 1,800 characters)
- references/prompt_template.md
- literature_harvest/scripts/merge_and_deduplicate.py (first 1,500 characters)
- literature_harvest/scripts/config_search_terms.yaml (first 800 characters)
- grep of literature_harvest/scripts for URL constants and scheme checks

Not opened: `download_fulltexts.py` and `harvest_utils.py` in full, the two `scripts/*.py` drivers, `references/config_template.json`, the Chinese README, and the agent manifest.

Verdict: none
