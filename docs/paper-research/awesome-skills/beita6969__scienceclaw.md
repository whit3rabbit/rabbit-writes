# beita6969/scienceclaw

URL: https://github.com/beita6969/scienceclaw
Commit: 6a9907d
License: MIT (LICENSE, Copyright 2025 Peter Steinberger)
Category: Autonomous Research Systems

## What it is

An agent system for science, built on the OpenClaw gateway (the README says so), with a large skill set of roughly 300 folders. Most are generic domain skills (genomics, chemistry, astronomy, drug discovery, data tools) or personal-app connectors. The paper-related skills are short, generic checklists. I read those and nothing else.

## Worth borrowing

- **Reproducibility checklist keyed to a reporting guideline.** The checklist asks which reporting guideline the study follows (STROBE, CONSORT, PRISMA, ARRIVE, MIQE) and whether the checklist is submitted with the manuscript. Why it helps: `rabbit-papers` names venue rules but not study-type guidelines. Adding a study-type-to-guideline pointer is a small, concrete change. Venue still outranks it. File: `skills/reproducibility-checklist/SKILL.md`, Reporting Standards.
- **Seed and environment recorded as checklist items.** Random seeds fixed and documented, an environment file, and a reproduction README. Why it helps: our `method.md` asks for versions and `evaluation.md` for runs and spread, but neither names seeds or an environment file. File: `skills/reproducibility-checklist/SKILL.md`, Code Availability.
- **Pre-registration deviations documented.** A deviation from the registered plan is listed with its justification. Why it helps: our `method.md` asks for choices made where the plan did not cover a case, but not for departures from a registered plan. File: `skills/reproducibility-checklist/SKILL.md`, Pre-Registration.

## Anti-slop we are missing

Nothing new. The writing checklist in `scientific-writing/SKILL.md` lists "It is well known that," weak openings, redundancy such as "past history," and pronouns with no referent. Our catalog covers each of these already.

## Scripts and resources

- `skills/scholar-evaluation/SKILL.md`: an eight-dimension rubric with a five-point scale and a score script (`scripts/calculate_scores.py`, not opened). It is a usable list of what a reviewer checks, but its scoring runs against our rule of no score in an audit.
- `skills/venue-templates/references/reviewer_expectations.md`: "what gets a paper rejected" lists per venue family, with sample reviewer concerns. The ML list is close to our `review.md` and is worth a glance when we extend it. Its red flags include "implementation details are in the supplementary" and "we leave ablations for future work." Labrat's skill makes the same supplement point.

## Leave behind

- The scope is too wide for us. Most of the repository is domain analysis and personal-app connectors, and none of it is writing support.
- The paper-writing skill is generic. It has no voice, no measured rules, and no check on whether a number traces to its source.
- The 5-point rubric and the score script conflict with our rule of reporting findings without a score.
- The LICENSE text names Peter Steinberger as the copyright holder, while the repository is under beita6969. The README says the repo is built on OpenClaw, so the file may be carried over from upstream. I did not verify the chain of title.

## Red flags

- The skill set includes connectors to personal accounts and credential stores, such as `1password`, `apple-notes`, `imsg`, `discord`, `slack`, `things-mac`, `trello`, and `voice-call`. Installing the agent gives it reach into those services. I did not open any of them.
- `README.md` line 45 points to a companion benchmark on Hugging Face (`ScienceClaw-Eval`). I did not check it.
- None seen in the four paper skills I read. `fact-verification` is generic and contains no injected instructions.

## Read

- `skills/paper-writing/SKILL.md`
- `skills/peer-review/SKILL.md`
- `skills/fact-verification/SKILL.md`
- `skills/reproducibility-checklist/SKILL.md`
- `skills/scientific-writing/SKILL.md` (section headings, and the Writing Quality Checklist)
- `skills/scholar-evaluation/SKILL.md` (section headings, and Steps 2 and 3)
- `skills/venue-templates/references/reviewer_expectations.md` (section headings, and the ML rejection and red-flag sections)
- `LICENSE` (first lines)
- `README.md` (grep for OpenClaw, Peter, and the benchmark link only)

Not read: the other roughly 290 skills, the `scienceclaw-benchmark-for30` to `-52` folders, `citation-management` (969 lines), `venue-templates/SKILL.md` (688 lines), `review-writing`, `scientific-manuscript`, `extensions/`, and `src/`.

Verdict: low
