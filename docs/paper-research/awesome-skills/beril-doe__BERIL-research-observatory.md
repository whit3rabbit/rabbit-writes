# beril-doe/BERIL-research-observatory

URL: https://github.com/beril-doe/BERIL-research-observatory
Commit: a75fa58
License: GNU AGPL v3 (copyleft, so no text is copied)
Category: Discipline-Specific Packs

## What it is
Microbial Discovery Forge, an AI co-scientist platform for a bacterial genomics data lakehouse. It has about 90 project folders with notebooks, reports, and automated reviews, plus a reviewer prompt set and provenance code. About 880 markdown files and 820 MB, so I read the review and claims parts only.

## Worth borrowing
- Refutation pass per key finding, with a fixed verdict set. Each finding gets one named disconfirming check, one contradicting paper or search terms, and a verdict of `holds`, `holds-with-caveats`, `needs-replication`, `undermined`, or `unverifiable`. The prompt says "couldn't find disconfirming evidence" is a real result, not a pass. Why: `rabbit-papers` review mode gives fix, experiment, or keep, with no check that each claim was tried. Source: `.claude/reviewer/REFUTATION_PROMPT.md`.
- Machine-resolved evidence pointers. `docs/claims-json-schema.md` maps each claim to typed pointers (notebook cell, query, figure, paper). A checker marks each pointer `resolved`, `unresolved`, `invalid`, or `not-checked`. Paths must stay inside the project, including after a symlink resolves, and only resolved local artifacts count as support. Why: `paper_check.py` resolves `\cite` and `\ref`, but nothing resolves a claim to the file or cell that produced it. Source: `docs/claims-json-schema.md`, "Evidence and resolution."
- Strength words checked against evidence count. `confidence_mismatch` flags a `high` or `medium` claim that lacks several resolved, separate evidence streams. Why: `argument.md` picks the verb from the evidence, but nothing compares the written verb to the number of supporting artifacts. Caveat from the repo itself: stream labels are the author's, so the check is advisory. Source: `docs/provenance-and-trust.md`, pillar 1.
- Scope of the claim checked against headings. The reviewer checks that the realized sample is stated as a fraction of the nominal source, and that headings do not generalize past it. Its reason: a heading is what gets quoted. Why: `argument.md` asks for scope words inside the sentence, not for a scope line against the title. Source: `.claude/reviewer/SYSTEM_PROMPT.md`, "Findings Assessment."
- Disclosed versus undisclosed exploration. A log records analysis code written while the plan had no approval, with the plan hash at that moment. The rule: an undisclosed unplanned analysis presented as pre-registered is the finding, and disclosed exploration is not. Why: `rabbit-papers` has no pre-registration concept. Keep this for if a paper claims one. Source: `.claude/reviewer/SYSTEM_PROMPT.md`, item 3.
- Competing hypotheses ranked by surviving a check, never by novelty. Source: `.claude/reviewer/REFUTATION_PROMPT.md`.
- Conditional checks. The evaluation checklist says not to hunt for train/test leakage where nothing was fit, and to say so briefly. Source: `.claude/reviewer/EVALUATION_INTEGRITY.md`. Partly in our cs-ml pack.

## Anti-slop we are missing
- Nothing new in pattern terms. The automated review opens with "exceptionally well-executed" and calls the project "a model BERDL research project." Our tier3 list and promotional patterns already cover those words, so the gap is the review frame, not the vocabulary.

## Scripts and resources
- `.claude/reviewer/REFUTATION_PROMPT.md`: the verdict set and output format. Worth reopening.
- `.claude/reviewer/EVALUATION_INTEGRITY.md`: conditional checklist by analysis type.
- `docs/claims-json-schema.md`: pointer resolution states.
- `.claude/agents/hypothesis-critic.md`: a read-only critic with no Write or Edit tool. Our review subagents could be restricted the same way.

## Leave behind
- Biology-specific checks (phylogenetic independence, database ascertainment bias). Right for them, not for us.
- Many projects carry automated review files (REVIEW, ADVERSARIAL_REVIEW_1 to 9, PLAN_REVIEW). Their number says nothing about quality.
- Tied to a hosted lakehouse, an ORCID login, and a relay. Not portable.

## Red flags
- Telemetry, opt-in. `.claude/settings.json` runs Langfuse hooks on each session. They send traces only when `TRACE_TO_LANGFUSE` is true, and each upload carries a user id tied to the author. The provenance record also stores the author's ORCID and shell user name. Off by default, but a reader should know before turning it on.
- No injection text found. A regex scan of markdown, Python, shell, and JSON files matched only ordinary words such as "silently" in code comments.

## Read
- `README.md` (first ~1800 characters)
- `.claude/reviewer/EVALUATION_INTEGRITY.md` (first ~2600 characters)
- `.claude/reviewer/SYSTEM_PROMPT.md` (first ~6000 characters)
- `.claude/reviewer/REFUTATION_PROMPT.md` (first ~4600 characters)
- `.claude/agents/hypothesis-critic.md` (first ~1200 characters)
- `docs/claims-json-schema.md` (first ~2800 characters)
- `docs/provenance-and-trust.md` (first ~2800 characters)
- `projects/annotation_gap_discovery/MANUSCRIPT.md` (opening and a word count)
- `projects/annotation_gap_discovery/REVIEW.md` (opening)
- `.claude/settings.json`, `.claude/hooks/langfuse_hook.py`, `.claude/hooks/langfuse-run.sh` (search hits only)
- `LICENSE` (opening)
- Not read: `PLAN_REVIEW_PROMPT.md`, `commands/berdl-refute.md`, `docs/literature-review.md`, most project folders

Verdict: medium
