# alterlab-ieu/alterlab-academic-skills

URL: https://github.com/alterlab-ieu/alterlab-academic-skills
Commit: ef837de
License: MIT
Category: Discipline-Specific Packs

## What it is

A large academic suite: 241 SKILL.md files in 18 folders (writing, review, citation, visualization, methodology, and many domains), plus a benchmark and eval harness, a shared schema set, and a security scan of its own. Its strongest parts for us are `core/alterlab-citation-verifier`, which checks whether each reference exists and whether it is retracted, and `claim_faithfulness.py`, which scores claim support against an abstract. Most of the other folders are domain packs I did not open.

## Worth borrowing

- Retraction check on every reference. `verify_citations.py` reads Crossref update records and flags a retracted work. Our `paper_check.py --lookup` only asks whether a record exists, so a retracted paper passes it. Concrete addition: a `retraction` field per `.bib` entry, reported as flagged, not flagged in the sources that answered, or unknown. Source: `core/alterlab-citation-verifier/scripts/verify_citations.py`, module docstring.
- Metadata agreement, not only existence. The verifier fuzzy-matches the cited title, year, and authors against the record, and lists any cited author the record does not support. Our `--lookup` treats `found` as the end of the check. Source: same file, docstring, "metadata" block.
- A rule that absence is not fabrication. The verifier reports NOT_FOUND only when Crossref and at least one other index actually answered, and it never calls NOT_FOUND fabrication. Our `unknown` already covers the "index did not answer" case, but the requirement for a second answering index before a negative verdict is new. Source: same file, design constraints.
- Abstain by default on claim support. `claim_faithfulness.py` returns UNSUPPORTED when the abstract does not mention the claim, not CONTRADICT, and it sets `counts_as_verified: false` on every result. The docstring says an abstract that does not mention a claim is only evidence of non-coverage. This matches our `related-work.md` rule ("cite only what somebody has read") and gives it a checker. Source: `core/alterlab-citation-verifier/scripts/claim_faithfulness.py`, docstring.
- Date and label each venue policy. `writing-tools/alterlab-ai-use-disclosure/SKILL.md` labels policies by the date they were read and marks a page that could not be fetched as UNVERIFIED instead of answering from memory. Our guardrail 5 says the venue outranks the skill, but we give no dated snapshot or label.

## Anti-slop we are missing

Nothing new. The style guide in `core/alterlab-paper-writer/references/academic_writing_style.md` lists transition words by type and a hedge table that maps verbs to strength (may, suggests, demonstrates). Our `patterns.md` already flags transition phrases (#56) and hedge stacks (#41). The hedge table is weaker than our strength ladder in `argument.md`, which ties the verb to the evidence, not to the author's confidence.

## Scripts and resources

- `core/alterlab-citation-verifier/scripts/verify_citations.py`: the retraction and metadata logic. Worth opening again if we build the `--lookup` extension.
- `core/alterlab-citation-verifier/scripts/claim_faithfulness.py`: the abstention logic. Its heuristic tier is keyword overlap with a negation guard, which the docstring admits cannot do entailment. Worth reading for the verdict design, not for its scoring.
- `core/alterlab-paper-reviewer/references/review_criteria_framework.md`: seven review dimensions with level descriptors. Useful for a reviewer prompt, but it scores papers 0 to 100, and our `review.md` deliberately does not.

## Leave behind

- The 0 to 100 review score and the accept-or-reject decision mapping. Our `review.md` says "no score, no accept or reject verdict" on purpose.
- The claim-support heuristic as a verdict source. Keyword overlap says almost nothing about whether an abstract supports a sentence, and the file itself says so.
- Breadth. Most of the 241 skills are domain packs with no bearing on prose or review. Adopting the suite would pull in a lot we do not need.

## Red flags

- Network calls: about 112 script files make HTTP or subprocess calls. The bulk are in `skills/databases`. The repository's own `SECURITY_SCAN.md` says these are academic APIs and LLM backends, but I did not check each host against that list.
- Injection text: none found by the scan. Hits for "send the user to" are ordinary instructions to a human reader about a policy page.
- Keyless design with optional API keys is stated throughout, which matches how we would want the tool to behave.

## Read

- `skills/core/alterlab-citation-verifier/SKILL.md` (first 5,000 characters)
- `skills/core/alterlab-citation-verifier/scripts/verify_citations.py` (first 3,000 characters, module docstring)
- `skills/core/alterlab-citation-verifier/scripts/claim_faithfulness.py` (first 2,500 characters, module docstring)
- `skills/writing-tools/alterlab-ai-use-disclosure/SKILL.md` (first 2,500 characters)
- `skills/core/alterlab-paper-reviewer/references/review_criteria_framework.md` (first 3,500 characters)
- `skills/core/alterlab-paper-writer/references/academic_writing_style.md` (first 4,500 characters)
- `skills/writing-tools/alterlab-scientific-writing/references/writing_principles.md` (first 2,500 characters)

Not opened: the other 230-plus skills, `evals/`, `benchmarks/`, `docs/`, `SECURITY_SCAN.md` in full.

Verdict: high
