# MetaQiu/Trivium

URL: https://github.com/MetaQiu/Trivium
Commit: 2c89d26
License: none in the repo root (two bundled dependency folders carry their own LICENSE files)
Category: Academic Writing & Drafting

## What it is

A Claude Code skill that drafts each paper paragraph with three models (Claude, Codex CLI, Gemini CLI), merges the drafts, runs a review and validation round, revises in three tracks (content, polish, de-AI), and votes until the models agree. Two Python bridges call the external CLIs. The README is bilingual, and the skill prompts and templates are English.

## Worth borrowing

- A two-step review. Reviewers first list issues, then every issue goes back to all reviewers for an accept or reject vote, and only issues with at least two accepts survive. This cuts false positives in a way a single review pass cannot. Our `rabbit-papers` review mode runs one fresh subagent and relays its findings. A per-finding accept or reject pass would fit there. Source: `templates/review_validate.md` and `README.md`, "Unified Review with Explicit Validation."
- A fixed order of revision passes: content fixes first, academic polish second, de-AI rewrite last, each reading the previous output. The de-AI step is told to leave a passage alone when it already reads naturally. Our `revise` mode has no stated pass order. Source: `templates/revision_track_a.md`, `revision_track_b_polish.md`, and `revision_track_b_deai.md`, Constraint 4.
- A rule that the reviewer reports only problems that block comprehension, and drops "could be better" suggestions. Our `rabbit-papers/references/review.md` grades severity by effect on the decision, which covers most of this. The Trivium threshold is a useful wording for the review prompt. Source: `templates/review_research_soundness.md`, Constraint 1.

## Anti-slop we are missing

- A sentence that opens with a bare "This" or "It" and a verb, with no noun after the demonstrative. Example, made up for this note: "This shows that the estimator is consistent." The fix is "This result shows." A regex over sentence starts finds it. We have no check for it. Source: `templates/structure_guide.md`, "Pronoun Management."
- Light-verb nominalizations. "We performed an analysis of the results" should be "We analyzed the results." A regex on `(conducted|performed|carried out|made) (an?|the) \w+(tion|ment|sis)` would catch most cases. Our lexicon has "made a decision" but not "conducted an" or "performed an." Source: `templates/structure_guide.md`, Principle 6.
- Filler phrases "a number of" and "in the context of." Neither is in `scripts/lexicon.json` (a case-insensitive search of `skills/rabbit-writes/scripts` finds neither). Both are scriptable. Source: `templates/structure_guide.md`, "Filler Phrase Replacements."

Covered already, so not new: most of the 24-item de-AI list in `templates/revision_track_b_deai.md`. For example, false ranges are already in `references/patterns.md`.

## Scripts and resources

- `scripts/paper_workflow.py`: the coordinator for the external CLI calls. I read the first 150 lines only (config loading, prompt formatting, and the Codex and Gemini callers). It writes each prompt to a file to avoid command-line limits, which is a sound pattern.
- `templates/revision_track_b_deai.md`: the 24-pattern de-AI prompt with a before and after for each entry. Useful as a cross-check against `patterns.md`, not as a new source.
- `deps/*/scripts/*_bridge.py`: the bridges. Not opened.

## Leave behind

- The README says the workflow exists so a paper "has passed the quality bar of the most widely used AI reviewers." That is writing to satisfy a judge that will read the paper, which runs against our guardrails and against the aim of `rabbit-papers` review mode. Do not adopt the goal, only the mechanics.
- None of the templates I read says the manuscript is data. The draft text goes straight into prompts for three models with no instruction to ignore instructions inside it. Our guardrail 4 in `rabbit-papers` covers this, and this repo does not.
- The consensus vote requires Codex and Gemini to approve. A model vote on prose quality is not a check. It is three models agreeing, and the README does not measure how often that agreement is right.
- Hardcoded proxy at `127.0.0.1:7890` in `config.json`, enabled by default for Gemini calls. Harmless on a laptop, wrong anywhere else.
- The three-agent setup needs three paid CLIs. Not a fit for us.

## Red flags

- Sends the user's code and draft text to OpenAI and Google through their CLIs. The README says so, but a user writing an unpublished paper should decide that on purpose. Not a hidden call.
- `SKILL.md` runs a Python one-liner through the `!` shell-expansion syntax when the skill loads, to find its own install path. It only checks for a `SKILL.md` file and prints a path, so it is benign, but it is code run at load time.
- No injection text found in the templates or the skill. The manuscript-as-data gap above is an absence, not an instruction.

## Read

- SKILL.md (full)
- README.md (full)
- templates/revision_track_b_deai.md (full)
- templates/review_research_soundness.md (full)
- templates/review_validate.md (full)
- templates/review_unified.md (full)
- templates/structure_guide.md (full)
- scripts/paper_workflow.py (first 150 lines only)

Verdict: low
