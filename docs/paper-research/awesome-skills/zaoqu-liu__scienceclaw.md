# zaoqu-liu/scienceclaw

URL: https://github.com/zaoqu-liu/scienceclaw
Commit: 99079ce
License: MIT
Category: Skill Suites

## What it is

A science research agent built on the OpenClaw framework, with one prompt file (`SCIENCE.md`) and about 275 domain skills, most of them database clients (about 77 databases). The writing-relevant skills are `humanizer` and `humanizer-zh`, `scientific-writing`, `manuscript-review-revise`, `writing`, and `citation-management`. The rest is tooling outside our scope.

## Worth borrowing

- False ranges as a named pattern. "From X to Y" where X and Y do not sit on a shared scale, such as "from the Big Bang to dark matter." Source: `skills/humanizer/SKILL.md` (pattern 12). It is not in our 63-item catalog. A regex on "from X to Y" is noisy, so the check is a model read, with a regex only to find candidates.
- Score-free self-check after an edit. The humanizer asks for a final pass that names what still reads as machine text, then revises. Source: `skills/humanizer/SKILL.md` (Your Task, step 6). We already refuse a score, and our `--against` guard covers the revision. The useful part is the instruction to list remaining tells before editing, which our `review` mode does in its own way.
- Figure self-sufficiency. Each figure should be understandable from its caption alone. Source: `skills/manuscript-review-revise/SKILL.md` (Phase 2, factor 3). Our `figures-tables.md` already says a reader who skips the body should not be misled. Nothing new, but it is a clean test to quote.
- Title with the finding in it. The title should name the key finding or quantitative result, not a topic. Source: `manuscript-review-revise/SKILL.md` (Phase 2, factor 1). Our abstract form covers searchable titles but not the finding-in-title test. Model-read.

## Anti-slop we are missing

- False range, made-up example: "the course runs from cell biology to the future of medicine." Model-read, with a regex pre-filter. Source: `humanizer/SKILL.md` (pattern 12). Not in `ours.md`.

Nothing new in the rest of the humanizer's 24 patterns. They map to items already in `ours.md`: significance inflation, notability, -ing analyses, promotional language, vague attribution, challenges sections, AI vocabulary, copula avoidance, negative parallelisms, rule of three, synonym cycling, em dashes, boldface, inline headers, title case, emoji, curly quotes, collaborative artifacts, cutoff disclaimers, sycophancy, filler, excessive hedging, and generic conclusions.

## Scripts and resources

- `skills/humanizer/SKILL.md`: 24 pattern categories with before and after examples, one line. Check the license of the Wikipedia guide it cites before copying any text.
- `skills/humanizer-zh/SKILL.md`: the same 24 categories in Chinese. The categories carry over to English. The Chinese word list does not. Report those separately.

## Leave behind

- The "soul" section of the humanizer. It tells the editor to add opinions, first person, feelings, and mess. That invents voice and claims the author did not make. It breaks our rule against fabricated content, and it is the wrong goal for academic prose.
- The humanizer's rewrite loop, "make it not obviously AI generated." That is a detection-avoidance target, and we do not write to it.
- The 1 to 10 quality score in `humanizer-zh` (five dimensions, 50 points, with "authenticity" as a dimension). We refuse scores, and the authenticity dimension is a judgment we cannot make reliably.
- The weighted manuscript score with accept, minor, major, and reject bands (`manuscript-review-revise`, Phase 1). Weights are asserted, not validated.
- "Citation-impact heuristics" (`manuscript-review-revise`, Phase 2). Ten presentation factors are said to predict citation impact, with no source. Do not present them as predictors.
- `scientific-writing` rules that conflict with venue policy: never use bullet points in any manuscript, and never use labeled abstract sections. Structured abstracts and list-heavy methods are normal in many venues. Guardrail 5 says the venue wins.
- Reference recency as a quality factor (`manuscript-review-revise`, Phase 2, factor 9). Recency is not evidence of quality.

## Red flags

- Unsourced attribution. `manuscript-review-revise` says it is "inspired by APRES (ICLR 2026)" and names a lab in the description. I did not check the paper, so treat the attribution as unverified.
- Unvalidated predictive claims. The citation-impact factors and the weights are presented as predictors with no evidence in the files read.
- Lineage. `humanizer` says it is based on Wikipedia's "Signs of AI writing" guide. Its content is a close relative of that guide, so license and attribution should be checked before any text reuse.
- The `scientific-writing` skill says never to use labeled sections or bullets. That is a style position stated as a rule, and it conflicts with venue policy.
- No injection text, hidden instructions, or telemetry seen in the files searched. Searches covered telemetry, webhook, ignore-previous, and base64 patterns across the repo, with hits only in tool docs and the skill files that legitimately use those words.

## Read

- README.md (first 30 lines)
- skills/humanizer/SKILL.md (front matter, Your Task, Personality and Soul, headings for all 24 patterns, pattern 12 in full)
- skills/humanizer-zh/SKILL.md (headings, pattern 12, and the quality score section at lines 440 to 459)
- skills/manuscript-review-revise/SKILL.md (lines 5 to 60, and the search hits for the citation-predictive heuristic)
- skills/scientific-writing/SKILL.md (front matter, and rule lines by search)
- skills/writing/SKILL.md (overview lines only)
- skills/reproducibility-checklist/SKILL.md (overview lines only)

Not read: the other 260-plus domain skills, `SCIENCE.md`, the OpenClaw config, the Docker and channel setup, and the rest of the scientific-writing skill's body.

Verdict: low
