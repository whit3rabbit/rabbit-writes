# arturseo-geo/grounded-research-skill

URL: https://github.com/arturseo-geo/grounded-research-skill
Commit: 3b7b018
License: MIT
Category: Writing Quality & De-AI

## What it is

A single SKILL.md that asks the model to answer in a "grounded" mode: admit uncertainty, quote the source before analysing, cite every claim, then self-audit and retract unsupported claims in a visible section. It targets factual Q&A and document-based answers. It is an anti-hallucination prompt, not a de-AI style tool, and it has no pattern catalog.

## Worth borrowing

- Quote-first extraction: pull verbatim quotes with a locator before any analysis, and build the analysis only from them. rabbit-reads may already require quotes per note. Check before adding. File: SKILL.md, "Extract Before Analysing".
- Visible retractions: an unsupported claim goes in a named Retractions section with the reason, not removed silently. This matches the `[MISSING: ...]` marker in rabbit-papers. File: SKILL.md, "Cite Every Claim" and "Retractions".
- Four confidence levels (High, Medium, Low, Unknown), each with a one-line definition. "Unknown" is a real answer, not a failure. File: SKILL.md, "Confidence Assessment".

## Anti-slop we are missing

Nothing new. The skill has no style patterns.

## Scripts and resources

None. The README says the skill is one file on purpose.

## Leave behind

- No evaluation. The README says the skill makes responses "dramatically more trustworthy" and reports no test set, no baseline, and no measurement.
- The self-audit is the same model checking its own output. Our rabbit-papers review mode uses a fresh subagent for this reason, and this skill has no equivalent step.
- Confidence labels are self-assigned with no rule for deriving them. A "High" is whatever the model says.
- The README says the three techniques come from Anthropic's hallucination guide. I did not fetch that guide, so I cannot confirm the match.
- README is badge and emoji heavy. Nothing there for us.

## Red flags

None seen.

## Read

- SKILL.md (full)
- README.md (full)
- LICENSE (first lines only)
- CONTRIBUTING.md and SECURITY.md were not opened.

Verdict: low
