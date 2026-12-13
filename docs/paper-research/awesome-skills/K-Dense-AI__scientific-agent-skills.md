# K-Dense-AI/scientific-agent-skills

URL: https://github.com/K-Dense-AI/scientific-agent-skills
Commit: 06ce43d
License: MIT
Category: Skill Suites

## What it is

177 skill folders for science work: database clients, plotting, slides, posters, grants, and two writing skills. The two that matter are `scientific-writing` (v2.3) and `peer-review` (v2.4). Both ship offline Python checkers in the standard library, and both state that claims need evidence IDs before they go into a manuscript. The rest is breadth, with little writing content.

## Worth borrowing

- Claim IDs in the text. Every factual sentence carries a `[claim:C###]` marker, and the marker links to evidence IDs (`[evidence:E#]`) in a manifest. `audit_claims.py` checks the chain. Our `argument.md` has a claim-and-evidence table, but the table is not tied to sentences, so a claim can move or be cut without the table noticing. Source: `skills/scientific-writing/scripts/audit_claims.py` and `scripts/lint_manuscript.py`. Script-detectable.
- Declarations need evidence. A line that states ethics approval, funding, conflicts, or data availability fails unless the same line carries a claim marker and an evidence marker. Source: `skills/scientific-writing/scripts/lint_manuscript.py` (`DECLARATION_WITHOUT_EVIDENCE_MARKERS`). Our checker has nothing for these statements. Declarations are where a fabricated line costs the most, so this is a strong fit for `rabbit-papers`.
- Causal language for observational designs. A warning fires when a line uses "causes," "caused," "proves," or "demonstrates that" and the manifest says the design is observational, cohort, case-control, cross-sectional, or routinely collected data. Source: `lint_manuscript.py` (`CAUSAL_LANGUAGE_FOR_OBSERVATIONAL_DESIGN`). Same gap open-scholar also found. Our `rabbit-papers` checker does not read the design label.
- AI-use disclosure as a manifest check. The validator requires a boolean for AI use, a tool record when AI was used, no tool record when it was not, and a flag saying a human verified the output. Source: `skills/scientific-writing/scripts/validate_authorship.py` (`validate_ai_disclosure`). Our `rabbit-papers` says to take AI-use rules from the venue but has no structured record. A short manifest check would fit.
- Confidentiality gate before a manuscript leaves the machine. Warns on emails, MRN, DOB, "participant name," and "unpublished manuscript" in the text, and it errors when the manifest does not say a confidentiality review was done. Source: `lint_manuscript.py` (`POTENTIAL_RESTRICTED_CONTENT`, `CONFIDENTIALITY_REVIEW_INCOMPLETE`). We have nothing like it. Relevant because `paper_check.py` runs on whole manuscripts.
- Overstatement words for null results. "No effect" flagged as a warning, alongside "proves," "definitively," and "no limitations." Source: `lint_manuscript.py` (`OVERSTATEMENT_RE`). "No effect" is the null-result version of an overclaim, because a non-significant result is not evidence of no effect. Our lexicon has no such entry.
- Separate drafting from approval. The skill keeps drafting, evidence verification, and submission approval as separate stages. Source: `skills/scientific-writing/SKILL.md` (Purpose). A small process note for `rabbit-papers` audit mode.

## Anti-slop we are missing

- "No effect" for a null result, made-up example: "The treatment had no effect on wages (p = 0.31)." Script-detectable with a rule that reads the p-value or the interval next to the phrase. Source: `lint_manuscript.py`. Not in `ours.md`.
- Unbacked declarations, made-up example: "Data are available on request." with no source marker. Script-detectable. Source: `lint_manuscript.py`. Not in `ours.md`.
- Placeholder brackets "[[TODO]]" and "TK" as drafting leftovers. Our placeholder pattern covers TODO and TBD. "TK" and the double-bracket form are small additions. Source: `lint_manuscript.py` (`PLACEHOLDER_PATTERNS`).

## Scripts and resources

- `skills/scientific-writing/scripts/audit_claims.py`: claim-to-evidence chain check, one line.
- `skills/scientific-writing/scripts/lint_manuscript.py`: placeholder, restricted-content, declaration, overstatement, and causal-language rules, one line.
- `skills/scientific-writing/scripts/validate_authorship.py`: CRediT and AI-disclosure manifest check, one line.
- `skills/peer-review/scripts/audit_citations.py`: Markdown citation keys against a local CSV, no network, one line. Overlaps our `paper_check.py`.
- `skills/scientific-writing/references/authorship_ai_confidentiality.md`: the policy text behind the confidentiality gate, one line. Not read in full.

## Leave behind

- The 170-plus skill folders. Almost all are database clients and tooling outside writing.
- Scope creep into grants, slides, posters, and clinical reports.
- Any claim that a checker ensures scientific accuracy. The scripts check markers and shapes, and the SKILL's own purpose statement says accuracy still rests with the human authors.
- The bundled security report and triage files under `docs/`. They describe the repo's own scan and are not needed for our work.

## Red flags

None seen in the files read. The checkers are deterministic and state that they make no network, model, or external-service calls (`peer-review` compatibility line). The `scientific-writing` SKILL states that AI is not an author. Neither is a red flag.

## Read

- skills/scientific-writing/SKILL.md (first 3,000 characters)
- skills/scientific-writing/scripts/lint_manuscript.py (header, rule tables, and lint function, lines 1 to 140)
- skills/scientific-writing/scripts/audit_claims.py (header, first 40 lines)
- skills/scientific-writing/scripts/check_references.py (header, first 22 lines)
- skills/scientific-writing/scripts/check_consistency.py (header, first 22 lines)
- skills/scientific-writing/scripts/validate_authorship.py (header, and the AI-disclosure function by search)
- skills/peer-review/SKILL.md (front matter)
- skills/peer-review/scripts/audit_citations.py (header, first 10 lines)

Not read: the reference markdown files in both writing skills, the 170 other skill folders, the top-level docs, and the security files.

Verdict: medium
