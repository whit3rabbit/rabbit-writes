# ngtiendong/academic-research-agent-skill

URL: https://github.com/ngtiendong/academic-research-agent-skill
Commit: 7be4322
License: MIT (LICENSE, Copyright 2026 Research Agent Skill contributors)
Category: Autonomous Research Systems

## What it is

A human-guided research agent skill for Master and PhD work. It runs a fixed lifecycle of gates (scope, source grounding, formalization, novelty, feasibility, execution, claim verification) and keeps every artifact tied to an inspected source or a result ID. The README says outright that it is not a paper generator.

## Worth borrowing

- **Pre-specified kill condition on every headline claim.** A claim is not closed until it names the result that would drop it. A null result triggers the stop rule written in advance, not a new story. Why it helps: our `discussion.md` covers limits but no rule for what a null result does to the claim. File: `references/workflow.md` (Claim Gate), `references/experiments.md` (Result interpretation).
- **Separate "not assessed" from "failed."** Their gates use `NOT_ASSESSED` for a check nobody has run yet, and reserve `REVISE` and `BLOCK` for a check that ran and failed. Why it helps: our checker reports findings but has no state for "this was never checked," so a clean run can hide an unread reference. File: `references/novelty_gate.md`, `references/reality_gate.md`.
- **Per-source status labels.** Each source is `inspected`, `abstract-only`, `converted`, `pending`, or `unavailable`, and a source is evidence only when it is `inspected`. Why it helps: our `related-work.md` says "cite only what somebody has read" but gives no way to record which entries meet that bar. File: `references/source_grounding.md`.
- **Three claim-status layers.** Keep what a source says, what the agent infers, and what the researcher hypothesizes in separate columns. Why it helps: a cheap way to keep the paper's own reading apart from the cited finding. File: `references/source_grounding.md`, Claim Discipline.
- **Substitution reopens dependent claims.** Changing a model version, dataset, or processor reopens every claim that depended on the old one, and a passing smoke run with the new choice does not carry the old claim over. Why it helps: rabbit-papers has no rule for a changed baseline or dataset version after results exist. File: `references/workflow.md` (Substitution rule) and `references/reality_gate.md`.
- **A treatment is checked after the real preprocessing path.** Before a null is read, confirm the input change survives the pipeline the model actually sees, and hand-check the metric on real outputs. Why it helps: a rule for the experiment section that our `evaluation.md` does not state. File: `references/reality_gate.md`, Scientific reality.

## Anti-slop we are missing

- **Unanchored result sentence.** A sentence with a quantified effect and no table, figure, citation, or result ID in the same sentence. Example I made up: "Our sampler cuts training time by 40 percent." with no `\ref` or `\cite` nearby. A script can flag a number or comparative verb with no anchor. Whether the anchor actually supports the number needs a reader. Source: `references/workflow.md`, Claim Gate ("not closed" without a result ID and paper location). Our `paper_check.py` checks abstract numbers against the body, not body numbers against a result.

## Scripts and resources

- `scripts/validate_artifact_set.py`: the artifact-set validator that `SKILL.md` names. I did not open it, so I cannot say what it checks. Its use is tied to their file-naming scheme, which we should not adopt.
- `references/reality_gate.md`: the certificate table (phenomenon, unit, measurement, intervention, access, competitor delta, yield, joint dependency). Worth reading again if we add a feasibility check for experiments that do not exist yet.

## Leave behind

- The 18 slash commands and seven agent roles are process scaffolding aimed at a student lab. Most of it duplicates our skills' modes.
- The whole lifecycle assumes a multi-week research project with a human gate at each step. It is too heavy for a single paper draft.
- The README's "Why this is different" and "Search Phrases" sections are marketing. I did not weigh them.
- The reality gate verdict names (`BLOCK`, `FEASIBILITY_PILOT_ONLY`) are useful for experiment planning only. Our skill does not run experiments.

## Red flags

- None seen in the files I read. I did not grep the unread files for network calls.

## Read

- `README.md`
- `SKILL.md`
- `references/reality_gate.md`
- `references/novelty_gate.md`
- `references/source_grounding.md`
- `references/experiments.md`
- `references/workflow.md`
- `scripts/validate_artifact_set.py` (listed only, not opened)

Not read: `CLAUDE.md`, `.claude/commands/*`, `_agents/*`, `references/roles.md`, `references/tool_layer.md`, `references/language.md`, `docs/`, `examples/`. The `.claude/commands/` set has 18 files and I did not open them.

Verdict: low
