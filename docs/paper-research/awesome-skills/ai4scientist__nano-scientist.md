# ai4scientist/nano-scientist

URL: https://github.com/ai4scientist/nano-scientist
Commit: 7132192
License: none in the tree. The README badge says MIT and links to a `LICENSE` file that is not in the repo, so treat it as unlicensed.
Category: Autonomous Research Systems

## What it is

A Python agent (PocketFlow-based) that takes a topic and a dollar budget and runs literature, experiment, writing, and compile loops to a PDF. Its `skills/` folder holds 87 `SKILL.md` files plus shared references for writing, citation, reviewer independence, and experiment integrity. The core is a stage pipeline with a quality gate per loop. Most of the value for us is in the shared references and in the claim audit skill.

## Worth borrowing

- Check every number in the paper against the raw result files, with a fresh reviewer that gets only the paper and the raw files. Source: `skills/paper-claim-audit/SKILL.md`, steps 1 and 2. Its own examples cover rounding up across a boundary, reporting the best seed as the mean, and a claimed 15 percent gain that the data shows as 12.8. Our `paper_check` tests the abstract against the body, not the body against the data. A script can match numbers to JSON or CSV within a rounding tolerance. Picking the best seed needs a reader.
- Label each evaluation by its ground-truth source and cap the claim by that label. Source: `skills/shared-references/experiment-integrity.md`, "Evaluation Types." Real ground truth allows a full performance claim. A synthetic proxy allows only a proxy-consistency claim. A simulation allows only an in-simulation claim. This fits into our claim-strength ladder as a row for the cs-ml pack.
- Flag over-claim words that sit next to a small sample size. Source: same file, "Insufficient Scope." Words such as robust, extensive, or across settings on a pilot with two scenes. Our tier-1 list already flags "robust" and "comprehensive" on their own. The new part is the pairing with N, which a script can check in the same sentence.
- Keep the executor out of the reviewer's context. Source: `skills/shared-references/reviewer-independence.md`, "What CANNOT be passed." Our `review` mode says the same thing in one line. The list of forbidden inputs (the executor's summary, the leading question, the list of what changed) is a sharper version we could copy in our own words.

## Anti-slop we are missing

- Overclaim vocabulary attached to a tiny experiment, for example "extensive evaluation" over two runs. Example I made up: "We conduct extensive experiments on two scenes." A script can catch the word and the N. Only a reader can judge whether N is small for the claim. Source: `shared-references/experiment-integrity.md`, "Insufficient Scope."
- "Peer-reviewed" used for output no reviewer saw. This is a claim about the process, not the prose. A script can flag the phrase. Not a voice issue. Source: README headline, which calls the output a "peer-reviewed technical report."

## Scripts and resources

- `skills/shared-references/experiment-integrity.md`: the evaluation-type table with claim ceilings. Worth reopening.
- `skills/paper-claim-audit/SKILL.md`: the numbers-to-files audit procedure. Worth reopening.
- `skills/shared-references/reviewer-independence.md`: the list of inputs a reviewer may and may not receive.
- `skills/shared-references/citation-discipline.md` and `writing-principles.md`: byte-identical to two files in `moonlarry/codex-paper-skills`. Same lineage, so one source. Neither repo has a usable license.
- `main.py` and `src/`: the pipeline code. Not opened.

## Leave behind

- The pitch. A "peer-reviewed technical report" from an autonomous loop with a dollar budget overstates what the loop checks. Our rules say the checker does not establish that the paper is right.
- The loops run until a quality gate passes or the budget runs out. There is no evidence in the files I read that the gate measures anything. Unverified.
- The cross-model calls send the full manuscript and result files to a second model vendor through a Codex MCP. That is a data-flow decision the user should make explicitly, not a default.
- The 87-skill catalog with overlapping names (`paper-write`, `paper-writing`, `paper-plan`, `paper-planning`, `research-refine`, `research-refine-pipeline`). Routing overhead.
- Chinese-only and not carried over: the Chinese README and the "Chinese version" references. Nothing in the English core depends on them.

## Red flags

- `skills/paper-claim-audit/SKILL.md` calls an external model through `mcp__codex__codex` with a stated model name and reasoning level, and passes it the paper and the result files. The data goes to a third party by design. Noted.
- `skills/feishu-notify/SKILL.md` exists, which suggests a message send to an outside chat service. Not opened, so I cannot say what it sends.
- No injection text, telemetry, or fabricated claims seen in the files I read. The badge and the missing LICENSE file are a licensing problem, not an injection.

## Read

- `README.md` (first 1,500 characters)
- `CLAUDE.md` (first 1,200 characters)
- `skills/paper-claim-audit/SKILL.md` (first 3,500 characters)
- `skills/shared-references/reviewer-independence.md` (first 3,000 characters)
- `skills/shared-references/experiment-integrity.md` (first 2,500 characters)
- `skills/shared-references/writing-principles.md` (first 3,000 characters)
- `skills/shared-references/citation-discipline.md` (first 2,500 characters)
- Compared `writing-principles.md`, `citation-discipline.md`, and `reviewer-independence.md` with the `moonlarry` copies. Two are identical. The third differs in 86 changed lines, and I did not read that file in full.

Verdict: medium
