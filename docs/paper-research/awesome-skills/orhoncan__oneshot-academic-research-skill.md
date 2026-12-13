# orhoncan/oneshot-academic-research-skill

URL: https://github.com/orhoncan/oneshot-academic-research-skill
Commit: ba4608f
License: MIT (Copyright 2026 Orhon Can Dagtekin)
Category: Literature Search & Discovery

## What it is

One Claude skill that writes a deep research note on a topic. It runs 8 to 15 search cycles, aims for 25 to 50 sources, and writes an Obsidian note or PDF with footnote citations, a mind map, and quality markers. It is bilingual (English and Turkish) and has no scripts. The whole method is prompt instructions and templates.

## Worth borrowing

- Research depth indicators in the note. `SKILL.md`, "Research Depth Indicators," asks the note to record cycles run, sources found versus included, year range, the share of recent work, geographic spread, methodological mix, and perspective balance (supporting, critical, alternative). Our `forms/literature-review.md` asks for counts at each stage only for systematic reviews. The perspective balance check is the new part. A narrative review in our form could require each synthesis section to name a supporting, a critical, and an alternative reading, or say why one is absent. Source: `SKILL.md`, "Research Depth Indicators" and "Source Diversity Targets."
- Per-source quality tiers. `SKILL.md`, "Quality Priority," ranks peer-reviewed above meta-analyses above conference above preprints. The idea is not new to academics, but it is a checkable field in a source table, and it lets a reader see which claims rest on preprints. Our literature-review form says every source must not carry equal weight (its Tells list) but gives no ranking. Source: `SKILL.md`, "Source Diversity Targets" and "Quality Priority."

## Anti-slop we are missing

Nothing new. The note template uses colored circles as quality tags. Pattern 50 already flags emoji in prose, and status tags in a research note are a grey area, so there is nothing to add.

## Scripts and resources

- `references/search-strategies.md`: a short tiered list of databases and Boolean syntax. Generic, but a reminder that a field-specific database beats a general one. No script.

## Leave behind

- The source counts (25 to 50 for deep, 12 to 18 for focused) and cycle counts are not tied to any evidence. Do not carry them into `rabbit-papers` as targets.
- The cycle schedule ("cycles 1-2 broad, cycles 3-5 targeted") is a plan for an agent, not a method anyone measured.
- Its citation style is footnotes in Obsidian, which is not one of the four styles in `rabbit-writes/references/citations/`.
- Much of the file is a template for an Obsidian note with mermaid and TikZ hooks. Not our concern.

## Red flags

None seen in what I read. No URL fetches are instructed beyond the search the user asks for, no settings changes, no telemetry language. The file asks the user to choose an output format and a save location, which is normal.

## Read

- `SKILL.md` (full, 164 lines)
- `references/template-en.md` (first 150 lines)
- `references/search-strategies.md` (first 100 lines)

Not read: `README.md`, `references/template-tr.md`, `references/apa7-quick-ref.md`, `references/mermaid-patterns.md`.

Verdict: low
