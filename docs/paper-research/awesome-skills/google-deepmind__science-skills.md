# google-deepmind/science-skills

URL: https://github.com/google-deepmind/science-skills
Commit: 370f8f3
License: Apache 2.0 for code, CC-BY 4.0 for other materials, with a separate SKILL_LICENSES.md for third-party data sources
Category: Skill Suites

## What it is

About 40 skills that wrap public biology and literature databases (UniProt, PubMed, arXiv, OpenAlex, ClinVar, and others) as small uv-run Python CLIs. Each skill ships a SKILL.md, a scripts folder, and often a citation.bib. The writing and review content is close to nil. The one literature skill of note is a thin arXiv and PubMed search wrapper.

## Worth borrowing

- Per-source license table. `SKILL_LICENSES.md` maps each skill to the terms page of the data source it calls. For us this would mean a note per external service the engine touches, if we ever add one. Source: `SKILL_LICENSES.md`. Low priority.
- Terms notice written once to the workspace. `literature_search_arxiv/SKILL.md` says to create a license-notice file with a timestamp the first time the skill runs, and to name the terms page. Our `--lookup` sends DOIs and titles to Crossref and arXiv, and it could do the same on first use. Source: `skills/literature_search_arxiv/SKILL.md`.
- Provenance footer. The arXiv skill requires the output to name the skill and list the URL of every paper used. Our `rabbit-papers` checker does not ask for a list of sources consulted. A short "sources read" list would fit the "Deliver the result" section. Source: `skills/literature_search_arxiv/SKILL.md`.
- Citation matching fallback ladder. `pubmed_database/references/citation-matching.md` describes a four-step fallback when a fuzzy reference lookup misses: drop the least reliable field, search by title, search by DOI. It also says a partly wrong field can do worse than a missing one. Our `--lookup` reports `unknown` and stops. A retry ladder could reduce false `unknown` results. Source: `skills/pubmed_database/references/citation-matching.md`.
- Shipping a bib entry per data source. Each skill carries its own `citation.bib` for the database it calls. We do not ship a bib for the plugin's own dependencies. Low value for us.

## Anti-slop we are missing

Nothing new. These files contain no prose to audit.

## Scripts and resources

- `skills/pubmed_database/references/citation-matching.md`: the ecitmatch fallback ladder, one line.
- `skills/credentials/SKILL.md`: checks for an API key with a quiet grep so the value never enters context. Our plugin has no key handling. Only relevant if `--lookup` ever needs a key.
- `SKILL_LICENSES.md`: per-source terms table, one line.

## Leave behind

- The skills are database clients, outside our scope.
- The workflow-skill-creator runs five rounds of questions before writing anything. That is a process choice we do not need.
- Most of the repository is generated API wrappers that we would never ship.

## Red flags

None seen. Two notes, neither a red flag. The credentials skill tells the agent to run a `read -s` prompt in the user's terminal, which is the intended behavior for a key. The repository states it is not an official Google product.

## Read

- README.md
- SKILL_LICENSES.md (first 60 lines)
- skills/credentials/SKILL.md (first 80 lines)
- skills/workflow_skill_creator/SKILL.md (first 120 lines)
- skills/literature_search_arxiv/SKILL.md (first 60 lines)
- skills/literature_search_arxiv/references/citation.bib (first 30 lines)
- skills/pubmed_database/references/citation-matching.md

Not read: the other database skill directories, their scripts, and the image assets.

Verdict: low
