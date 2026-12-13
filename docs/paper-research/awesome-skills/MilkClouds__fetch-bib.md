# MilkClouds/fetch-bib

URL: https://github.com/MilkClouds/fetch-bib
Commit: 932ff92
License: MIT (LICENSE file)
Category: Reference & Citation Management

## What it is

A skill that turns an arXiv ID, DOI, DBLP key, OpenReview ID, title, or abbreviation into one BibTeX entry, with a source line. It decides whether a paper is formally published before it picks a source, and it marks any entry built from a weak source as unverified. It calls an external CLI (`paperstack-cli`) for lookups. I read `SKILL.md`, `references/citation-guide.md`, `README.md`, and the two demo transcripts. I did not open the `.bib` fixtures or the `.cast` and `.svg` files.

## Worth borrowing

- One source per entry. Every field comes from one record. A field missing from that record stays missing, and is never filled from another database or from memory. Our `rabbit-papers` has no rule against mixing fields from two records, and `paper_check.py --lookup` only reports found or unknown. Source: `SKILL.md`, Principles, and the "Never fill missing fields" line in step 3.
- A provenance comment above every entry, naming the stable ID, the path it came from, and a URL that resolves to the record actually used. Our `rabbit-papers` writes no source line. Source: `SKILL.md`, step 4.
- A visible UNVERIFIED tag on any entry built from a fallback source, such as a CrossRef or OpenReview record. The tag sits in the bib file, so it survives a later copy. Source: `SKILL.md`, step 4, and `references/citation-guide.md` section 7.3.
- Publication status before source. Check the curated database, then the review platform, then the publisher page. If a venue is confirmed, do not take the arXiv record as the BibTeX source, because the preprint may have different pages and authors. Our `--lookup` checks existence only and does not compare the preprint to the published version. Source: `SKILL.md`, steps 2 and 3.
- Workshop naming. A workshop paper must say "Workshop" in its venue field, or it looks like a main-track paper. This is a string check a script can run: a venue name that matches a known workshop title but lacks the word. Source: `SKILL.md`, principle "Honest representation," and `citation-guide.md` section 5.
- Strip DBLP disambiguation suffixes such as "0001" from author names before use. This is a regex check. Source: `citation-guide.md` section 2.2 and the pre-submission checklist in section 8.2. Check whether `scripts/bib.py` already does this before adding it.

## Anti-slop we are missing

Nothing new. The repo is about citation metadata, not prose.

## Scripts and resources

- `skills/fetch-bib/references/citation-guide.md`: a long background note on DOI, CrossRef, DBLP, and the tiers. Useful as a reference for our own citation rules, but much of it is general background.
- `docs/demos/demo-verify-scenario.md`: a transcript of a bulk check. The note claims 14 of 48 entries had errors. That number comes from the repo's own demo and I did not verify it.

## Leave behind

- The whole workflow depends on an external CLI installed with `uv tool install`. Adopting it means a new dependency, which our rules say to ask about first. We should write our own checks instead.
- The "ask when uncertain" rule is good, but its workflow runs many steps. Most of it is a checklist, not code.
- Tier 1 relies on per-publisher export pages. Each one would need its own fetch code, so the tier table is a policy, not a tool.
- The demo claims a fixed error count. It is a recorded run, not a test with a published rule set, so treat the count as marketing.

## Red flags

None seen in the files read. The skill tells the agent to ask the user to set a Semantic Scholar key through a CLI prompt, so the secret stays out of chat. That is the right pattern. The install step is a normal package install gated by a question. Not read: the `.bib` fixtures and the `.cast` and `.svg` files.

## Read

- skills/fetch-bib/SKILL.md (full)
- skills/fetch-bib/references/citation-guide.md (full)
- README.md (full)
- docs/demos/demo-verify-scenario.md (full)
- docs/demos/demo-streamingllm-scenario.md (full)

Verdict: medium
