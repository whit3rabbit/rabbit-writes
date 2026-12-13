# citrus-bit/anaxa

URL: https://github.com/citrus-bit/anaxa
Commit: d57c708
License: MIT (LICENSE, Copyright 2025 Bytedance Ltd. and/or its affiliates, plus DeerFlow and MedrixFlow authors)
Category: Autonomous Research Systems

## What it is

A research agent platform forked from ByteDance's DeerFlow, with a `skills/public/` set of about 40 skills. Most skills are unrelated to papers (video, podcast, slides, deploy). The paper-relevant ones are `nature-polishing`, `nature-figure`, `ai-research-writing`, and a citation audit in the backend. Those four are what I read.

## Worth borrowing

- **A machine-checked claim map.** The audit reads a claim-evidence JSON and fails four kinds of entry. The first has no evidence or a status of unsupported, contradicted, or missing. The second is an experimental claim (accuracy, baseline, ablation, outperform, and similar terms) backed only by literature, with no experiment evidence type. The third is a simulated result with no simulation disclosure field. The fourth is a map entry whose text no longer appears in the manuscript, which the audit reports as stale rather than active. Why it helps: our `argument.md` claim map is a table a person reads, with no check that it still matches the draft. File: `backend/packages/harness/medrix_flow/utils/citations.py`, `_claim_support_issue_texts` and `find_unsupported_and_stale_claims` (lines 274 to 328).
- **Share of uncited paragraphs as a number.** A paragraph of at least 80 characters with no `\cite` counts as uncited, and the audit reports the ratio against a threshold. Why it helps: a mechanical version of our "unanchored" idea for related work and introduction, which our checker does not count. File: `citations.py`, `citation_paragraph_stats` and the violation at line 460.
- **A statistics legend with fixed fields.** For each quantitative panel: n, biological and technical replicate definitions, centre, spread, test, correction, p-value display, and the source-data file. For model figures, add the split, seeds or folds, metric definition, and baseline. Why it helps: our `figures-tables.md` says to show the spread and define abbreviations, but does not name the fields. File: `skills/public/nature-figure/references/qa-contract.md`, Statistics legend minimum.
- **Reader's order for the abstract and introduction.** A reader asks, in order: is this relevant, what is new, do I trust it, can I reuse it, what are the boundaries. Check that the opening paragraphs answer them in that order. Why it helps: a concrete test our `abstract.md` and `introduction.md` do not state. File: `skills/public/nature-polishing/SKILL.md`, section 2.
- **Hourglass check for the discussion.** The discussion should widen back to the field after a narrow introduction. Why it helps: our `discussion.md` says what to write but not the shape. File: `skills/public/nature-polishing/SKILL.md`, section 3.
- **Extract propositions before rewriting.** For a draft that is not in English, state the core propositions first and rebuild the logical links, rather than translating clause by clause. Language neutral in substance. File: `skills/public/nature-polishing/SKILL.md`, Chinese-to-English mode.

## Anti-slop we are missing

- **Vague methods filler.** Phrases such as "under standard conditions," "using routine methods," "data were analyzed statistically," "differences were significant," "samples were randomly assigned," and "the method was validated." A script can flag them from a fixed list, and each one needs a concrete replacement from the author. Source: `skills/public/nature-polishing/SKILL.md`, Materials and Methods. I could not find this list in `ours.md`.
- **Interpretation verbs in the results.** Words such as "may reflect," "suggests that," "could indicate," and "is likely due to" in a results paragraph. A script can flag them in the results section, and a reader decides whether the sentence is really interpretation. Source: `skills/public/nature-polishing/SKILL.md`, Results vs Discussion sentence types. This is the mechanical side of our "interpretation smuggled into results" tell in `research-paper.md`.
- **Tool-process residue.** Strings such as "bibliography keys are synchronized," "as an AI," and "I can't" left in manuscript text. Source: `citations.py`, `find_author_notes` (lines 360 to 373). Our catalog covers chat residue in general, so this is a narrower gap: the exact phrases a citation tool leaves behind.

## Scripts and resources

- `backend/packages/harness/medrix_flow/utils/citations.py`: the claim-map and citation checks. Reopen if we build a claim-to-evidence JSON.
- `skills/public/nature-figure/references/qa-contract.md`: the pre-submission figure checklist and the legend fields. Reopen for `figures-tables.md`.
- `skills/public/nature-polishing/references/style-guardrails.md`: an overclaim list (prove, conclusively, unprecedented, best, superior, first) with safer swaps (show, suggest, to our knowledge). Most of these words are already in our lexicon, but the swap table is a useful repair aid.

## Leave behind

- The citation audit hard-codes a minimum reference count and a recent-reference floor that is measured from the current year. Those numbers belong to a venue, and our guardrail 5 says the venue outranks the skill.
- The nature-polishing skill builds its main strategy from course-note PDFs and an Academic Phrasebank PDF that are not in the repository. The repo's MIT license does not settle the rights to phrase families taken from them. Do not copy the phrase lists without checking.
- Most of the repository (video, podcast, slides, frontend design, deployment) has nothing to do with papers.
- The `nature-figure` skill points at journal guidance URLs that change each year. Its own text says to verify them before submission.

## Red flags

- None seen in the files I read. The writing skills tell the agent to keep unpublished manuscripts away from public models, which is the right rule.
- Not opened: `backend/packages/harness/medrix_flow/skills/installer.py` and `security_scanner.py`. They install third-party skills, so they matter if we ever copy the loader.

## Read

- `skills/public/nature-polishing/SKILL.md`
- `skills/public/nature-polishing/references/style-guardrails.md`
- `skills/public/ai-research-writing/SKILL.md`
- `skills/public/ai-research-writing/THIRD_PARTY_NOTICE.md`
- `skills/public/nature-figure/references/qa-contract.md`
- `backend/packages/harness/medrix_flow/tools/builtins/citation_audit_tool.py`
- `backend/packages/harness/medrix_flow/utils/citations.py` (constants at lines 13 to 50 via grep, lines 274 to 384, and lines 495 to 540, with the rest seen only as a function list)

Not read: `nature-polishing/references/phrasebank-playbook.md`, `section-moves.md`, and `writing-strategy.md`, the rest of `nature-figure/`, `empirical-research-methods/`, `academic-deep-research/`, the `chart-visualization/` set, and the installer and scanner code.

Verdict: medium
