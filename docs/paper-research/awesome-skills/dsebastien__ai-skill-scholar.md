# dsebastien/ai-skill-scholar

URL: https://github.com/dsebastien/ai-skill-scholar
Commit: 15ce494
License: MIT (Copyright 2026 Sebastien Dubois)
Category: Literature Search & Discovery

## What it is

Three Agent Skills for finding and reviewing papers through the OpenAlex API with no key: `scholar-search` (topic and venue search), `scholar-citations` (references and citing papers for one work), and `literature-review` (a two-pass review that screens titles and abstracts, reads the shortlist in full, and writes a synthesis into a session folder). Stdlib Python only.

## Worth borrowing

- A structured synthesis table with a full-text status column. `literature-review/SKILL.md` asks for a table of title, authors, year, venue, one-line takeaway, and full-text status for every included paper, where the status is one of arxiv-analyze, open-access-pdf, or abstract-only. Our `forms/literature-review.md` says to name unread sources in the Limitations slot, but only in prose. A per-row status makes the gap visible at a glance and is checkable by a script. Source: `skills/literature-review/SKILL.md`, "Phase 6: synthesize" and "Hard rules."
- A target shortlist size, 10 to 25 papers, with the reason stated for both directions (too few misses coverage, too many is unwieldy). Our form has no such band for the review's source count. Source: `skills/literature-review/SKILL.md`, "Phase 3: screen."
- Phase-gated session state in a folder (`state.json`, `candidates.json`, `shortlist.json`), with the rule that a revised screen creates a new session rather than editing old state. This is a workflow idea for a future `rabbit-papers` literature step, not for the prose engine. Source: `skills/literature-review/SKILL.md`, "Session layout" and "Hard rules."

## Anti-slop we are missing

Nothing new. The "never fabricate citations or TLDRs" rule and "abstracts can be missing: report as empty" are already in `rabbit-papers` as the rule that a reference nobody read stays visible.

## Scripts and resources

- `skills/literature-review/scripts/literature_review.py`: worth reopening if we build a screening step. Not read in this pass, so I cannot say how it handles dedup beyond the SKILL text.

## Leave behind

- The README claims Semantic Scholar "429s are constant" and OpenAlex has "generous rate limits." I did not check either claim, and they are not ours to repeat.
- Token budget table (search 15K to 30K, reading 150K to 300K) is an estimate with no source. Do not cite it.
- "The One Thing" closer rule in `scholar-search` and `literature-review` is a chat habit, not a writing rule. Skip it for the plugin.
- Hard-coded five requests per second throttle with a cooldown file is fine for a CLI but adds state we do not need.

## Red flags

None seen in what I read. The SKILL.md files are plain instructions for the agent operating the tool, with no fetch of URLs beyond the OpenAlex API, no telemetry language, and no request to change settings. The optional `OPENALEX_EMAIL` is sent to OpenAlex's polite pool, which the README states.

## Read

- `README.md` (first 150 lines)
- `skills/literature-review/SKILL.md` (full)
- `skills/scholar-citations/SKILL.md` (full)
- `skills/scholar-search/SKILL.md` (full)

Not read: the three `scripts/*.py` files.

Verdict: low
