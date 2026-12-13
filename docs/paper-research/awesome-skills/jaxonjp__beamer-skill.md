# jaxonjp/beamer-skill

URL: https://github.com/jaxonjp/beamer-skill
Commit: e25e9fe
License: MIT (LICENSE file). The copyright line reads "Noi1r", not the repo owner.
Category: Submission, Formatting & Conversion

## What it is

A Beamer slide skill for Claude Code, Codex, Cline, and Copilot, built around a `beamer/SKILL.md` with numbered hard rules, actions (`create`, `review`, `audit`, `pedagogy`, `excellence`, `validate`, `visual-check`, `extract-figures`), and a compile path that can run on a remote XeLaTeX service. Written for teaching decks, with a USTC default.

## Worth borrowing

- **Severity counts with a rubric, reported per dimension.** `review-actions.md` gives a table of Critical, Major, and Minor per dimension, plus a score word, and a card for each issue with location, current text, proposed text, and severity. The issue card is a clean template for our `audit` findings. Our `paper_check.py` report gives priority, line, label, and the matched text for each finding (`report()` in `scripts/paper_check.py`), but no proposed replacement, and the engine's safe autofix covers only a few mechanical cases. Worth copying the card format, without the score word (see Leave behind).
- **Fix the layout by the least invasive step first.** The spacing-first order is: reduce vertical space, consolidate lists, move display math inline, shrink the figure, and only then drop font size (`review-actions.md`, "Spacing-First Fix Principle"). The same ordering applies to a paper that is over its page limit: tighten the prose before cutting a result, and never cut a limitation. Our guardrail 3 already says limitations stay. The ordering is the new part.
- **Deck-level checks that do not read content.** `validate` counts overlay commands, box uses, and `\tiny` in the `.tex` source, and reads the log for overfull boxes and undefined citations (`review-actions.md`, "validate"). Our checker already reads the source and the bib, but does not count the log. Adding a log read for undefined citations would catch what the source check misses, for example a macro that defines a key at build time.
- **Adversarial questions, derived from the material.** The `devils-advocate` action asks five to seven pointed questions, one per category (ordering, prerequisites, notation conflicts, cognitive load, standalone readability). Our `review` mode already does this. The category list is a useful checklist to add to `references/review.md`, especially "notation conflicts", which our `argument.md` covers only as one name per concept.

## Anti-slop we are missing

- **Telegraphic bullets with a word cap.** Each bullet is at most two lines, about fifteen words, and a slide must contain a substantive element (`beamer/SKILL.md`, hard rules 8 and 9). This is a checkable length rule, but it is for slides. A paper's bullet list in a contribution list would fit the same test. Example I made up: a contribution bullet of forty words with three clauses is a sign the bullet is two claims. A word count can flag it. A model is needed to judge whether it is two claims.
- **Repeated box types as emphasis.** "Max 2 colored boxes per slide" (hard rule 2) is an emphasis-fatigue rule. The paper analogue is bold or italic used for more than a few phrases in a section. We have pattern 50 (bold overuse), which already covers this.

## Scripts and resources

- `beamer/references/review-actions.md`: the review, audit, pedagogy, and validate definitions in full. Worth reopening for the issue card and the log checks.
- `beamer/SKILL.md`, section 1 (hard rules 1-15): the rules are slide-specific. Read rule 10 for the "compile warnings do not prove no overflow" point, which matches our "check the exported page" rule for figures.

## Leave behind

- **A default author is stamped into every deck.** `\author{USTC_Jaxon-JP(最闲的下饭菜)}` and a university name are the default in the preamble, used unless the user overrides them (`beamer/SKILL.md`, section 0, and `AGENTS.md`). A skill that writes a named person's identity into a user's output by default is the wrong default. We should never ship a default author.
- **Score words from counts.** "Excellent" is 0 to 2 critical issues, "Good" is 3 to 5, and so on (`review-actions.md`, Quality Score Rubric). Counting issues into a grade gives a false precision, and it is the thing our `paper_check` avoids by design ("No score").
- **Remote compile by default.** The compile action sends the deck to a third-party platform, see Red flags.
- **Teaching-deck pedagogy.** The thirteen patterns (motivation before formalism, worked example after a definition, and so on) are for lectures. They do not transfer to papers, where the reader has no speaker.
- **Chinese-only parts.** The USTC platform, the Chinese deck titles and prompts, and the Chinese README are Chinese-facing. The hard rules and review categories carry over to English. The platform does not.

## Red flags

- **Unpublished content goes to a third-party service.** `beamer/SKILL.md`, 2.1: the compile path has the agent add a second Git remote pointing to `latex.ustc.edu.cn`, then push the deck to it "immediately" after each version. It asks for the user's Git token. This sends the user's unpublished slides and their credential to an outside host. Under our rules, that needs the user's yes first, and the skill does not ask. It is the strongest concern in the repo.
- **Repository configuration is changed.** The same section adds a remote to the user's repo. Documented, but a change to `.git/config` the user did not request.
- **Default identity.** See Leave behind.
- No injection text seen in `SKILL.md`, `review-actions.md`, or the preamble. No telemetry seen.

## Read

- `beamer/SKILL.md` (preamble, section 1 hard rules, sections 2.1, 2.8, and 3)
- `beamer/references/review-actions.md` (full)
- Grepped across the repository for `USTC_Jaxon`, `token`, and `remote` in the README and the author lines

Not opened: `beamer/AGENTS.md` (a copy of the same workflow for another host. I checked only the default-author line), `beamer/references/create-workflow.md`, `beamer/references/tikz-standards.md`, `README.zh-CN.md`, `.clinerules/beamer.md`, `.github/copilot-instructions.md`.

Verdict: low
