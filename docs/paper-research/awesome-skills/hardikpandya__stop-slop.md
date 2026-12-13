# hardikpandya/stop-slop

URL: https://github.com/hardikpandya/stop-slop
Commit: 8da1f03
License: MIT (per batch list, LICENSE file present but not opened)
Category: Writing Quality & De-AI

Note on coverage: `ours.md` lists pattern headers and the lexicon, not the body text of most patterns. "Not new" below means the header matches. Where I could not confirm the body, I say so.

## What it is

A single English skill for stripping AI tells from prose. `SKILL.md` has eight core rules and a five-question scoring table. Three reference files hold the banned phrases, the banned structures, and six before and after examples. It has no scripts and no checker. Everything is prompt text the model reads.

## Worth borrowing

- **A concrete phrase list for filler openers and closers.** `references/phrases.md` lists exact strings: "at the end of the day", "when it comes to", "in a world where", "the reality is", "in today's [X]", "at its core". Ours has "at its core" and none of the other four. Exact strings are cheap to add to the tier phrase lexicon and cost no judgment. Source: phrases.md, Adverbs and Throat-Clearing sections.
- **Business jargon as a substitution table.** Pairs such as "circle back" to "revisit", "moving forward" to "next", "double down" to "commit", "take a step back" to "reconsider". Ours covers some of these in tier 1 and tier 2 ("navigate", "unpack", "landscape", "leverage", "game-changer"). The rest are missing. Source: phrases.md, Business Jargon.
- **A wh-cleft opener check.** Rule in structures.md, Sentence Starters: "What makes this hard is ..." is the tell, and the fix names the constraint. Narrower than the rule as written, which bans every Wh- opener. The narrow form is worth a scanner regex. Source: structures.md, Sentence Starters.

## Anti-slop we are missing

- **Intensifier list beyond our tiers.** "truly", "fundamentally", "inherently", "inevitably", "deeply", "interestingly", "importantly". Our tier 2 has "crucially" and "quietly" only. Made-up example: "The problem is fundamentally one of incentives." Scanner: density only, since "deeply" and "truly" have literal uses. Source: SKILL.md Core Rules, phrases.md Adverbs, CHANGELOG 2026-01-13.
- **Filler openers "When it comes to" and "The reality is".** Made-up example: "When it comes to tooling, the reality is that teams pick one." Scanner: exact match, P1 at most. Source: phrases.md, Adverbs.
- **Paragraph-initial "So".** Made-up example: "So the rollout slipped." Scanner: regex on paragraph start. Source: structures.md, Sentence Starters. Low value on its own, but cheap.
- **Stacked lazy extremes.** "every", "always", "never", "nobody" used as false authority. Ours may cover this under #39 (false breadth) and #27 (persuasive authority). Check the body text before adding.

Not new: throat-clearing openers (#21), emphasis crutches and meta-commentary (#24, #37), binary contrasts (#43), false agency (#18), vague declaratives (#36), rhetorical "what if" setups (#33), fragmentation (#37), rule of three (#51), and summary kickers (#38).

## Scripts and resources

None.

## Leave behind

- **Blanket "cut all adverbs" and "cut all softeners."** Wrong for our registers. Rabbit-papers guardrail 2 and the claim-strength ladder require scope words and hedges, and a blanket ban cuts them. Academic and legal prose depend on them.
- **The example that edits a claim's scope.** examples.md Example 2 turns "most teams struggle" into "Teams struggle". That deletes a quantifier the author wrote. Our guardrail 2 forbids silent changes to claim scope. Do not copy the example's behavior.
- **"Every sentence needs a human subject" and "no passive".** Methods sections need agentless passives ("samples were centrifuged"). Our #55 handles the narrower case. This rule would break papers.
- **"You beats people" and "put the reader in the room".** Fine for essays. The academic and documentation registers do not address the reader this way, so the rule conflicts with the form files.
- **Self-scored rubric, 1 to 10 on five axes, revise below 35 of 50.** No calibration, no anchors, no test that the score tracks anything. A model will grade its own output high. Do not adopt.
- **The examples break the rules they teach.** examples.md Example 4 uses an em dash in its rewritten line, which Core Rule 6 bans. Note this if the file is ever quoted.
- **No measurement.** No before and after corpus, no detector run, no regression set. The changelog lists additions, not results.

## Red flags

None seen. Metadata names an author website. No text addresses an AI reader.

## Read

- SKILL.md (full)
- references/phrases.md (full)
- references/structures.md (full)
- references/examples.md (full)
- README.md (full)
- CHANGELOG.md (full)

Verdict: low
