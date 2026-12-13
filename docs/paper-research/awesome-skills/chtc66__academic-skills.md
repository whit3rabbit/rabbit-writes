# chtc66/academic-skills

URL: https://github.com/chtc66/academic-skills
Commit: 126e235
License: MIT (LICENSE file, 2026)
Category: Academic Writing & Drafting

## What it is

Eight Chinese-language skills for an AI and NLP research group: single-paper reading cards, survey drafts, arXiv digests with Feishu push, rebuttal drafts, experiment-log summaries, benchmark extraction, gap analysis, and weekly lab updates. Each skill is a SKILL.md with short reference templates. The README and overview are in Chinese, with the skill bodies also in Chinese.

## Worth borrowing

Note: most ideas below only work for the English writing this plugin targets when restated. The Chinese sentence templates do not carry over, and I list only the rules.

- Declare the evidence level of the source before any summary. `paper-deep-note` asks the reader to say whether the input was full text, partial body, abstract only, or title only, then weakens method and result claims to match. Source: `paper-deep-note/SKILL.md`, workflow step 1 and the evidence rules. Our `rabbit-reads` may already do something like this. I did not check it.
- Failure analysis with a confidence label. `experiment-log-summarizer/references/error_analysis_template.md` asks for the observed problem, the known evidence, candidate causes by layer (model, data, training, evaluation, implementation), the smallest check that would test each cause, and a high, medium, or low confidence with a reason. Our `evaluation.md` says to report results that went against you, but gives no shape for diagnosing them. This would fit as one subsection there.
- A "reading gap" test for gap claims. `research-gap-finder/SKILL.md` asks whether a candidate gap is real, an engineering opportunity, an evaluation gap, or only literature the author has not read. Our `argument.md` splits structural from quantitative gaps and requires a recorded search before a novelty claim, but it never asks whether the gap is simply unread. One added line would cover it.
- Separate evidence from guesses in any written summary. `experiment-log-summarizer/SKILL.md` does this explicitly. Our guardrail 2 and the claim strength ladder cover the same ground, so this is only confirmation.

## Anti-slop we are missing

Nothing new. The repository has no anti-slop rules. Its tone guide in `review-rebuttal/references/tone_guidelines.md` bans the Chinese equivalent of "obviously" in rebuttals. Our lexicon already covers that class in English.

## Scripts and resources

- `tools/validate_repo_structure.py`: checks repo layout. Not opened, and not worth reopening for us.
- `paper-feishu-digest/scripts/arxiv_digest.py`: arXiv digest with conservative scoring. Not opened. It is out of scope for the plugin.
- `review-rebuttal/references/review_taxonomy.md`: a concern taxonomy with three action classes (must add experiment, clarify, acknowledge limit). Our `review.md` already has severity and status (fix text, needs experiment, keep), so only read it for the wording.

## Leave behind

- `survey-writer/SKILL.md` asks for a sentence at the top stating that the survey covers only the supplied materials. Our `argument.md` says not to append disclaimers and to put scope words inside the claim. These two rules disagree. Ours is the better rule, because a disclaimer gets dropped when a sentence is quoted alone.
- Rebuttal support is only partly built. `review-rebuttal` covers rebuttal drafting, but `rabbit-papers` already lists rebuttal letters as deferred in `docs/paper-research/SOURCES.md`.
- The tone rules ("the paper wording could be clearer" in place of "the reviewer misread") are sound, but they are one line of advice and need no skill.
- Templates are generic. The related-work patterns in `survey-writer/references/related_work_patterns.md` are sentence frames in Chinese and say nothing we do not already say in `related-work.md`.

## Red flags

None seen. The repository has no network calls in the files I read, no telemetry, and no text aimed at an AI reader beyond the skill instructions themselves.

## Read

- README.md (first 40 lines)
- skills-overview.md
- review-rebuttal/SKILL.md
- review-rebuttal/references/tone_guidelines.md
- review-rebuttal/references/review_taxonomy.md
- survey-writer/SKILL.md
- survey-writer/references/related_work_patterns.md
- experiment-log-summarizer/SKILL.md
- experiment-log-summarizer/references/error_analysis_template.md
- paper-deep-note/SKILL.md
- research-gap-finder/SKILL.md
- LICENSE

Verdict: low
