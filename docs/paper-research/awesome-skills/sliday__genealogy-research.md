# sliday/genealogy-research

URL: https://github.com/sliday/genealogy-research
Commit: eefc648
License: MIT (LICENSE)
Category: Discipline-Specific Packs

## What it is
A Claude skill for family history research. It reads scans and transcriptions, keeps a source-evidence vault, runs a GPS-style (Genealogical Proof Standard) status scheme on each conclusion, and checks GEDCOM files. Its evidence model is the part worth our attention. The genealogy content does not carry over.

## Worth borrowing
- Count independent chains, not citations. Copies, mirrors, indexes, transcriptions, reprints, and derivative trees of one original share one `independence_group`. Two URLs are not two confirmations, and a second OCR or AI reading of the same scan is still one chain. Our `literature-review` form names "every source treated as equally weighted" as a tell, but it gives no way to count chains. Source: `references/evidence-and-identity-protocol.md`, section 3.
- Mixed dependence. One document can be dependent for one claim and independent for another. A marriage record that copies a birth date from the birth certificate is dependent for the birth date only. Our citation rules treat a source as one unit. Source: same file, "Mixed-origin documents".
- Review papers that cite a survey for a primary finding count as one chain back to the primary paper. Source: same section, applied. This ties to our review-form tell "citing a review for a primary finding."
- Exhaustiveness test before a strong claim. Could a specific unsearched source overturn the conclusion? If yes, the claim stays at the weaker status, and the source goes on the next-steps list. Our `argument.md` ladder ranks verbs by evidence but does not ask whether an identified, unread source could change the verdict. Source: `references/research-strategy-and-citations.md`, section 2.
- Negative claims need coverage. "Not found" is allowed only when the expected record type and period were searched. Otherwise the wording is "not indexed" or "coverage unknown." Our paper version: "no effect" needs a stated power or coverage basis. Source: `SKILL.md`, "Planning, Autonomous Research Loop", and `evidence-and-identity-protocol.md`, directness levels.
- Keep the refuting record. A "Disproven" status keeps the contradicting evidence next to the supporting leads, so the same dead end is not searched again. Our `rabbit-papers` has no status for a rejected hypothesis. Source: `evidence-and-identity-protocol.md`, section 4.
- Hypothesis test order. Write the claim as one sentence, list the records that must exist if it holds, and search for the contradicting record first. Source: `references/research-strategy-and-citations.md`, section 4.
- Tentative transcription markers, `[illegible]` and `[tentative: ...]`, so a reader can see a regularized reading. This applies to quoting from scans in `rabbit-reads`. Source: `evidence-and-identity-protocol.md`, directness and legibility.

## Anti-slop we are missing
Nothing new. The writing rules are about quoting originals verbatim and keeping transliteration apart from translation. That is good practice for translated quotes, which our catalog does not cover, but it is not a machine-writing pattern.

## Scripts and resources
- `scripts/evidence_audit.py`: checks structured CSV registers (claims, artifacts, relationships) against the report and flags a composite `independence_group` value. The composite-group check is the reusable idea. I did not run the script.
- `scripts/hash_artifact.py`: SHA-256 for sources and magic-byte checks, which catch login or error pages saved under an image name. Worth a second look for any source-capture step.

## Leave behind
- The autonomous research loop. The skill says to keep working through checks without stopping to ask. That conflicts with our rule to ask before acting beyond the request.
- Claims of "Proven" need at least two independent chains, with one direct record. That is a genealogy rule. Do not apply it as a general threshold to a literature review.
- The vault, GEDCOM, FamilySearch, and archive-request machinery is outside our scope.

## Red flags
- None seen for injection text. Access rules are strict: no bypass of logins, CAPTCHAs, paywalls, or rate limits. Restricted steps go to a human.
- Network calls: the skill can connect to a FamilySearch MCP and to archive APIs. Its HTML report checker rejects remote scripts and images, which is a sound default.
- The repo ships a packaged `genealogy-research.skill` file (a binary archive). I did not open it. Before any install, confirm it matches the source tree.

## Read
- `SKILL.md` (first 9 KB and last 5 KB of 18.7 KB, so the middle section on the project map was skipped)
- `references/evidence-and-identity-protocol.md` (lines 25 to 60, covering the directness and independence sections, and the GPS mapping table)
- `references/research-strategy-and-citations.md` (first 5.5 KB of 9 KB)
- `scripts/evidence_audit.py` and `scripts/hash_artifact.py` (usage lines and headers only)
- Keyword scan only: all reference files, for access and bypass language
- Not read: `common-pitfalls.md`, the eight other reference files, the evals, the templates, and `genealogy-research.skill`.

Verdict: medium
