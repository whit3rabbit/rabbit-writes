# voidful/academic-skills

URL: https://github.com/voidful/academic-skills
Commit: 71e9c42
License: MIT (LICENSE file, copyright 2026, no name given)
Category: Skill Suites

## What it is
A set of Claude skills for ML research: paper writing, paper review, paper reading, idea generation, experiment design, professor fit, and proof writing. Most of the prose and reference files are in Traditional Chinese, and a few are in English. Read in parts: the paper-writing skill and its rejection and flow references, the paper-review rejection patterns, and the experiment-design baseline and reproducibility files.

## Worth borrowing
- A simple-baseline floor (experiment-design/references/baseline-selection.md, section 2.3). The file asks for baselines that use no model at all: random, majority class, simple statistics, direct transfer with no adaptation, and human agreement. Its stated purpose is to show the task is not trivially solved, and a simple baseline that wins is itself a finding. Our `evaluation.md` asks whether alternatives are the strongest available, but nothing asks for a floor. Add one line. This is the most useful idea in the repository.
- Parameter counts and data overlap reported for every method (baseline-selection.md, section 3.1 to 3.4, fairness in size and tuning). Our `packs/cs-ml.md` asks for hyperparameter budget and compute but not parameter counts. Add parameter counts to the same list.
- Topic-sentence reading test (paper-writing/references/flow-and-clarity.md, "Topic Sentence 串讀法"). Pull the first sentence of each paragraph, read them in order, and ask whether the paper's logic is visible. Our draft mode has no such test. The same test appears in another repository in this batch, so it is a candidate, not a new idea. Add it to the audit mode as a one-line check.
- Paragraph-level failure modes (flow-and-clarity.md, "常見邏輯斷裂模式"). Leap (跳躍式論述), headless paragraph (無頭段落), boomerang (回力鏢, a topic is dropped and then reopened later), and reader-telepathy (假設讀者有超能力, a term used before it is defined or a step skipped). These are model-judged. Our engine has nothing at this level. Add them to the review pass as named items with a fix each.
- Reproducibility disclosure by section (experiment-design/references/reproducibility-checklist.md). The file splits required disclosures into hardware, software, seeds, training, and preprocessing, and gives the random-seed sources to list. Our `cs-ml.md` pack covers most of this in one list. The seed-source list is new.
- Cherry-picking check (baseline-selection.md, section 5.1). The fix is to include the field's accepted strong method and to report honestly where the method does not win. Our guardrail 3 already covers the second half. The first half is new in our text.

## Anti-slop we are missing
Nothing new in the sense of surface patterns. The Chinese writing rules are about structure, not phrasing.

## Scripts and resources
- `experiment-design/references/baseline-selection.md`, sections 2.3 (simple baselines) and 5.1 (cherry-picking). Worth reading again for the floor and the wording of the fairness rules.
- `paper-writing/references/flow-and-clarity.md`, sections "Topic Sentence 串讀法" and "常見邏輯斷裂模式" (about lines 9 to 42 and 217 to 286). The reading test and the failure modes.
- `paper-writing/references/rejection-prevention.md`. The self-check questions per section (Abstract: can it be understood without the body. Introduction: can you list three checkable contributions.) Short and usable as a checklist in the audit mode.

## Leave behind
- `paper-review/references/rejection-patterns.md`, "退稿模式的組合" (combinations). It says two weak patterns together can sink a paper and that one fatal item is enough. Our `review.md` says the opposite: several small points never add up to a sink. Neither is measured. Do not adopt either rule as written. Keep ours, and state the disagreement in the review checklist if it matters.
- The scoring rubric (paper-review/references/scoring-rubric.md) and the review form with numeric scores. Our `rabbit-papers` gives no score.
- The `professor-fit-analyser` skill (732 lines, with an email template and outreach playbook) is about the user's career and contacts. Out of scope and it touches named third parties.
- The proof-writer and idea-generation skills are outside what `rabbit-papers` does.
- The paper-writing skill is framed around top ML conferences (its description says so). Any venue expectation it states is unsourced in the files I read. Our guardrail 5 says venue rules come from the call for papers.

## Red flags
- None seen in the files read. A search for ignore-previous phrasing, AI-reader addressing, and network commands returned no hits in these files.
- The professor-fit skill builds outreach emails to named academics. Not an injection. It is a feature that handles personal data about third parties, so it is out of our scope.

## Ideas that depend on Chinese-language context
- The simple-baseline floor, the parameter-count rule, the seed-source list, and the cherry-picking rule are language-neutral and carry over to English.
- The rejection combinations and the 30-second rule are advice in Chinese about Chinese-language review culture and do not carry over as written.

## Read
- SKILL.md for paper-writing (first 12 lines, metadata and purpose)
- paper-writing/references/rejection-prevention.md (full, 30 lines)
- paper-writing/references/flow-and-clarity.md (headings, lines 9 to 42, lines 217 to 286)
- paper-review/references/rejection-patterns.md (headings, lines 217 to 237)
- experiment-design/references/baseline-selection.md (headings, lines 60 to 81, 163 to 185)
- experiment-design/references/reproducibility-checklist.md (headings only)
- grep for injection and network terms across the repository

Verdict: medium
