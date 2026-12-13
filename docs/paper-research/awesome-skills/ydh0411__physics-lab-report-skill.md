# ydh0411/physics-lab-report-skill

URL: https://github.com/ydh0411/physics-lab-report-skill
Commit: 91fcb60
License: MIT (code and docs). Course templates and assets are not MIT and are not in our scope.
Category: Lab report writing (physics, Chinese university course), with a prose lint

## What it is

A personal workflow for UESTC physics lab reports: a SKILL.md router, seven-stage workflow, a writing policy, a calculation and layout checklist, 11 experiment cards, and `scripts/lint_writing.py`. The lint is the part that overlaps our engine. I read SKILL.md, the lint script, writing-policy.md, calculation-layout-qa.md, README.md, one experiment card, and the bad-prose fixture. I did not read course-workflow.md, course-profile.md, INSTALL.md, the other check scripts, or the CI file.

## Worth borrowing

- A defensive-prose rule family. Rules DEF-1 to DEF-6 catch template or process declarations ("We use the provided template"), stacked hedges ("might potentially suggest"), self-justification ("To ensure rigor", "to avoid misunderstanding"), imagined objections ("Some may argue"), and textbook-section narration. Our engine's lexicon has "serves as" and "plays a crucial role" but none of the defensive phrases. I grepped `skills/rabbit-writes/scripts` and `references` for six of them and found no hit. Grep was narrow, so confirm in `lexicon.json` before adding. Source: `scripts/lint_writing.py`, `RULES`.
- An allowed-exceptions list next to the bans. OK-1 (one layer of hedging), OK-2 (real assumptions, stated once where used), OK-3 (anomalous data kept and explained). Each ban has a matching keep rule, so the lint cannot push a writer to delete a true limitation. Our `patterns.md` has carve-outs for quotations but not for hedges or assumptions. Source: `references/writing-policy.md`, section 7.
- Rule ids that match the reference doc one to one. `--list-rule` prints the same ids the policy uses, so a hit cites a rule a human can read. Our scanner reports pattern names, not policy sections. Source: `scripts/lint_writing.py`, `print_rule_table`.
- Sign-off by number, not by rule. The writing policy says a sig-fig or rounding rule belongs in the number ("d = 0.126 ± 0.002 mm"), never in a sentence explaining the rule. This is the same instinct as our "no narration of method" checks, stated more precisely. Source: `references/writing-policy.md`, DEF-5.
- Calculation checklist per experiment card. Each card lists formula, input constants, expected table shape, and common pitfalls. The useful part for us is the "Common Pitfalls" section, which names specific errors (for example, viscous drag in a static force balance). This is a domain pack pattern, not a general engine feature. Source: `references/experiments/millikan-oil-drop.md`.
- A fixture pair in CI. `tests/fixtures/bad-prose.md` must exit 1 and `good-prose.md` must exit 0, so the rules cannot quietly stop matching. We already have a similar habit in `test_validate_checks.py`, so this is a confirmation rather than a new idea.

## Leave-behind

- AI-9 bans the em dash (and `--`) in the lint, while the policy text says to use commas or parentheses. Our repo rule agrees. Do not copy the course-facing prose, which is about a Chinese course and a specific template.
- AI-7 flags every exclamation mark in prose, including in a quoted command or a formula note. This is a blunt rule that the policy text itself does not ask for.
- AI-1 matches `robust` and `comprehensive` with no context. The policy admits "robust optimization" would be a false positive and says to check by hand. A density rule would be better than a word match.
- AI-3 (synonym rotation) uses a fixed word list ("device", "rig", "instrument"). Two of these are normal in a lab report that names several instruments. The lint only fires at three or more near-synonyms in one paragraph, so the false-positive cost is small, but the list is hand-picked.
- Sentence splitting is a regex that treats a period followed by a lowercase letter as a non-break. Good enough for a lab report, not for general prose.
- Hard-coded Chinese advice strings in the lint output and rule text. Not a problem for them, but do not copy the format into our English-only tool.
- The "measured" and teacher-specific content (dates, 2026 template, teacher's calculation file, personal instructions) is course-specific. Nothing in it belongs in our engine.

## Red flags

None in the files I read. Nothing in them is addressed to an AI reader in a way that asks for action outside the task. SKILL.md is written as agent instructions, which is what a skill is. It tells the agent not to invent data or fake signatures, which is the right behavior. The README install is a plain `git clone` into a skills folder. I did not verify INSTALL.md or the rest of the scripts, so I cannot speak to them.

## Read

- SKILL.md
- README.md
- scripts/lint_writing.py
- references/writing-policy.md
- references/calculation-layout-qa.md
- references/experiments/millikan-oil-drop.md
- tests/fixtures/bad-prose.md

Verdict: medium (the DEF rule family is a concrete gap, the rest is domain material)
