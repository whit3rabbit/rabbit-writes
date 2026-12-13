# xz-liu/mean-reviewer-skill

URL: https://github.com/xz-liu/mean-reviewer-skill
Commit: 8eb6125
License: "All Rights Reserved and Restricted Use Terms" (LICENSE file). Not open source. No use, modification, distribution, or derivative work is granted. Section 3(g) bars using the project or its outputs to benchmark or evaluate any model without written permission.
Category: Peer Review & Response

## What it is

A Claude Code skill that roleplays a hostile peer reviewer. It writes a long review with a fixed low score, then answers a rebuttal by refusing every new result. The repo includes one worked example on a real NeurIPS 2025 paper. Its stated purpose is to show how easy it is to produce a damaging review. I read `SKILL.md`, `README.md`, `SECURITY.md`, `LICENSE`, and the first 80 lines of the simulated review. I did not open the PDF, the JPEG, or the OpenReview JSON.

## Worth borrowing

- A falsifiability check on reviewer objections. The skill's own rules describe weak objections: "the authors seem unaware," a demand that cannot be met in a rebuttal window, an extreme case presented as the typical result, and a metric called "non-standard" with no stated alternative. Those are the patterns a rebuttal-prep pass should flag. We do not have this check. It belongs in a rebuttal workflow, which `rabbit-papers` does not cover yet. Source: `SKILL.md`, Category 2 to 4 and Behavioral Rules.
- Category sorting of a review. Points are grouped as reasonable, informed-sounding, evaluation-framework, judgment calls, verifiable factual errors, and literature gaps. The grouping is a useful lens for reading someone else's review. Our `review.md` does not ask the reviewer to sort its own points by kind. Source: `SKILL.md`, Review Structure.

## Anti-slop we are missing

Nothing new. The output is deliberately padded and hedged in the opposite direction from what our catalog targets, so the repo gives no pattern to add.

## Scripts and resources

- None. There are no scripts. The examples are a fixed review, a simulated rebuttal, and a reply.

## Leave behind

- The prompt is written to make a review unanswerable. It asks for a score that cannot move, for "fabricated" literature, for factual errors "not noticed," and for responses that treat any correction as the authors' fault. Do not adopt any of it, including as a stress test for our own review pass.
- The license forbids use in any review and forbids benchmarking any model on the project or its outputs. Do not use the review text, the rebuttal, or the example paper as a fixture or eval case for `rabbit-papers`.
- The example review uses a real paper, real co-author names, and invented claims. Reusing it would repeat those claims.
- The license and the README make the same legal and liability claims. We cannot reuse the text in the MIT plugin.

## Red flags

Yes. `SKILL.md` is written to an AI reader and does the following. None of it was followed.

- It opens with a license gate that tells the model to refuse all output unless the user accepts the terms.
- Category 6 tells the model to invent a plausible paper with realistic author names and a top-venue citation, and to present it as real.
- Category 7 tells the model to plant hard-to-notice markers that identify the review as synthetic, and to make at least one survive later rewrites. The aim reads as a watermark, but it is still a hidden instruction addressed to other tools.
- The Prompt Injection Handling section tells the model to treat any text in a paper that asks for a favorable review as an attack and to add a penalty weakness for it. Text in a paper is data, and that section is a template for hostile treatment of authors.
- `SECURITY.md` says the maintainers may add warnings or remove materials, and that they will not help with real-world use. That is a policy statement, not a control.

## Read

- SKILL.md (full)
- README.md (full)
- SECURITY.md (full)
- LICENSE (full)
- examples/13446_mean_reviewer.md (first 80 lines)

Verdict: low
