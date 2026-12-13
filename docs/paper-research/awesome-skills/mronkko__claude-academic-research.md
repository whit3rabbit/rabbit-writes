# mronkko/claude-academic-research

URL: https://github.com/mronkko/claude-academic-research
Commit: 9f4c4c1
License: MIT (LICENSE file, copyright 2026 Mikko Ronkko)
Category: Skill Suites

## What it is
A Claude Code kit for management and organizational research, built around Zotero, a systematic-review pipeline, and a critic loop. Skills cover academic prose, citation verification, a "critic-loop" that runs parallel critic subagents over a manuscript, fact checking, and a reviewer-suggestion tool with named editorial profiles. Read in parts: `academic-style`, `verifying-citations`, `critic-loop` (concession and frame-lock sections), `fact-check` (headings), `empirical-integrity` (headings), `manuscript-revision`, and the editorial reviewer-suggestion skill.

## Worth borrowing
- Cross-mention consistency for citations (skills/verifying-citations/SKILL.md, "Multiple mentions of one source"). Each mention of a source is classified on its own, then the set is checked for one paper cited as X in one place and not-X in another, or with a different magnitude. Our `paper_check.py` resolves whether a key exists but never compares what a paper is said to show across mentions. This catches a class of error that per-sentence checks miss. Belongs in the review mode, and it needs the claim text, so it is a model task, not a script.
- Escalation triggers for evidence (verifying-citations, "Always-escalate triggers"). Quoted passages, specific statistics, method details, and subgroup findings need the full text, because abstracts paraphrase and rarely carry the numbers. Our `argument.md` says never fill an evidence cell from memory, but it does not say which claim types an abstract can support. Add a short table: abstract is enough for a headline finding, full text for a quote, a number, or a method.
- Concession rules for review findings (critic-loop, "Concession Threshold Protocol"). A critic's major item can be rejected only on a checkable refutation or an explicit scope decision from the author. "Deferred" needs a named blocker. Our `review.md` says new evidence removes a finding and insistence does not. The deferred-needs-a-blocker rule is new and fits the revise and review modes.
- Frame-lock check (critic-loop, "Frame-lock detection"). If two rounds raise only wording and method detail, and no reviewer asks whether the research question or unit of analysis is right, flag it once and ask the author whether the frame is deliberate. Our `review.md` has no pass that questions the frame. Add one line to the review checklist.
- Claim-strength by design (skills/academic-style/SKILL.md, "Hedging calibration"). Cross-sectional data gets "associated with", and only a well-identified design gets causal verbs. Our strength ladder in `argument.md` already does this. Confirmation, not a gap.
- Two-read paragraph test (academic-style, "Paragraphs and sentences"). Read the first sentence alone to see whether it states what the paragraph shows, then read the paragraph without its last sentence to see whether anything is lost. Cheap and useful for the draft mode.

## Anti-slop we are missing
- Nominalized light verbs (academic-style, "Line editing"). "Conducted an evaluation of" becomes "evaluated" and "made a comparison" becomes "compared." Our `clarity_phrases` lists "made a decision" and "make a decision", but not the general pattern of light verb plus a noun derived from a verb. Scriptable as a short list of light verbs (conduct, make, perform, carry out, provide) followed by a -tion, -ment, or -ance noun. Example made up for this note: "We performed an assessment of the models." Source: academic-style/SKILL.md.
- Acronym defined on first use (academic-style, "Terms and acronyms"). A checker can flag an all-caps token used before its parenthesized definition. Our `abstract.md` says an undefined abbreviation fails a search result, but nothing in `paper_check.py` checks it. Scriptable for the most part, with a list of exempt tokens.
- A paragraph over 200 words, or a body sentence over 45 words (academic-style). A length check. Scriptable as a P2 advisory. Our `rhythm and uniformity` pattern (#52) is about sentence spread, not paragraph size.

## Scripts and resources
- `skills/verifying-citations/SKILL.md`, "Classification scheme" table (VERIFIED, MINOR, MAJOR, UNVERIFIABLE). Overreach is a separate class from fabrication, which our checker does not separate. Worth borrowing the split.
- `skills/critic-loop/SKILL.md`, lines 236 to 268 (concession rules) and 269 to 284 (frame-lock).
- `skills/academic-style/SKILL.md`, "Paragraphs and sentences" and "Red flags."

## Leave behind
- The reviewer-suggestion tool (editorial-tools/skills/suggesting-reviewers) stores h-index, publication counts, and career stage for each named academic, and its profiles include `career_signals`. Our rule is to score no one on prestige, and this data exists to do that kind of matching. Do not port it.
- The critic loop runs four parallel critic subagents per round. I did not check whether it caps the number of rounds. Expensive for a plugin, and it is a judgment loop that a script cannot check.
- Pipeline and Zotero wiring (`scripts/pipelines`, `enrich_pdfs.py`) is tied to one setup and needs a live library.
- Empirical-integrity asks that every number in prose come from an inline expression on a generated results file. The idea is sound for Quarto and R. For LaTeX the equivalent is generated macros from a results file, which our checker does not require. Note it, but it is a workflow change for the author, not a check we can add.

## Red flags
- The reviewer-suggestion rosters (editorial-tools/skills/suggesting-reviewers/rosters/orm/profiles/, one file per named academic) hold real people's names, ORCID iDs, OpenAlex IDs, publication counts, and h-index values. This is personal data compiled about named individuals across sources. I opened one profile (cole.md) to confirm the fields and did not copy any of its content. Do not reuse these profiles.
- `skills/zotero-operations`, `skills/systematic-review`, and the `scripts/pipelines` fetchers call external services (Zotero, OpenAlex, publisher full-text sources). This is their stated function, not an injection. Our `--lookup` sends identifiers only, and these send more.
- No injection text found in the files read. A search for ignore-previous phrasing, AI-reader addressing, and network commands found only the pipeline code above.

## Read
- skills/academic-style/SKILL.md (full)
- skills/verifying-citations/SKILL.md (headings, lines 18 to 40, 73 to 103)
- skills/critic-loop/SKILL.md (headings, lines 236 to 284)
- skills/fact-check/SKILL.md (headings only)
- skills/empirical-integrity/SKILL.md (headings, lines 1 to 5)
- skills/manuscript-revision/SKILL.md (lines 1 to 20)
- editorial-tools/skills/suggesting-reviewers/SKILL.md (lines 1 to 12)
- editorial-tools/skills/suggesting-reviewers/rosters/orm/profiles/cole.md (first 12 lines, for the data fields only)
- grep for injection and network terms across the repository

Verdict: medium
