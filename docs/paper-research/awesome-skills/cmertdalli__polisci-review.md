# cmertdalli/polisci-review

URL: https://github.com/cmertdalli/polisci-review
Commit: df5e14f
License: MIT (LICENSE file)
Category: Peer Review & Response

## What it is

A pre-submission audit prompt set for political science manuscripts. It runs nine review modules (contribution, writing, consistency, theory, measurement, design, technical audit, transparency, journal fit) through journal personas for eight named journals, with a journal-agnostic default. Output is a Markdown report and a JSON issue file.

## Worth borrowing

- Three evidence labels on every finding: verified inconsistency (checked against the text or files), inferred absence (should exist, not found), and needs human check (plausible, cannot settle from the files). We report P0 to P2 by mechanical rule but have no tier for "the tool cannot confirm this." Our `paper_check.py` findings could take that label where the check is a judgment, not a lookup. Source: `core/issue-taxonomy.md`.
- Every finding carries a location anchor and a short quote, or a stated missing element. We already cite file and line, so the addition is the quote. Source: `core/references/guardrails.md`, Evidence Discipline.
- Stage gating. Proposals are judged on design credibility, not on results they do not have. Dissertations are judged on cross-chapter consistency. `rabbit-papers` has no stage concept. Its `paper_check.py` takes one file and applies the same checks whether it is a proposal or a finished article. Source: `core/references/guardrails.md`, Stage Discipline.
- Consistency checks that name the pair: N in the text against N in Table 1, DV name in theory against DV name in the data section, abstract result against conclusion. Our `paper-abstract-number` covers one of these. Source: `core/modules/module-3-consistency-citations.md`.

## Anti-slop we are missing

- Hypothesis-to-test drift: "H1 predicts X, the regression tests Y." A model can read this. No script can. Partly covered by the claim and evidence map in `argument.md`, which has no check that a test matches the hypothesis it names. Source: `module-3-consistency-citations.md`.
- Conclusion that only restates results. Our `discussion.md` says "no new claim" but nothing flags a restating conclusion. A model reading the last section against the results can catch it. Source: `module-2-writing-framing.md`, Conclusion vs. summary.
- Nothing new on the regex side. Their writing checks are judgment prompts, not patterns, and our catalog already covers throat-clearing (pattern 21) and redundancy-style openers.

## Scripts and resources

- `core/review_contract.py`: validates the issue JSON against a schema. Worth a look only if we ever emit a machine-readable review. Not a scanner.
- `core/issue-schema.json`: the field list (module, location, evidence status, policy ref). Read it if we add a JSON output to `paper_check.py`.

## Leave behind

- Journal policy claims (word caps, SI limits, review model) are marked as verified with dates in a manifest. We did not check any of them, and they go stale. Do not copy the policy facts.
- The guardrails are mostly political science specifics (named journals, subfield norms) that do not transfer to our registers.
- The README says the tool can "hallucinate issues." It admits the output is unverified. That is honest, but the tool has no check that catches its own false positives.
- Some guardrails are the reverse of ours. Their "do not flag missing pre-registration" exemption is a good example of an explicit false-positive list we lack, but the rest is domain policy.

## Red flags

None seen. The README links a third-party "benchmark viewer" for choosing a model. It is a link, not an instruction to fetch. No network calls in the files read.

## Read

- README.md
- core/REVIEW_SPEC.md
- core/issue-taxonomy.md
- core/references/guardrails.md
- core/modules/module-2-writing-framing.md
- core/modules/module-3-consistency-citations.md
- templates/claude-skill/SKILL.md

Verdict: low
