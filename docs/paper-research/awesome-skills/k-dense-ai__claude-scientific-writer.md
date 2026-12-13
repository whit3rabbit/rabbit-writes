# k-dense-ai/claude-scientific-writer

URL: https://github.com/k-dense-ai/claude-scientific-writer
Commit: 9820740
License: MIT (LICENSE file, copyright 2025-2026 K-Dense Inc.)
Category: Skill Suites

## What it is
A large scientific-writing kit (659 markdown files) with a workflow skill for manuscripts, a peer-review skill, a research-assessment skill, and many tool skills (slides, posters, PDF, DOCX, image generation). Its core is a gated workflow: a source manifest, a claim-to-evidence map, consistency checks, a reporting-guideline coverage file, and human sign-off before submission. Read in depth: `scientific-writing`, and parts of `peer-review` and `scholar-evaluation`. The tool skills were skipped as out of scope.

## Worth borrowing
- Evidence binding with a named verifier and a date (skills/scientific-writing/SKILL.md, "Evidence binding" and step 3). A claim maps to source IDs, and a human records who opened the source, confirmed the locator, and when. Our `claims` table in `argument.md` has an evidence column but no verified-by or verified-on field. Add two columns to the map so a "supported" status cannot be set by the model alone. Our guardrail 1 covers invention, not verification.
- Narrow the claim before asking for new work (skills/peer-review/SKILL.md, step 9). A request for new work must be needed for a central claim and in proportion to scope. Offer narrowing, a sensitivity analysis, correcting the text, or limitation wording first. Our `review.md` gives "needs an experiment" as a status but no order of preference. Put the cheaper options first.
- Revision triage (skills/scientific-writing/SKILL.md, "Revision and peer review"). Classify each requested change as editorial, scientific, statistical, policy, or unresolved, then re-run every audit the change touches. Our `revise` mode runs the `--against` guard only. It needs the classification step before any edit. This matters when rebuttals arrive, which `rabbit-papers` defers.
- Structured reviewer comments (skills/peer-review/SKILL.md, step 9). Each comment carries location, observation, evidence or criterion, why it matters, and requested action. Our `review.md` table has Where, Objection, Severity, and Status but no "why it matters" or "requested action." Small change, and the added fields make the finding usable by an author.
- Missing is not zero (skills/scholar-evaluation/SKILL.md, step 5). A criterion is rated, missing, or not applicable, and a missing value is never coded as a low score. Our checks already separate `[MISSING]` from pass, so this is confirmation.

## Anti-slop we are missing
Nothing new. The writing rules here are about fabrication and disclosure, not about the surface patterns that `scan.py` catches.

## Scripts and resources
- `skills/scientific-writing/SKILL.md`, "Confidentiality" (lines 23 to 36). The rule that removing obvious names is not de-identification. Worth copying into the double-blind section of `packs/cs-ml.md` in our own words.
- `skills/scientific-writing/SKILL.md`, "Current policy caution" (lines 295 to 301). A note that a retired policy document must not be described as current. Matches our guardrail 5 on venue rules.
- `skills/peer-review/SKILL.md`, "Keep channels separate" (lines 238 to 244). Comments to authors and confidential comments to the editor are separate, and ordinary criticism never goes only in the confidential note. Keep for when rebuttal support lands.

## Leave behind
- The bundled scripts (`check_consistency.py`, `audit_claims.py`, `lint_manuscript.py`, `validate_manifest.py`) are a large JSON-manifest pipeline. We have a working guard in `paper_check.py` and `verify.py`, and a second manifest format would duplicate it.
- The `references/` directory relies on its own IDs such as `SW-S20`. Heavy for a plugin that should stay small.
- The scoring rubric in `scholar-evaluation` (anchor scores and uncertainty bands) is a rating system. Our `rabbit-papers` deliberately gives no score.
- The "submission_ready" flag and the "remove the draft banner" step are workflow gates that a plugin cannot enforce.
- The COPE and ICMJE currency notes are dated to 2026 and cite sources I did not check.

## Red flags
- `skills/literature-review/SKILL.md` line 224 has an install step that pipes a remote script into a shell (`curl -fsSL https://parallel.ai/install.sh | bash`). I did not run it. Do not copy this pattern into our docs.
- `skills/generate-image/SKILL.md` line 229 sends reference images to a third-party API (OpenRouter). The file warns not to send unpublished or patient data. The warning is the right one, and the send is a designed feature, not an injection.
- No injection text found in the files read. A search for ignore-previous phrasing and AI-reader addressing returned only guardrail wording.

## Read
- skills/scientific-writing/SKILL.md (read in parts: lines 21 to 72, 124 to 141, 172 to 212, 245 to 300, headings for the rest)
- skills/peer-review/SKILL.md (headings, lines 209 to 245)
- skills/scholar-evaluation/SKILL.md (header, lines 1 to 12, 63 to 79, 168 to 180, headings)
- skills/scientific-critical-thinking/SKILL.md (headings only)
- skills/literature-review/SKILL.md (line 224, the install step)
- skills/generate-image/SKILL.md (lines 229 and 291)
- scripts/README.md (line 157, grep only)
- .claude/WRITER.md and the other large files were not opened

Verdict: medium
