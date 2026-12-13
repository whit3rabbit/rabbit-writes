# Galaxy-Dawn/claude-scholar

URL: https://github.com/Galaxy-Dawn/claude-scholar
Commit: a2d2c5f
License: MIT (LICENSE file, copyright 2026 Gaorui Zhang)
Category: Skill Suites

## What it is
A large suite of research and coding skills (461 markdown files). Paper-related skills cover ML paper writing, nature-style polishing, self-review, citation verification, rebuttals, and an "anti-AI" writing skill built on Wikipedia's "Signs of AI writing" page. Most of the suite is outside our scope (Obsidian, Kaggle, UI design, git).

## Worth borrowing
- AI-use traffic light (nature-polishing/SKILL.md, "AI traffic-light boundary"). Three tiers: green (grammar, outline options, alternative titles, with author verification), yellow (only with strong human control, such as reviewer-response drafts checked line by line), red (drafting the core argument, inserting unchecked references or data, uploading unpublished manuscripts to public models). Why it helps: our guardrail 5 says the venue outranks us on AI-use disclosure but gives the author no tiered boundary to check against. Add it to `rabbit-papers/SKILL.md` as a reference, not as a rule we enforce.
- Hourglass check for the introduction and discussion (nature-polishing/SKILL.md, "Use the hourglass structure"). The introduction opens broad and narrows to the gap, and the discussion widens back. Our `introduction.md` covers the work-backward order but has no check for the widening close. Small add to `discussion.md`.
- Claim ledger gate (ml-paper-writing/SKILL.md, "Claim ledger gate"). Before a plan becomes prose, name the evidence record behind each sentence and mark unsupported ones. We do this with `[MISSING: ...]` and the claim-evidence map in `argument.md`, so this is confirmation, not a gap.

## Anti-slop we are missing
- "False ranges" (writing-anti-ai/references/patterns-english.md, section 12). A sentence that runs "from X to Y" across unrelated extremes, such as "from the singularity of the Big Bang to the enigmatic dance of dark matter," where the list does not form a range. Made-up example: "from the first prototype to the global ecosystem of plugins." A script can flag the "from ... to ..." shape as a P2 question. Only a model reading can tell whether the endpoints belong on one scale. Not in `ours.md`.
- "Personality and Soul" (writing-anti-ai/SKILL.md) tells the writer to add opinions and first-person reactions. Do not port this. It is the wrong register for a paper and it is the opposite of our reviewer-grade rules.

## Scripts and resources
- `skills/writing-anti-ai/references/patterns-english.md`: the 20 patterns, all already in our catalog except the false-ranges item above. Useful as a cross-check only.
- `skills/nature-polishing/SKILL.md` lines 317 to 383: the citation and AI-boundary section, the only part worth reopening.

## Leave behind
- Numeric self-scoring (writing-anti-ai "Quick Scoring", 50 points over five dimensions). Unvalidated and it invites gaming. Our `scan.py` findings are countable and sourced.
- The "AI citation error rate of about 40%" claim (citation-verification/SKILL.md). No source is given. Do not repeat it in our docs.
- Google Scholar as a verification step. The ml-paper-writing skill itself says it is not canonical. Our `--lookup` uses Crossref and arXiv, which is the better choice.
- `agents/paper-miner.md` and `commands/mine-writing-patterns.md` write mined "phrasing and structure" into a persistent memory under the user's home directory, which later skills read automatically. That copies other people's paper text into a store we would not control. Our voice profiles are built from counts and synthetic examples for this reason.
- Chinese pattern files (`patterns-chinese.md`) are out of scope for an English-register engine. Nothing in them carries over to English.

## Red flags
None seen in the files read. A grep for injection phrasing and network calls turned up only `curl` examples in `agents/paper-miner.md` that fetch arXiv PDFs for the user's own command, which is normal for a miner and was not run. The persistent memory write described above is a design concern, not an injection.

## Read
- skills/writing-anti-ai/SKILL.md
- skills/writing-anti-ai/references/patterns-english.md
- skills/writing-anti-ai/references/phrases-to-cut.md
- skills/paper-self-review/SKILL.md
- skills/citation-verification/SKILL.md
- skills/ml-paper-writing/SKILL.md (headings and lines 15 to 35)
- skills/nature-polishing/SKILL.md (headings, lines 80 to 88, 317 to 383)
- agents/paper-miner.md (grep for network and injection terms only)
- commands/mine-writing-patterns.md (lines 1 to 70)

Verdict: low
