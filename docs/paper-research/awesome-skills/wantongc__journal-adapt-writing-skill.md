# wantongc/journal-adapt-writing-skill

URL: https://github.com/wantongc/journal-adapt-writing-skill
Commit: cc79265
License: MIT
Category: Academic Writing & Drafting

## What it is

A Claude skill that builds a temporary writing skill for one manuscript from a corpus of papers in the target journal. It reads the corpus through a style card per paper, aggregates the cards into a journal profile, generates a dynamic writing skill, pauses for a human gate, and then revises the manuscript one section at a time with a per-paragraph log. A worked example targets the Journal of Environmental Economics and Management (JEEM).

## Worth borrowing

- Per-paragraph revision log with provenance. Each changed paragraph records its severity, the problem type, every rule applied and where that rule came from (target journal, secondary corpus, user exemplar, static base, or cleanup), whether a conflict was resolved and which rule won, what was preserved verbatim, and whether the change suggests a new rule. Source: `skill/SKILL.md`, Round 3. Our `skills/rabbit-papers` revise mode ends with the `--against` guard, which says what was lost. It does not say why each edit was made or which rule made it. The schema is cheap to adopt, and the "preserved verbatim" list is a direct check on guardrail 1.
- Priority ordering for conflicting rules. Hard preservation beats venue patterns, venue beats a secondary corpus, and the static base comes last. Source: `skill/SKILL.md`, Priority 1 to 5. Our guardrails cover the same ground, but the order is not written down for a venue profile.
- Structural-only corpus reading. The skill says in every style card that it describes moves, not content, and it forbids quotes and paraphrases. Source: `skill/SKILL.md`, Step 3 and the privacy_note in each card. Our `rabbit-reads` and `rabbit-papers` should use the same rule when a user supplies reference papers.
- A human gate between building the rules and applying them. The user reviews the generated rule file before any manuscript edit. Source: `skill/SKILL.md`, "HUMAN GATE". Matches our "get the author's agreement before any prose" in `rabbit-papers` plan mode.

## Anti-slop we are missing

The "always remove" list in `skill/base_rules/general_academic.md` is a set of stock academic phrases. Our lexicon does not contain most of them. I grepped `lexicon.json` and `patterns.md` and found only "it is important to note that". Missing examples (these are the author's list, reworded here for the note):

- "This paper explores" and "In this study, we aim to": opening scaffolds that spend the first sentence on the paper's own existence. Regex can catch them. Our `forms/abstract.md` lists "This paper presents" under Tells, but the scanner does not run it.
- "This has important implications for" and "Our results highlight the importance of": vague significance. Regex can catch them.
- "contributes to the growing literature on": an empty literature claim. Regex can catch it.
- "Taken together, these findings suggest" and "In conclusion, this paper has shown": recap closers. Regex can catch them, with the keep rule from `scientific-prose-style` (a closer that adds a conclusion stays).
- "Future research should explore": a generic future-work closer. Regex can catch it, and `discussion.md` already asks for a named question instead.
- "To the best of our knowledge" and "This is the first study to": novelty hedges that our `argument.md` says need a recorded search. Regex can catch them. Whether the search was done needs a human.

Each is a lexicon entry for the `academic` register, not a new pattern class. Check the false-positive rate on `skills/rabbit-writes/tests/samples` before adding them, since the register calibration in `registers.json` was done on 19 papers.

## Scripts and resources

- `skill/base_rules/general_academic.md`: the fallback writing rules. Its "Anti-Pattern List" is the useful part (see above). Its section rules are generic enough to be redundant with our forms.
- `examples/jeem/writing_pattern_table.md`: a section-by-section table of pattern, use, and avoid for one venue. It is the shape a venue profile could take in `rabbit-papers`, for a venue the user names.

## Leave behind

- Match scores from 1 to 5, assigned by the model to each section before and after revision. That is self-grading. The engine's rule is that the model does not grade its own output.
- The worked example builds its JEEM profile from 6 target-journal papers and 9 secondary papers. That is too small for a stable profile, and the skill does not say how sample size affects confidence. Our register calibration used 19 papers and reported its sample.
- The MinerU PDF pipeline. It is a heavy dependency for one step, and our skills take Markdown and LaTeX.
- The JEEM rule set as a source of venue facts. It describes one journal in one year and will go stale. Venue rules must come from the venue's current guide, which our guardrail 5 already requires.

## Red flags

- `examples/jeem/corpus_meta.yaml` labels the example "anonymized_public_example", but the style cards in `examples/jeem/paper_style_cards/` name real published papers in their titles and journals. The cards describe structure only, as stated, but the label is wrong for the content.
- The skill suggests three external skills by repository name (`hanlulong/econ-writing-skill`, `Master-cai/Research-Paper-Writing-Skills`, `SNL-UCSB/paper-writing-skill`). It says it will not install them unless asked. No hidden instructions or injection text seen in the files read.

## Read

- `skill/SKILL.md` (lines 1 to 140, the section headings, and lines 360 to 446)
- `skill/base_rules/general_academic.md` (full)
- `examples/jeem/writing_pattern_table.md` (first 30 lines)
- `examples/jeem/paper_style_cards/jeem_001_tax_aversion_revenue_recycling.md` (first 25 lines)
- `examples/jeem/corpus_meta.yaml` (first 12 lines)
Not read: `README.md`, `docs/ARCHITECTURE.md`, `skill/README.md`, the rest of the style cards, `examples/jeem/style_profile.md`, the other base-rules files, `docs/MODULES.md`, `docs/STATIC_SKILL_RECOMMENDATIONS.md`.

Verdict: medium
