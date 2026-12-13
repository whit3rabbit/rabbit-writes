# keemanxp/apa-referencing-skill

URL: https://github.com/keemanxp/apa-referencing-skill
Commit: aef52ce
License: none (no license file, so default copyright applies)
Category: Reference & Citation Management

## What it is

A skill that formats, checks, converts, and verifies references in APA 7th edition. Its rules file covers 28 source types with templates and in-text patterns. Verification means a web search for each reference, a DOI resolve check, and a field-by-field comparison.

## Worth borrowing

- Field-level verification. The skill compares author names, year, title, journal, volume, issue, and pages against the record it finds, and reports each mismatch. Our `paper_check.py --lookup` only asks whether a record exists (found or unknown). A reference can exist and still carry a wrong volume or a wrong year, so `--lookup` passes it. Source: `SKILL.md`, Step 4 Verification, steps 2 to 4.
- Close-match handling. When a reference is not found exactly, present the nearest candidate and ask the user to confirm, rather than marking it missing or accepting it. Our `unknown` status has no candidate. Source: `SKILL.md`, "When a reference cannot be verified."
- Never fabricate a missing field. A missing field stays missing until a source supplies it. Our `rabbit-writes` citation guidance already says this. Confirmed, not new.

## Anti-slop we are missing

Nothing new. This is a reference formatter and checker, not a prose tool.

## Scripts and resources

- `references/apa7-formatting-rules.md`: the 28 templates with examples. Our `rabbit-writes/references/citations/` directory also has an APA 7 file (per `forms/research-paper.md`). Diff the two before copying any rule, since I did not open ours for this review.
- No scripts in the repo. Verification is left to the model's web search.

## Leave behind

- Verification depends on a web search the model runs. It is not deterministic, and nothing records what was searched. This is the failure mode our `--lookup` design avoids on purpose.
- The examples use real-looking author and DOI pairs with no source check. Do not reuse them as test fixtures.
- Its own quick guide (a PDF in `references/`) is a copyrighted document. Do not copy from it.
- The skill covers many source types we do not need, such as social posts, films, and TV series.

## Red flags

None seen in the files read. The README has no install risk beyond a download from the releases page, which we did not fetch. The PDF was not opened.

## Read

- SKILL.md (full)
- references/apa7-formatting-rules.md (full)
- README.md (full)

Verdict: low
