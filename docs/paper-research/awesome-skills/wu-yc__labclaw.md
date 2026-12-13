# wu-yc/labclaw

URL: https://github.com/wu-yc/labclaw
Commit: df37802
License: none in the repository. The README badge and section say MIT and link to a LICENSE file that is not present. Default copyright applies.
Category: Discipline-Specific Packs

## What it is
LabClaw, an operating layer of about 240 agent skills for dry-lab reasoning, protocol writing, and workflows meant to connect with a wet-lab platform. Most skills wrap biology and chemistry databases and tools. The writing-related skills are a small group under `general/` and `literature/`.

## Worth borrowing
- Write each section to its own file before moving on, then assemble. `literature/review-writing` writes a full review one section at a time (search, filter, group, write, cite, save), then a final pass merges duplicate references and renumbers. Why: a long `rabbit-papers` draft has the same context limit, and a saved section survives a crash. Source: `skills/literature/review-writing/SKILL.md`, "Architecture" section. Read in part. We already fan out `rabbit-reads` this way, so check that before adding it.
- Validate the outline after a scout search, before drafting. Its Phase 0 revises the outline against a first pass of the literature. Why: `rabbit-papers` plan mode asks for an agreed outline, but nothing says the outline must be checked against the evidence first. A short check that each outline section has at least one source would fit plan mode. Same source, Phase 0.

## Anti-slop we are missing
Nothing new. The generic `general/writing` skill is a standard IMRAD template with no prose rules, and the K-Dense-style skills are instructions, not checks.

## Scripts and resources
- `skills/literature/review-writing/SKILL.md`: the section pipeline. Worth reopening only if we build a long review mode.
- `skills/general/scientific-writing/SKILL.md`: a two-stage outline-then-prose process. Same idea as our plan and draft modes, so no action.

## Leave behind
- Two wallet addresses for crypto donations in the README, plus a line calling memecoins scams. Unrelated to the skills and unusual in a research repo.
- The MIT license claim with no LICENSE file behind it. Cannot be reused without asking the owner.
- Most of the 240 skills are wrappers for biology databases and lab hardware. Not relevant to prose.
- The `general/writing` skill is a generic IMRAD outline. Our forms already go further.

## Red flags
- Crypto donation solicitation in the README (two addresses, BNB and Solana). This is a request to send money, not an instruction to us, and nothing here should act on it.
- The LICENSE link is broken.
- No injection text found. A search for "ignore previous" and "system prompt" hit only template text in `skills/bio/hypogenic/SKILL.md`, which is a YAML example.

## Read
- `README.md` (first ~1500 characters, and the license and support lines)
- `skills/general/writing/SKILL.md` (full)
- `skills/general/scientific-writing/SKILL.md` (first ~1700 characters)
- `skills/general/peer-review/SKILL.md` (first ~1700 characters)
- `skills/literature/review-writing/SKILL.md` (first ~1700 characters, including the architecture block)
- Listing of `skills/` and the writing-related `SKILL.md` names

Verdict: low
