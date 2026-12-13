# hanlulong/econ-writing-skill

URL: https://github.com/hanlulong/econ-writing-skill
Commit: f2bf7a2
License: MIT
Category: Academic Writing & Drafting

## What it is

An Agent Skill (`econ-write`) for economics papers. Its main file gives section formulas for the abstract, introduction, model, data, and conclusion, plus style rules, empirical reporting rules, and a 24-item checklist. Five markdown files back it up. A Claude Code and Codex installer ships with it. The advice is drawn from named economists' writing guides.

## Worth borrowing

- Field packs with a stated precedence rule. The skill says field conventions win over the applied-micro default, and lists macro, trade, and finance differences. Our `packs/cs-ml.md` already works this way. An `econ` pack is the obvious sibling. Source: `skills/econ-write/SKILL.md`, "Field-Specific Conventions".
- Statistical reporting checks for regression tables. Each table should name the clustering level, N, R-squared, fixed effects, and controls in the notes. Script can check LaTeX regression tables for "cluster" in the notes and for the required rows. Source: `skills/econ-write/SKILL.md`, "Regression Tables", and `latex-tips.md`.
- Null-result framing. Report a confidence interval and state the effect size the data can rule out. Model-judged, but a script can flag a sentence that says "no significant effect" with no interval nearby. Source: `skills/econ-write/SKILL.md`, "Presenting Null Results".
- Title length check. The skill sets a 12-word target and a 15-word limit, and warns against method words in titles. Deterministic. Our `rabbit-papers` skill does not appear to check title length, though I did not read its full check list. Source: `skills/econ-write/SKILL.md`, "Title Writing".
- Forward and backward reference check. Sentences such as "As we will see in Table 6" and "Recall from Section 2" often mean material is in the wrong order. A regex can find them. Source: `skills/econ-write/SKILL.md`, "Paragraphs".

## Anti-slop we are missing

- "The remainder of this paper is organized as follows." Script can match it. My grep of our lexicon and patterns found no hit. Source: `skills/econ-write/SKILL.md`, "Phrases to Delete".
- "It can be seen that" and "one can see that." Script can match both. My grep found no hit. Source: `skills/econ-write/SKILL.md`, "Voice and Perspective".
- "This paper contributes to the literature by." Script can match it. My grep of `patterns.md` found no hit. Source: `skills/econ-write/SKILL.md`, "Phrases to Delete".
- Bare "This shows" or "This implies" at the start of a sentence with no noun. Example: "This shows the effect is large." Script can flag a sentence opener that is "This" plus a verb. The fix needs a model, since "This regression shows" is the only repair. Source: `skills/econ-write/SKILL.md`, "Word Choice".
- Footnotes used for asides. Example: a `\footnote{Note that the sample excludes 2020.}` in a body paragraph. Script can count `\footnote` and flag asides by length. Source: `skills/econ-write/SKILL.md`, "Footnotes".

## Scripts and resources

- `skills/econ-write/review-checklist.md`: the three-reviewer audit and the 100-point rubric. Worth a read for the `audit` mode. The rubric weights are the author's, not measured.
- `skills/econ-write/SKILL.md`, "Revision Checklist": the 24 items. Several are script-checkable, such as the abstract word count and the title word count.
- `scripts/install.sh`: an installer that pins a tagged archive, checks archive members before extraction, stages the new copy, and keeps a backup. Read it if we ever ship a curl installer. Do not copy it, since it is long and most of it guards against problems our plugin does not have.

## Leave behind

- The skill contradicts our repo rule. It says to use em dashes and parenthetical asides because "real academics use these." Our voice rules forbid em dashes. Do not import that advice.
- The "after" examples in `examples/before-after.md` invent coefficients, sample sizes, and dollar figures. Example: a Turkish refugee study with a 2.3% wage effect. They are labeled as examples. A model that imitates them will invent numbers, which breaks guardrail 1 in `rabbit-papers`.
- Several attributions are unsourced. Example: "Top journals devote 25-30% of the introduction to results (Evans)." I did not check any of the cited guides, so none of these numbers are verified here.
- The installer is far larger than a five-file skill needs. It writes to `~/.openeconai`, keeps backups, and moves legacy directories. Our `install_host.py` already records what it changed. Keep ours.
- The `econ-write` README claims 50+ sources. The repository lists them in `sources/SOURCES_RANKED.md`. I did not open that file.

## Red flags

- The README install block is a prompt addressed to an AI agent. It tells the agent to install, back up, and migrate files, and adds "Do not ask me to run commands." That skips the user's chance to review file changes. Noted, not followed.
- Installers run from a `curl | bash` one-liner that fetches a tagged archive. The tag is pinned, which is good. The user still runs unreviewed shell code.
- No telemetry seen in the files I read. The test file exercises an optional `npx skills` install over the network, gated by an environment variable.

## Read

- README.md
- skills/econ-write/SKILL.md
- skills/econ-write/review-checklist.md
- skills/econ-write/latex-tips.md
- examples/before-after.md
- scripts/install.sh
- tests/test_plugin_package.py

Verdict: low
