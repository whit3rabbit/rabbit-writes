# alfonso0512/research-writing-skill

URL: https://github.com/alfonso0512/research-writing-skill
Commit: 71ccc6a
License: MIT
Category: Academic Writing & Drafting

## What it is

A Chinese-language prompt library of 30 templates for paper writing, covering translation, polishing, de-AI rewriting, logic checks, figure captions, rebuttals, and grant proposals. Each prompt is a standalone file the user pastes into a chat window, plus two small Python scripts for LaTeX escaping and title case.

## Worth borrowing

- Abbreviation audit as a separate pass. Its prompt checks four things: a long term that appears three or more times earns an abbreviation, a term used once or twice should stay spelled out, every abbreviation gets its long form at first use, and no concept may carry two short forms. It also flags an abbreviation defined and then never used again, and a paragraph that stacks more than five different abbreviations. Our `rabbit-papers` skill tells the author to "define every abbreviation" in captions (`skills/rabbit-papers/references/figures-tables.md`) but has no check for it. The rules are deterministic enough for a script: find `Long Form (ABBR)` definitions, count tokens, compare against later uses. Source: `references/prompts/10-abbrev-check.md`.
- Abstract rules: no citations, no undefined abbreviations, and only very common acronyms in the abstract. Ours covers citations and abbreviations in `skills/rabbit-writes/references/forms/abstract.md`, so this is mostly confirmation. The "no abbreviation in the title" rule is not there yet and is cheap to add to the same form file.

## Anti-slop we are missing

- Nothing new. The prompt's list of overused AI words (`leverage`, `delve into`, `tapestry`) is already in `tier1` and `tier1_phrases` of the lexicon.
- Mechanical connective removal ("First and foremost", "It is worth noting that"). Already in `clarity_phrases` and the throat-clearing pattern.

## Scripts and resources

- `scripts/escape_latex.py`: escapes `% _ & #` in plain text while leaving `$...$` math alone. Compare against our new `skills/rabbit-writes/scripts/rwlib/latex_text.py` before deciding anything. I did not open that file, so I cannot say whether it already does this.
- `scripts/title_case.py`: converts headings between Title Case and sentence case. Our `title case headings` pattern detects the style but does not convert it. Low value unless we want a fixer.

## Leave behind

- The 1 to 10 rating from the simulated reviewer prompt (`references/prompts/16-simulate-reviewer.md`). Our `review.md` correctly refuses a score, and a number on a review invites the author to argue with the number instead of the finding.
- "Output the rewritten text directly, without additional commentary" and the de-AI prompts that rewrite in one shot. Our engine makes minimal edits and runs a guard. A one-shot rewrite of a manuscript is the kind of change the `--against` guard exists to catch.
- The logic checker's "挑刺王" (picky judge) framing that tells the model to ignore word choice. Our `review.md` has the same stance with severities, so nothing to add.
- The prompts use `{{PAPER_TEXT}}` placeholders and rely on a chat window. Nothing here is tested. There is no test directory.

## Red flags

None seen in the files read. The README and SKILL.md make no network calls and ask the reader to do nothing. The prompts contain no instructions to the model beyond their stated task.

## Read

- `SKILL.md`
- `README.md` (first 25 lines only)
- `references/prompts/07-zh-deai.md` (first 20 lines)
- `references/prompts/08-en-deai.md`
- `references/prompts/09-logic-check.md`
- `references/prompts/10-abbrev-check.md`
- `references/prompts/16-simulate-reviewer.md`
- `scripts/escape_latex.py` (first 30 lines only)
- `LICENSE` (first 15 lines)

Not read: the other 21 prompts, `scripts/title_case.py` beyond its name and the SKILL.md description, `DEPLOY.md`, `QUICKSTART.md`, `CHANGELOG.md`.

Chinese-language note: the prompts are written in Chinese, so the de-AI rules (items 6 and 7 of the Chinese prompt) do not carry over directly. The abbreviation rules carry over to English as written above, because they are about counts and positions, not wording.

Verdict: low
