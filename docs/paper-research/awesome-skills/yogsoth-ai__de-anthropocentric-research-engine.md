# yogsoth-ai/de-anthropocentric-research-engine

URL: https://github.com/yogsoth-ai/de-anthropocentric-research-engine
Commit: 41f752b
License: Apache 2.0
Category: Autonomous Research Systems

## What it is

DARE (De-Anthropocentric Research Engine) is a graph of about 270 Agent Skills (the README says 271 markdown files). Each skill is a markdown file with a YAML input and output contract, a procedure, and quality gates. Skills call one another. The top-level entry points are `dare`, `research-catalog`, `write-research-spec`, and `execute-research-spec`. There is no runtime code. The writing-related skills are few: abstract structure, reporting quality, study validity, explanatory compression, claim downgrade, and red-team audit. I read six of them and the README.

## Worth borrowing

- Downgrade a claim by naming what was lost. When full equivalence fails, the skill moves to the strongest relation that still holds, and the output lists the lost invariants and the counterexample boundary. Our guardrail 2 says claim strength never changes silently. This makes the edit itself carry the list of dropped conditions. Use it in the revise mode. Source: `skills/downgrade-equivalence-claim/SKILL.md`.
- Three states for each checklist item in a reporting audit: present, absent, or ambiguous, each with the evidence cited. A missing item is not inferred. Also, an item that does not apply to the design is not a failure. Our cs-ml pack lists items but does not say how to record a judgment. Source: `skills/audit-reporting-quality/SKILL.md`.
- An unexecuted check is an uncertainty, not a pass. The red-team skill says it may not claim resilience from a surface it did not test. Our verify and lookup tools already do this for `--lookup` (unknown stays unknown). The same rule should cover the review pass: a section the reviewer did not read gets "not checked," not silence. Source: `skills/structured-red-team/SKILL.md`, Failure and counterexamples.
- Unreported methods are not low risk. The study-validity skill says an unreported method must not be scored as low risk, and that incompatible domains are not averaged into one number. Our review mode lacks a line for this. Source: `skills/audit-study-validity/SKILL.md`, Failure and counterexamples.
- A simple explanation has to earn its simplicity. The compression audit asks whether a new explanation forbids an alternative, covers facts that were otherwise separate, or makes a risky prediction. A framing that only relabels observations fails. Source: `skills/audit-explanatory-compression/SKILL.md`.

## Anti-slop we are missing

- An invented label that forbids nothing. A new term for an old observation, with no exclusion and no prediction behind it, is decorative. Our novelty-inflation item (46) covers the label. It does not cover the test that the term must rule something out. Judgment, not regex. Source: `audit-explanatory-compression/SKILL.md`, decorative-simplicity mode.

## Scripts and resources

- `skills/audit-reporting-quality/SKILL.md`: the three-state judgment format. Short and reusable.
- `skills/downgrade-equivalence-claim/SKILL.md`: the output fields for a downgrade (`lost_invariants`, `exclusions`). Short and reusable.

## Leave behind

- The contract language, the provenance maps, and the "delta fields" in every skill. These are for a graph runtime we do not have. The output of each skill is a YAML block for another skill to read.
- The fixed fan-out of about 270 skills. A review of one paper needs a few steps, not this many.
- Calling the whole graph a replacement for human judgment ("nothing human makes it out of the lab"). That is the opposite of the checkpoint principle we use.

## Red flags

- The README is an advocacy text. It says science "is dying because the human is in the way" and calls removing humans from research "a liberation." It is not a prompt injection, but it frames the tool as a replacement for researchers, and the install is set up so the whole graph loads at once.
- Install is `npx skills add yogsoth-ai/de-anthropocentric-research-engine --skill '*'`. That runs a third-party package from a registry and loads all 273 skills in one step. The README says a partial install breaks call edges. I did not run the command.
- The README cites a "HOL Registry trust score" badge. I did not check what it measures.
- No injection text found in the skills I read. A search of the repository for curl, wget, webhook, and "ignore previous" returned nothing relevant. The context files name an API key environment variable for a judge model, which is normal for a benchmark run.

## Read

- `README.md` (first 60 lines)
- `skills/abstract-structure/SKILL.md`
- `skills/audit-reporting-quality/SKILL.md`
- `skills/audit-explanatory-compression/SKILL.md`
- `skills/downgrade-equivalence-claim/SKILL.md`
- `skills/structured-red-team/SKILL.md`
- `skills/audit-study-validity/SKILL.md`
- `skills.sh.json` (first 600 characters)

Not read: the other 265 skills, the context files beyond a search hit, `README.zh-CN.md`.

Verdict: low
