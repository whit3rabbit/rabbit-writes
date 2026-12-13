# keemanxp/slr-prisma

URL: https://github.com/keemanxp/slr-prisma
Commit: 0614d2f
License: MIT (LICENSE file)
Category: Peer Review & Response

## What it is

A skill that guides a user through a PRISMA 2020 systematic review. It interviews for the review facts, drafts the manuscript section by section in journal style, builds a PRISMA flow diagram, and audits the finished draft against the 27-item checklist. It does not cover meta-analysis. It depends on a separate APA skill for references.

## Worth borrowing

- Flow-count arithmetic as a checkable invariant. Records screened must equal identified minus duplicates minus other removals. Reports assessed must equal reports sought minus reports not retrieved. A script could check these sums in a PRISMA table or a methods paragraph and flag a mismatch. We have no such check. Source: `references/flow-diagram.md`, Screening and Identification tables.
- Placeholders for unknown counts are written as `n = ?` and listed, so a student can see what is still missing. Our `[MISSING: ...]` marker does the same job for `rabbit-papers`, so this is a confirmation, not a new idea. Source: `SKILL.md`, Phase 1 and Phase 3.
- Records, reports, and studies are three different things and must not be used interchangeably. The same split could sharpen how `rabbit-reads` and `rabbit-papers` name sources. Source: `references/flow-diagram.md`, Key Terminology.
- A checklist audit that maps each item to the section that reports it, and flags any item left out. We have no checklist mapping. It fits `rabbit-papers` audit mode, but the venue checklist still outranks it, as our guardrail 5 says. Source: `references/prisma-2020-checklist.md` and `SKILL.md`, Phase 6.

## Anti-slop we are missing

Nothing new. The drafting rules forbid hedges like "it seems" and "it appears," which `patterns.md` and the `academic` register already cover. The rule that tables and figures are numbered and cited in the text is in `references/figures-tables.md`.

## Scripts and resources

- `references/flow-diagram.md`: the four flow templates and a box-by-box guide. Worth reopening if we build the arithmetic check above.
- `references/prisma-2020-checklist.md`: the 27 items with their numbers. Useful as data for a checklist audit. The file says it is CC BY 4.0, so cite the source if we reuse it.

## Leave behind

- The skill is a long interview script. Most of its length is conversation flow, not checks.
- It relies on web search to verify references. Nothing in the repo runs a check. The verification is left to the model.
- It assumes docx tooling, a Visualizer tool, and `/mnt/skills` paths that exist only on its own host.
- Emoji in the README and the key-features list.
- It rules out meta-analysis, which is fine for us, and says nothing about risk-of-bias tooling beyond naming tools.

## Red flags

None seen. The files point at `/mnt/skills` and at a sibling skill, which are normal dependencies. No network calls in the files read.

## Read

- SKILL.md (full)
- README.md (full)
- references/flow-diagram.md (full)
- references/prisma-2020-checklist.md (full)

Verdict: low
