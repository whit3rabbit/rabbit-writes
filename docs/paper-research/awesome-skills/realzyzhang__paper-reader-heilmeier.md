# realzyzhang/paper-reader-heilmeier

URL: https://github.com/realzyzhang/paper-reader-heilmeier
Commit: 9856847
License: MIT (LICENSE, Zhiyao Zhang, 2026)
Category: Reading, Summarization & Q&A

## What it is

A single-prompt skill that turns a research paper into one response built on Heilmeier's Catechism, with seven questions instead of a separate summary. Each question has its own rules on whether the agent may add opinion and whether it may cite outside sources. The repository is one SKILL.md, a README, and one example output (DeepSeekMath).

## Worth borrowing

- Label each sentence as the paper's or the reader's. The skill allows opinion only in some questions, and each opinion must start with a fixed first-person marker such as "In my opinion," or "My read is." Questions 1 and 3 are paper-only, and the marker is banned there (SKILL.md, "Attribution rules"). `rabbit-papers` ties claim strength to evidence through the claim ladder, but it does not mark who said a sentence, the paper or the reader. This is the third repository in this batch to split author-stated from reader-inferred text (see also `flyer-li__paper-analyst` and `kingslayer-bot__paper-reading-skill`), so the pattern is common. It is cheap to add to a `rabbit-reads` cheatsheet template: a fixed marker for our gloss, and no marker for the book's words.
- A per-section opinion budget. Each question states whether opinion is allowed, and whether outside citations are allowed. The idea maps onto `rabbit-papers` review mode, which could state that the methods section allows no reviewer judgment and the discussion does. It is a small addition, not a new mode.
- Math escape rule. The skill says to write `\lbrace` and `\rbrace` for curly braces in display math, because it claims GitHub's Markdown renderer strips the backslash from `\{`. I did not check that claim against GitHub. If it holds, a check for `\{` inside `$$` blocks in a Markdown paper would catch a real rendering failure. The check belongs in `paper_check.py` for `.md` input, and it needs a test on a real GitHub render before it ships.
- Search before you cite, in the same turn. Every outside citation must come from a search run in that turn, with one carve-out: repeating what the paper says about its own reference. Our `references/related-work.md` says to cite only what somebody has read, which is stricter in one way and silent on search provenance. Adding "the search is the evidence for the citation" would close that gap for `--lookup` results.

## Anti-slop we are missing

Nothing new that a script could detect. The rules are about structure (short paragraphs, lead with a one-sentence answer, no repeated point across questions) and about dashes, which our engine already flags. The repetition rule is a judgment call a model reads, not a regex.

## Scripts and resources

None. The skill is prose only.

- `example/deepseekmath.md`: an example output. Useful as a reference for what a dense, scannable paper summary looks like, although its opening section reads as a list of facts rather than a claim we could check.

## Leave behind

- The Heilmeier frame is written for funded proposals, and the repository adapts it to finished papers. That works, but it is an adaptation, and the skill says so. For `rabbit-papers` the argument structure in `references/argument.md` is a better fit for a manuscript under review.
- The question-level rule that bans opinion in Q1 and Q3 does not stop the model from inserting opinion into the other answers. Nothing checks it.
- Citations in Q4 to Q6 depend on live web search, so the same paper can get different citations on different runs.
- The README uses emoji throughout. Our repository style does not, so none of its formatting goes in.

## Red flags

None seen in the files read. No network calls in the repository itself, since it has no scripts. The skill does not ask the agent to act beyond reading the paper and writing the response.

## Read

- SKILL.md (full, 130 lines)
- README.md (full, 37 lines)
- example/deepseekmath.md (first 70 of its lines)

Verdict: low
