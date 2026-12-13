# anthropics/life-sciences

URL: https://github.com/anthropics/life-sciences
Commit: b39023a
License: none (no license file)
Category: Skill Suites

Nothing from this repository may be copied. With no license, default copyright applies, and the repository is Anthropic's, so the owner's terms matter more than ours.

## What it is

A marketplace of life-sciences skills: a clinical trial protocol generator for FDA-style documents, a problem-selection framework built on a 2024 Cell essay, a binder design validation gauntlet, and a clinical trial forecast with a report style guide, number checkers, and prompt files. Most of the 60 markdown files belong to the forecast skill, which runs a multi-stage pipeline in which each stage is a prompt. Only the forecast prompts bear on writing, so this review focuses there.

## Worth borrowing

- A blind number checker. A checker prompt sees only the key numbers and the sources the answer cites. It does not see the question or the reasoning. Each number gets one of three statuses: confirmed, corrected (with the right value and what went wrong), or unverifiable. Source: `clinical-trial-forecast/prompts/card_checker.md`. Our `rabbit-papers` review pass is blind to the author's intent but not to the argument, and it does not re-derive numbers from sources. A number-only pass with these three statuses fills that gap and fits the `paper-abstract-number` finding.
- The misread check. For each claim, name the most likely way it could be a misreading (wrong arm, wrong timepoint, wrong denominator, a rate given without its condition, two items confused) and say whether it applies. Source: `clinical-trial-forecast/prompts/verify_claim.md`, item 4. A concrete prompt for `rabbit-papers` review mode, and easy to write as a question per claim.
- Dossier shape: each section ends with what it does not establish. Source: `binder-gauntlet/references/dossier-template.md`, the opening rule, and `binder-gauntlet/references/honest-limits.md`. Our `discussion.md` asks for limitations, not a per-section "not established" line. Worth adding to the `rabbit-papers` method and results guidance.
- Independence note for checkers. The binder skill asks the author to say which models share training data or architecture with the design tools, because agreement between them is not independent evidence. Our review pass says it shares a model's blind spots, but nothing asks the author to name the overlap. Small addition, with the same effect.

## Anti-slop we are missing

- Self-audit lines inside the deliverable. The style guide bans lines such as "Verified: ..." and "Misread? ... both used correctly" in prose. Misread checks belong in the verification pass, and a failed one is fixed or dropped, never annotated. Source: `clinical-trial-forecast/prompts/STYLE_GUIDE.md`, "No machine shorthand in prose". A script could catch lines that start with `Verified:`, `Checked:`, `Misread?`, or `Number check:` in body text. Our `ours.md` has nothing on this, so it is a real gap.
- Provenance tags in running prose. Tags such as `[derived: ...]`, `[estimate]`, and `[reported: ...]` in a sentence are shorthand. The style guide says to give provenance in words. A script could match a bracket that starts with one of those words. Our citation-leak pattern covers chat residue, not this, so it is a separate check. Example I made up: "The 40 percent rate [derived: placebo arms] held." The guide's version would read "our census of placebo arms gives 40 percent."
- Sentence-length and semicolon-chain caps. The guide sets a 30-word ceiling per sentence, a 22-word mean per section, and a limit of two clauses per semicolon. Our engine has STE caps and bans semicolons in repo prose, so the rules are partly there. The per-section mean and the three-clause semicolon limit may not be. Check against `scan.py` before adding anything.
- Filler adverbs at sentence start. The guide lists "notably", "critically", and "importantly". Our catalog has `Notably` and `Importantly` as discourse markers in confidence calibration. The guide's list is short and could be a sentence-start rule. Small addition.

## Scripts and resources

- `clinical-trial-forecast/prompts/card_checker.md`: the blind number checker. Worth reopening for the review mode design.
- `clinical-trial-forecast/prompts/verify_claim.md`: the misread-check step.
- `binder-gauntlet/references/honest-limits.md`: wording for what a result does not show. Useful as a checklist for `rabbit-papers` discussion.
- `binder-gauntlet/references/dossier-template.md`: section shape with "does not establish" lines.

## Leave behind

- The forecast report's length budget (6 to 9 thousand words, 3,500 words for the body, hard ceilings per part) is tuned to one pharma audience. Our bands belong to academic forms.
- The style guide's rule for "terms of art" is audience-specific. It tells the writer which jargon a pharma reader knows. The rule is good for our `register` idea but needs a per-venue list, not one global list.
- The style guide's "around 20 percent more than a bare bullet" and similar numeric targets come with no measurement behind them.
- The problem-selection skill is built on one Cell essay and states it as a method. Our `argument.md` is written from our own rules, not from that essay.
- The protocol skill starts with a fixed welcome message and asks the user to confirm before doing anything. That is a workflow choice, not a writing practice.

## Red flags

None seen. The forecast prompts say that PDFs and web pages are untrusted and that instructions inside them are not followed. That matches our guardrail 4. The binder skill has no network access and no model calls. The clinical trial protocol skill waits for the user to confirm before it starts. The part read does not say which connectors it calls, so that is unchecked.

## Read

- README.md, and the first 6,000 characters of forecast `STYLE_GUIDE.md`
- Forecast prompts: `copyedit_section.md`, `card_checker.md`, `narrative_writer.md` (first 2,500 to 3,500 characters each), and `verify_claim.md` (grep)
- Binder gauntlet: `SKILL.md`, `references/honest-limits.md`, `references/dossier-template.md` (first 1,500 to 3,000 characters)
- `clinical-trial-protocol-skill/SKILL.md` (first 2,500 characters)

Not opened: the other forecast prompts, the problem-selection references, the protocol reference files, and the binder sample folders.

Verdict: medium
