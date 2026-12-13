# Yuan1z0825/nature-skills

URL: https://github.com/Yuan1z0825/nature-skills
Commit: 0f3ef4c
License: Apache-2.0 (LICENSE file)
Category: Skill Suites

## What it is

A suite of 24 skills (25 `SKILL.md` files) for Nature-style manuscripts, bilingual in Chinese and English. Routes cover drafting, polishing, reviewing, statistics, figures, citation and reference checks, response letters, literature download, and slide or patent output. Each skill has a manifest that maps task axes to reference fragments, so the agent loads only what a job needs. Most of the 461 markdown files are per-language READMEs and reference fragments.

## Worth borrowing

- Compare each reference field by field against the publisher record: author count and order, page range, article number, volume, and DOI. Rank the differences as critical, major, or minor. Source: `skills/nature-ref-verifier/SKILL.md`, step 3. Our `--lookup` only answers whether a record exists. Field-level diff is the gap.
- Run the cheapest check first: resolve each DOI, then compare the returned title with the entry. A DOI that returns not-found is wrong, and a DOI that resolves to a different title is a one-digit error. Source: same file, step 2.0.
- When a journal volume year and a DOI year disagree, trust the volume year. A DOI number can encode the submission year. Source: `skills/nature-ref-verifier/references/common-patterns.md`, section 1. Checkable against Crossref metadata with no model.
- Flag a five-or-more-author entry that lists only the first three or four names. Source: same file, section 2. Script-checkable from the author count in the record.
- Check that a statistic repeated in the Results text and in a figure caption matches. Source: `skills/nature-polishing/references/core/failure-modes.md`, "claim repetition across Results and captions." A script can match repeated numbers across sections. Our `paper_check` covers abstract-to-body numbers only.
- Name "revision accretion" as its own failure. Reviewer-driven text gets appended and the redundant prose stays. Source: same file. Our `revise` guard detects lost facts. It does not detect text that only grew.
- Build a terminology ledger on first contact and enforce its canonical forms across the manuscript. Source: `skills/nature-polishing/SKILL.md`, step 4 and the cross-cutting check. Our `argument.md` asks for one name per concept, but no tool checks it.

## Anti-slop we are missing

Nothing new that I can show. I did not open `phrasebank-playbook.md` or `nat-comms-2025-diction.md`, which are the likely places for a diction list, so I have nothing to say about them.

## Scripts and resources

- `skills/nature-ref-verifier/references/common-patterns.md`: the error catalog for reference checks. Worth reopening for the rules in the borrowing list.
- `skills/nature-downloader/scripts/batch_download.mjs`: the download orchestrator. Not opened.
- `skills/nature-figure/scripts/validate_figure.py`: a figure validator. Not opened.

## Leave behind

- The 24-skill scale and the per-language duplicate READMEs. We are one engine.
- "Nature-style" defaults distilled from published papers. The repo says they are not official policy. Our guardrail 5 says the venue's current rules govern, and we should not present a style distilled from other authors as a norm.
- The self-reported measurement in the reference skill, that 7 of 9 errors in one 35-item run were DOI faults. It is unverified and should not be cited.
- Chinese-only and not carried over: CNKI and Wanfang routes, the similar-character name errors (for example 廷 and 延), and the rule that Chinese DOIs are not in Crossref. The English checks above carry over.
- The README promotes a paid community and a founder profile. Not an injection, but it is promotion inside the docs.

## Red flags

- `skills/nature-downloader/SKILL.md` tells the agent to try the visible checkbox once on a ScienceDirect robot check and on a managed Turnstile. It also defines a status for a CAPTCHA or slider "solved by the skill." Completing bot checks is on our prohibited list. Do not adopt.
- The same file tells the agent to reuse the user's logged-in Chrome and CNKI session. Reusing session state from the user's browser is the same pattern as the jxtse browser fallback. The file does say not to export cookies or bypass paywalls, DRM, or two-factor authentication, and that is the right line.
- A pattern scan of all `SKILL.md` files and scripts found no instruction-override text. Telemetry-like words appear in `nature-figure/scripts/validate_figure.py` and in two test files, and I did not read those.

## Read

- `README_EN.md` (first 1,500 characters)
- `skills/nature-writing/SKILL.md` (first 5,000 characters)
- `skills/nature-ref-verifier/SKILL.md` (first 3,500 characters, and the last 3,000)
- `skills/nature-ref-verifier/references/common-patterns.md` (first 3,000 characters)
- `skills/nature-polishing/SKILL.md` (first 2,500 characters)
- `skills/nature-polishing/references/core/failure-modes.md` (first 2,500 characters)
- `skills/nature-downloader/SKILL.md` (first 2,500 characters, plus a search for access terms)
- Pattern scan over every `SKILL.md`, `.py`, and `.sh` file (search only, nothing read in full)

Verdict: medium
