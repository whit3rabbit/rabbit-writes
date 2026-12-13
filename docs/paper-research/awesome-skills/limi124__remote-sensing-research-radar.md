# limi124/remote-sensing-research-radar

URL: https://github.com/limi124/remote-sensing-research-radar
Commit: 3614505
License: none (no license file). Default copyright applies, so nothing here is copied.
Category: Discipline-Specific Packs

## What it is
A single Codex skill that tracks research frontiers in optical remote sensing and geospatial AI, plus computer vision methods that might transfer to satellite and aerial imagery. It lists sources to search, a topic taxonomy, a scoring rubric, and an output format for a radar report. SAR work is excluded by default.

## Worth borrowing
- Require a stated transfer hypothesis before a result from another field ranks high. The skill says a computer vision result needs an explicit adaptation hypothesis for the target data before it can rank highly. Why: `rabbit-papers` related-work and argument notes cover borrowed methods only in passing. A one-line "why this would transfer, and what would break it" field would make a cross-field citation earn its place. Source: `skills/remote-sensing-research-radar/SKILL.md`, workflow step 4. Read in part.
- Scope exclusion stated in the description, not buried in the body. The default exclusion of SAR sits in the frontmatter so a model reads it before deciding to search. Why: `rabbit-papers` novelty rules say to state a claim no wider than the search. A scope line that says what was excluded and why is the same discipline applied to a search. Source: `SKILL.md` frontmatter and "Scope" section.
- Fixed rubric with named criteria: novelty, technical depth, data and benchmark strength, code availability, trend signal, transferability, and fit. Why: it is a checklist a reader can argue with, not a single score. Lower priority for us, since `rabbit-papers` does not screen papers. Source: `SKILL.md` workflow step 6, rubric in `references/frontier-radar.md` (only the first part read).

## Anti-slop we are missing
Nothing new. The skill is a search and screening guide, and it contains no prose rules.

## Scripts and resources
- `skills/remote-sensing-research-radar/references/frontier-radar.md`: topic taxonomy and query expansion (first ~3000 of 9400 characters read). Only useful if we ever build a related-work finder for a specific field.

## Leave behind
- Domain-specific from start to end. Nothing here carries over except the structure.
- No tests, no checker, no way to check that a listed paper exists. It relies on the model searching live sources.
- The README is long and repeats the SKILL file in marketing language.

## Red flags
None seen. It asks the model to search arXiv, Papers with Code, GitHub, and Hugging Face, which is expected for this task. It does not ask the model to fetch anything beyond those sources.

## Read
- `README.md` (first ~3000 of 6800 characters)
- `skills/remote-sensing-research-radar/SKILL.md` (first ~3000 of 5200 characters)
- `skills/remote-sensing-research-radar/references/frontier-radar.md` (first ~3000 of 9400 characters)
- `skills/remote-sensing-research-radar/agents/openai.yaml`
- Not opened: `README.zh-CN.md`

Verdict: low
