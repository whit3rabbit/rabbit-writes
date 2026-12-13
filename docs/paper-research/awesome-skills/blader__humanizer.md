# blader/humanizer

URL: https://github.com/blader/humanizer
Commit: a7d8ee0
License: MIT (Copyright 2025 Siqi Chen)
Category: Writing Quality & De-AI

## What it is

A markdown-only skill that rewrites English prose to remove 26 AI writing patterns while keeping the writer's meaning, voice, facts, and requested format. The root SKILL.md is the product. The repo also has a README with before and after tables, a CHANGELOG, host manifests, and one Python validator that checks pattern numbering, README sync, and a 5,500-word cap on SKILL.md. There is no rewriting script.

## Worth borrowing

- Keep a disputed conclusion intact in a style pass. SKILL.md ("What to protect") says a style edit copies the writer's conclusion and its strength verbatim, and objections go to a separate review. Our engine guards facts, numbers, and links (verify.py, per ours.md). A grep of verify.py found no hedge or claim-strength check. A guard could count hedge and certainty words per sentence before and after an edit and flag any drop. I did not confirm whether paper_check.py has one. Source: SKILL.md, "What to protect" and "How to edit" step 4.
- Edit only the prose of a file and report the sections covered. We already do this through the mode contract, so nothing new.

## Anti-slop we are missing

- Narrating the document. "The table below presents seasonal fares. July is twice the price of May." Pattern 25 in SKILL.md. Scriptable as a P2 surface: a regex for "the (table|figure|chart|section|list) (below|above|that follows)". Whether the sentence adds nothing needs a reader. Our patterns.md has no entry. Pattern 63 (diff-anchored writing) covers change narration, not the document as subject.
- Re-explaining what the reader knows. "As you know, entry requires a permit." Pattern 26 in SKILL.md. Scriptable for the opener ("as you know", "as we discussed"). Whether the reader already knows needs context, so a model decides. Our patterns.md has no entry. Pattern 21 covers openers, not assumptions about the reader.

## Scripts and resources

- scripts/validate-package.py: checks that pattern headings are numbered without gaps, that README tables match SKILL.md names, that section references resolve, and the word cap. Only the word cap is new to us. Our validate.py already checks cross-references.
- tests/edits.md: behavior checks written as outcomes, with a rule to repeat a failure with new wording before adding a rule. rabbit-rewrites already runs this shape.

## Leave behind

- SKILL.md, "How to edit" step 2, says the model may add a fact it knows to be true even when the draft and sources do not mention it. That invites invented facts. Our guardrail 1 in rabbit-papers forbids it, and the README's advice to check new details does not fix the instruction.
- Voice guidance that asks for opinions and first person in general ("Have opinions", "Make it personal") needs a sample to be safe. Without one, the model supplies a persona. Our profiles are measured from the writer's own text.
- The README's evidence line ("16 of 16 comparisons") points to a community issue. I did not open the link. The README itself says all judges came from one model family.

## Red flags

None seen. The README has a sponsor banner with a utm_source=github tracking link. Do not copy the banner. The "add a fact" instruction is a quality risk, not injection.

## Read

- README.md
- SKILL.md
- AGENTS.md
- tests/edits.md
- scripts/validate-package.py

Not read: CHANGELOG.md, host manifests, assets, and the skills/humanizer/ copy of SKILL.md.

Verdict: low

Best single idea: count hedge and certainty words before and after a style edit, and flag any drop as a claim-strength change.
