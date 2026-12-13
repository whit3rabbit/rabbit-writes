# shaowen-ye/manuscript-review-skill

URL: https://github.com/shaowen-ye/manuscript-review-skill
Commit: b96f135
License: MIT (LICENSE file)
Category: Peer Review & Response

## What it is

A Claude Code skill that runs six simulated reviewers (architecture, theory, methods, application, journal editor, senior collaborator) over a manuscript, scores each section from 1 to 10, and builds a bilingual English and Chinese `.docx` with a score matrix and a priority list. Review text is in Chinese. The generated document is built by a JavaScript scaffold. I read `SKILL.md`, `README.md`, `references/agent-profiles.md`, and `CHANGELOG.md`. I did not open `template/scaffold.js`, `references/docx-js-api.md`, or `中文说明.md`.

## Worth borrowing

- A must-ask question set per reviewer role. Each role has three or four questions it must answer for each section, such as "what is the one claim this section makes" and "does this section deliver on what the last one promised." Our `review.md` has six checks, but no per-section question list. Source: `references/agent-profiles.md`, Must-Ask Questions.
- Stay in role. Each reviewer covers its own domain and may flag another's concern, but not comment on it. Our `review.md` does not split the pass by role. Source: `SKILL.md`, Mandatory Review Principles, item 8.
- A "red flags for everyone" list that every reviewer checks regardless of role. The list includes overclaiming ("demonstrates" on observational data), selective reporting (favorable results in the main text and unfavorable ones buried in the supplement), and tautology ("X matters because X matters"). Overclaiming is in our strength ladder. Selective reporting across main text and supplement and tautology are not in our catalog. Source: `SKILL.md`, Red Flags to Always Catch.
- Venue limits as counted hard constraints. Their journal table sets a significance statement at 120 words and checks the count, with an "over the limit means desk reject" note. Our `rabbit-papers` names venue limits but never counts them. A word-count check against limits the author pastes from the call would fit. Source: `agent-profiles.md`, Agent E.
- Figures numbered in order of first citation, checked as a rule. Our `figures-tables.md` says each figure must be referenced, but it does not say the numbers must follow first appearance. A script can check that from the text. Source: `agent-profiles.md`, Agent E, and its example.

## Anti-slop we are missing

- Tautology. "X is important because X matters." It needs a model to see, but a regex on "because" followed by a repeated noun phrase can find candidates. Source: `SKILL.md`, Red Flags.
- Passive-voice share as a section statistic. The file says "flag over 50 percent passive." No number is given for how that share is counted, so I would not port it as is. Source: `agent-profiles.md`, Agent E.

## Scripts and resources

- `template/scaffold.js` (not read): the docx builder, with a score table helper. Only relevant if we ever produce a Word review.
- `references/docx-js-api.md` (not read): the docx library reference, which the changelog says covers the scaffold's failure modes.

## Leave behind

- The scoring scale is built for a review that scores a manuscript. Our `rabbit-papers` gives no score by design, so the 1 to 10 scale and its frequency bands do not apply.
- Instructions push the model to be harsh by default. "Assume the manuscript has serious problems until proven otherwise" and "the average manuscript scores 5 to 6" bias the output. Our guardrails ask for evidence per finding instead.
- The example critiques name specific papers (for example, a 2015 freshwater study and a 2006 occupancy model) and specific numbers. I did not check any of them. Do not treat them as citations or reuse them as examples.
- Agent F's cover-letter advice and Agent E's 60-second desk test are about submission strategy, not manuscript checks. Out of scope for us.

## Red flags

None seen in the files read. The skill tells the model to use `pandoc` and `soffice`, which are normal tools. No network calls in the files read.

## Read

- SKILL.md (full)
- README.md (full)
- references/agent-profiles.md (full)
- CHANGELOG.md (full)

Verdict: low
