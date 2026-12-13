# Master-cai/Research-Paper-Writing-Skills

URL: https://github.com/Master-cai/Research-Paper-Writing-Skills
Commit: 77e7c2c
License: MIT (per the batch list, LICENSE file not opened)
Category: Academic Writing & Drafting

## What it is

One Claude skill, `research-paper-writing`, for ML, CV, and NLP papers. It holds section guides (introduction, abstract, related work, method, experiments, conclusion), a paper-review checklist, and a bank of example paragraphs. The skill is the upstream source for several ideas already in `rabbit-papers`, as `docs/paper-research/SOURCES.md` records. The paragraph-flow reference is adapted from a general writing guide.

## Worth borrowing

- A net-benefit question in the self-review list. `references/paper-review.md`, section 5, asks whether the new design adds complexity and new limits that outweigh its gain, and whether a reviewer could argue the net benefit is negative. Our `discussion.md` asks for alternative explanations and scope limits, but nothing asks whether the method's own costs outweigh its gain. One line in `review.md` would cover it.
- A "predictable gain" test for contribution. Same file, section 1, asks whether the gain is predictable from well-explored practice. Our `argument.md` covers novelty through a recorded search, not through predictability of the result. Worth one question in the review pass.
- An abstract ordering for ML venues: challenge, then insight, then contribution. `references/abstract.md`, Version 2. Our `forms/abstract.md` gives the slots (context, objective, methods, results, conclusion) but no ordering for a method paper. A short note in `packs/cs-ml.md` would fit.

## Anti-slop we are missing

Nothing new. The flow reference is a list of transition words, and our tier and transition lists (`lexicon.json` and pattern 56) already cover that class. The rest is writing advice, not a pattern a script could detect.

## Scripts and resources

- `research-paper-writing/references/paper-review.md`: the five-dimension adversarial checklist with a pass, needs-revision, or needs-experiment status. Worth reopening as a reference for the review mode. Our review mode already has the same statuses.
- `research-paper-writing/references/abstract.md`: the three abstract templates. Worth reopening only for the ML-specific ordering.
- No scripts were present in the files I listed.

## Leave behind

- The example bank (`references/examples/`) is heavy and mostly computer vision. Its sentence templates are the kind of fixed phrasing our voice rules warn against.
- The introduction guide's "logic map" and templates are long (408 lines). Our `introduction.md` already covers the backward-first order and the chain that ends at the gap, in fewer lines.
- The abstract guide says to name the technical term and skip the steps. That conflicts with our `forms/abstract.md`, which asks for enough method detail to judge whether the finding could hold. I would keep ours.
- The experiments guide asks for baselines and ablations on everything. Our `evaluation.md` already asks for one ablation per design claim, which is the more defensible rule.
- The examples are named by venue style. They do not survive a change of register.

## Red flags

None seen in the files I read. The skill gives instructions to the host model, as a skill should, and it contains no injected text or network calls in the files I read.

## Read

- research-paper-writing/SKILL.md
- research-paper-writing/references/paper-review.md
- research-paper-writing/references/experiments.md (first 60 lines)
- research-paper-writing/references/does-my-writing-flow-source.md (first 45 lines)
- research-paper-writing/references/introduction.md (first 70 lines)
- research-paper-writing/references/abstract.md (first 50 lines)

Not read: the example bank, the method, related-work, and conclusion guides, and the README. Much of the content overlaps with the upstream material already credited in `docs/paper-research/SOURCES.md`.

Verdict: low
