# alexwortega/ai-peer-review-skill

URL: https://github.com/alexwortega/ai-peer-review-skill
Commit: e4f6a0b
License: MIT (LICENSE file, 2026 AlexWortega)
Category: Peer Review & Response

## What it is

A Claude Code skill that runs three to eight independent reviewer subagents over a paper, then writes a meta-review and a concerns table. The reviewers are Sonnet subprocesses, each given a NATO codename and one of six review lenses. One reviewer slot can be an "alignment forum" critic that follows a published advice essay on writing ML papers. Reviewers can run up to three arXiv searches to check prior art.

## Worth borrowing

- Steelman, then press. `prompts/reviewer.md` lets some reviewers state the strongest version of the paper's argument before attacking it. Our `review.md` asks for the strongest thing about the paper in two sentences, but its checks begin with the attack. Opening each objection with the paper's best reading would cut strawman objections, which are the ones authors rebut easily.
- A concerns-by-reviewer matrix. `SKILL.md`, step 6, builds a table with one row per concern and one column per reviewer. That shows which objections several reviewers share, which is the signal a meta-review needs. Our review mode has one reviewer and no cross-reviewer view, so this applies only if we ever run a panel.
- Forced prior-art search with a recorded query. Reviewers must run at least one arXiv query, at most three, and cite only IDs they saw in the output. Our `argument.md` asks an author to record a novelty search. The same record could be made by a reviewer pass.
- Lens rotation for panel diversity. `prompts/reviewer.md` assigns each reviewer one of six lenses (statistics, design, claim-to-evidence, reproducibility, related work, external validity). Our `review.md` checks cover most of the six, so the lens list adds little. The idea of forcing different lenses across a panel is the new part, and it would only matter if we run one.

## Anti-slop we are missing

Nothing new. The repository has no vocabulary or pattern rules. Its review prompts ban invented quotes and invented citations, which our guardrails already state.

## Scripts and resources

- `scripts/spawn_reviewers.py`: spawns reviewer processes. I read it only by search, for the subprocess and permission flags. See the red flag below.
- `scripts/arxiv_search.py`: a thin wrapper over the `arxiv` package, capped at eight results. Its fallback on errors is silent, which is the right choice for a review.
- `prompts/reviewer.md`: the reviewer prompt, with the six-lens assignment. Worth reading for the steelman step.
- `prompts/metareview.md`: not read.

## Leave behind

- `SKILL.md` asks each reviewer for a verdict such as Reject or Major revision, and the consensus is printed. Our `review.md` forbids accept and reject verdicts, which is the better rule for a tool that is not a journal.
- The Step 0 random seed is a way to get different outputs from one model. It does not add knowledge. The same effect comes from separate reviewers with separate briefs.
- The alignment-forum critic is built on one blog post's opinions about writing. We should not adopt its taste.
- The "true multi-LLM mode" depends on a third-party package that calls six proprietary models. Out of scope.

## Red flags

- Security: `spawn_reviewers.py` launches each reviewer as `claude` with `--dangerously-skip-permissions` (found by search). The reviewers read the untrusted paper and have Bash access. A PDF with hidden text aimed at an AI reader could run shell commands with no permission prompt. Do not run this skill on a manuscript you did not write without a sandbox. Our rule that the manuscript is data (`rabbit-papers` guardrail 4) is the right defense, and this skill has no equivalent.
- The paper text is written to a fixed `/tmp/paper_text.txt` path in the SKILL's example command. Two concurrent runs would overwrite each other.
- The skill calls `arxiv.org` through a library, with a 5-second delay and four retries. Keywords from the paper are sent to a public service. This is expected for the feature, but it is a network call.
- No other injected text, telemetry, or fabricated claims seen in the files I read.

## Read

- SKILL.md (full)
- prompts/reviewer.md (first 30 lines)
- scripts/arxiv_search.py (first 15 lines)
- scripts/spawn_reviewers.py (search for subprocess and permission flags only)

Not read: README.md, prompts/metareview.md, prompts/reviewer_alignment_forum.md, the rest of spawn_reviewers.py.

Verdict: low
