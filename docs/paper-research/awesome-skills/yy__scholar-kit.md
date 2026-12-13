# yy/scholar-kit

URL: https://github.com/yy/scholar-kit
Commit: 8d4a00e
License: MIT (LICENSE file, copyright 2026 YY Ahn)
Category: Skill Suites

## What it is
A small set of 13 Agent Skills for research work: lookup (arXiv, DOI, OpenAlex), analysis (reference check, LaTeX cleanup, SymPy math check, figure and manuscript critique), and workflow (presubmit checks, arXiv packaging, double-blind repo export, accessible PDF). It is the successor to the `claude-scholar` repository in this batch. The README states a short rule: do not overbuild, and add a skill only where an agent cannot easily do the job alone.

## Worth borrowing
- A per-skill data-flow table (PRIVACY.md). Each skill is listed with what it sends and where: manuscript content to the model provider only, identifiers only to arXiv or CrossRef, or manuscript content to the model plus Semantic Scholar and CrossRef. Our `paper_check.py` has `--lookup` (identifiers only) and the model path, and our docs say so only in passing. A short table in `rabbit-papers` would make the consent point for co-authors concrete.
- Double-blind export that fails on any leftover identity (skills/anonymize-repo/SKILL.md). The script exports tracked files at a ref with no history, applies replacement rules, and blanks author fields in Office metadata and PDF `/Author`. Each replacement rule must match at least once, so a moved heading fails loudly instead of leaking. Our `cs-ml.md` pack says "the checker does not look for these" about names in metadata, and this is the check that does. Scriptable with `pdfinfo` or a PDF parser, and the fail-if-no-match rule is worth copying.
- Identity candidates from the repo itself (anonymize-repo, step 1): `git log` author names and emails, `\author` and `\affiliation`, local paths like `/Users/<name>/` that notebooks and logs pick up. A concrete list for the double-blind audit.
- Raster-only figures as blockers (skills/critique-figures/SKILL.md, "Raster plots and line art"). A plot, diagram, or line art that is raster only is a submission blocker, while photographs and microscopy may be raster. The check uses `pdfimages -list` to tell intentional mixed figures from a PDF that wraps a rasterized plot. Our `figures-tables.md` says "export vector formats for line art" but no check exists.
- Dynamite plots as an anti-pattern (critique-figures, "Dynamite plots"). Bars with error bars summarize continuous data. Use points with intervals, strips, or violins with the raw points. Our figure guidance does not name it.
- Overplotting and more than 5 or 6 colored categories (critique-figures, review criteria). Both are checkable from the figure spec and both are cheap to add to `figures-tables.md`.
- Presubmit report sorted into blockers, warnings, items for the user to verify, and suggestions (skills/presubmit-checks/SKILL.md, "Report"). Affiliations, funding, and availability statements are extracted for the author to check, not judged by the tool. Matches our "say what you read and what you did not" rule.

## Anti-slop we are missing
Nothing new. The writing side is limited to a critique of claims and calibration, which our catalog already covers.

## Scripts and resources
- `skills/anonymize-repo/SKILL.md` (whole file, 50 lines). The export, the config, and the publish steps. The identity list in step 1 is the part to reuse.
- `skills/critique-figures/SKILL.md` (lines 1 to 51). Raster rules and the review criteria.
- `PRIVACY.md` (whole file, 64 lines). The per-skill data table.
- `skills/verify-math/SKILL.md`. A SymPy wrapper for step checks with declared assumptions. Its own example shows that `sqrt(x**2) = x` only holds under a positivity flag. Useful as an idea. Adding SymPy is a dependency, so it needs your approval first.
- `skills/doi-bibtex/scripts/doi2bib.sh` (27 lines). A DOI to BibTeX fetch with content negotiation.

## Leave behind
- The verify-math skill needs SymPy, a new runtime dependency. Our rules say to ask before adding one, and we have not decided. Keep it as an option.
- The critique-manuscript skill is a general critique with no fixed rules beyond a list of criteria. Our `review.md` is more specific and has a finding format.
- The accessible PDF skill (200 lines) builds a PDF/UA copy with LuaLaTeX. Out of scope for prose checks.
- The arXiv packaging skill makes tarballs for upload. Out of scope.
- `check-refs` depends on an external tool (bibsleuth) and an optional LLM mode. Our `--lookup` covers the same question with Crossref and arXiv only.

## Red flags
- PRIVACY.md is candid about which skills send manuscripts and where. The openalex client can add a `mailto` email parameter when configured. That is a contact detail sent to a third party by design, and our rules forbid sending contact details in requests unless asked. Do not copy that default.
- `skills/doi-bibtex/scripts/doi2bib.sh` puts the user-supplied DOI into a URL path without encoding it. It is quoted in the shell and there is no `eval`. Low risk, noted only.
- The README says the skills are "early-stage and not comprehensively tested." The authors say so themselves.
- No injection text found in the files read. A search for ignore-previous phrasing, AI-reader addressing, and telemetry terms found only the `curl` call above.

## Read
- README.md (first 80 lines of 200)
- PRIVACY.md (full)
- skills/anonymize-repo/SKILL.md (full)
- skills/critique-figures/SKILL.md (full)
- skills/presubmit-checks/SKILL.md (full)
- skills/critique-manuscript/SKILL.md (full)
- skills/verify-math/SKILL.md (lines 1 to 45)
- skills/doi-bibtex/scripts/doi2bib.sh (full)
- skills/check-refs, skills/latex-cleanup, skills/arxiv-prep, skills/accessible-pdf, skills/openalex, skills/bib-doi-toggle, skills/arxiv-metadata (not opened, listed in the README table only)

Verdict: medium
