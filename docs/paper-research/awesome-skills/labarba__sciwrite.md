# labarba/sciwrite

URL: https://github.com/labarba/sciwrite
Commit: 5b2ef3b
License: CC BY 4.0 for the skill text and references, BSD 3-Clause for the Python tools (per batch list, LICENSE files present but not opened)
Category: Writing Quality & De-AI

Note on coverage: `ours.md` lists pattern headers and the lexicon, not most pattern bodies. "Not new" below means the header or lexicon matches. Where I could not confirm the body, I say so.

## What it is

A review skill for scientific manuscripts, built on Kristin Sainani's "Writing in the Sciences" method. `SKILL.md` runs six audit passes: clutter, verbs, sentence and paragraph architecture, terminology, numbers and citations, and summary paragraph structure. Two reference files hold the abstract procedure (Nature's move sequence) and per-section guidance. Its `evals/` folder holds planted-error test passages, an answer key, and trigger queries. Python tools run the evals through `claude -p`.

## Worth borrowing

- **Planted-error test passages with an answer key and decoys.** `evals/ANSWER_KEY.md` lists each planted problem with its location, pass, and expected severity. It also lists decoys that must not be flagged, such as a correct 89 percent and an acceptable methods passive. Check whether our fixtures already carry decoys. If not, the decoy list is the part worth copying into the rabbit-papers and rabbit-writes fixtures.
- **Sandboxed eval runs.** `tools/run_evals.py` starts each run in a fresh temp directory with `--no-session-persistence`, `--strict-mcp-config`, and a fixed `--allowedTools` list. Relevant to the `rabbit-rewrites` bench, which drives a model. Source: run_evals.py, `claude_cmd`.
- **Separate severity from content notes.** SKILL.md "Reporting findings" keeps suggestions about substance out of the CRITICAL, MAJOR, and MINOR scale, and caps content notes at three. Our `paper_check.py` already splits mechanical from reading findings, so this is a cap and a rule for the reading side, not a new split.
- **Summary move inventory with a severity split.** `references/summary-paragraph.md` Step 3 says a missing required move is CRITICAL and an out-of-order move is MAJOR. Its reason is that no reordering fixes a result that was never stated. Our abstract form has slots but no rule for severity. See the first missing item below.
- **Smothered-verb and redundancy lists.** Pass 1 and Pass 2 give exact pairs, such as "provides a review of" to "reviews", "completely eliminate" to "eliminate", and "currently underway" to "underway". Fixed lists are cheap to add to the lexicon.

## Anti-slop we are missing

- **Result-claim marker check in abstracts.** An abstract with no "We found", "Here we show", "We demonstrate", or "We report" has no result statement. Made-up example: an abstract that says what was studied and never what was found. Scanner: regex on the marker, which is exact and cheap. Source: summary-paragraph.md Step 3. Our abstract form lists "a result that is never stated" under Tells, but no check reads it.
- **Smothered verbs as a regex table.** "performs an analysis of", "conducts an assessment of", "makes an adjustment to". Made-up example: "We performed an analysis of the drag data." Scanner: exact pairs, with the repo's own caveat that field terms such as "polymerization" stay. Not in our `ours.md` headers. Check the lexicon before adding.
- **Dead-weight phrases we do not list.** "give rise to", "have an effect on", "on the basis of", "at the present time", "a majority of", "it is noteworthy that", "it should be emphasized that". Ours has "in order to", "due to the fact that", "in terms of", and "in the event that" in clarity_phrases. Source: section 1 of the Pass 1 table.
- **Redundant modifier pairs.** "future plans", "unexpected surprise", "completely eliminate". Scanner: fixed pair list. Source: Pass 1, redundancy extraction.
- **Dangling modifier at sentence start.** Made-up example: "Using a finite-volume method, the flow was solved." Scanner: model read only, since it needs a parse. Source: Pass 3.
- **Overloaded sentence.** Three or more independent clauses joined by "and", "but", "whereas", or "which". Scanner: a count of conjunctions and clauses. Rough, and a parser is better. Source: Pass 3.
- **Term drift from Methods to Results.** A defined term replaced by a synonym later, such as "obese group" becoming "heavier participants". Ours has "one name per concept" in `argument.md`, but no check. Scanner: needs a defined-term list from the Methods. Model read otherwise. Source: Pass 4, the Banana Rule.
- **Negation kept on purpose.** Its own rule says keep "not" when the negation is the finding, as in "the difference was not significant". This is a caution for any rule that rewrites "not" plus adjective. Source: Pass 1, negative constructions.

Not new: telephone-game citation audit (covered by `related-work.md`, "cite only what somebody has read"), keyword consistency across sections (`argument.md`, Consistency), abbreviation definition at first use (abstract form), and sentence-length variation (academic register already skips burstiness).

## Scripts and resources

- `skills/sciwrite/evals/ANSWER_KEY.md`: planted-error passages with severities and decoys. Worth reopening for fixtures.
- `skills/sciwrite/evals/BASELINE.md`: its own list of test flaws. Read before building our bench.
- `tools/run_evals.py`: isolated `claude -p` runs with a tool allowlist. A pattern, not code to copy.

## Leave behind

- **Nature specifics are venue rules, not ours.** The 200-word target, the citation rule, and the move budgets come from a 2019 Nature guide the repo cites but does not reproduce. I did not check the guide. Our `rabbit-papers` guardrail 5 says the venue outranks the skill and must come from the call. Use these only as labeled defaults.
- **Blanket passive rule.** The skill says passive is fine in methods but flags it everywhere else. Our academic register already handles this with `#55` (agentless passives). Do not adopt the blanket version.
- **Its own baseline is weak.** BASELINE.md reports 0.74 with the skill and 0.56 without, but tests 1, 2, and 6 never loaded the skill, and test 9 scores 9 of 9 in both configurations. The author admits both. The headline gain comes mostly from tests 4 and 5. Expect the same problem in any LLM-judged bench.
- **LLM judge.** Grading is a blind model judge, spot-checked by hand. The result varies with the judge. Our `rabbit-rewrites` bench should not rely on a model judge alone.
- **Trigger misses.** Sentence-level and single-pass requests with pasted text do not load the skill (BASELINE.md, tests 1, 2, 6). Our description work may have the same gap.
- **Course-sourced method.** The method comes from Sainani's Coursera course. The repo says the lectures are CC BY, so adapting them needs attribution. Our text should still be our own.

## Red flags

None seen. The eval runner calls `claude -p`, which runs a model with a tool allowlist. It makes no network call beyond the model CLI, and it writes only to a temp directory and its output folder. The README tells human readers to read a skill before installing it. No text addresses an AI reader.

## Read

Full: SKILL.md, references/section-guidance.md, references/summary-paragraph.md, evals/README.md, evals/BASELINE.md, evals/ANSWER_KEY.md, README.md. Partial: evals/evals.json (first 1,500 characters), trigger_train.json (first 800 characters), tools/run_evals.py, grade_evals.py, noise_stats.py (headers and key functions).

Verdict: medium
