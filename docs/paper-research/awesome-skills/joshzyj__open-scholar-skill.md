# joshzyj/open-scholar-skill

URL: https://github.com/joshzyj/open-scholar-skill
Commit: 3b416d2
License: Open Scholar Skill License (Academic Use). Non-commercial, and commercial use needs written permission. Ideas only, no copying.
Category: Skill Suites

## What it is

A Claude Code and Codex skill suite for social scientists: literature review, idea generation, analysis, annotation, a pipeline with about 80 gate scripts, and a manuscript-polish skill. The writing side is `scholar-polish` (style scan and rewrite) and `scholar-write`. The gate scripts check manuscript shape and claims, and several of them read the rendered manuscript directly.

## Worth borrowing

- Citation-cluster gate. Rejects omnibus clusters, where one parenthetical carries many sources for a general claim, and duplicated rendered author-year pairs such as "Yang 2021, 2021". Source: `.claude/skills/scholar-auto-research/scripts/gates/citation-cluster-quality-check.sh`. Our `paper_check.py` checks for undefined citations, not for cluster size or rendering bugs. Script-detectable. This is a real gap.
- Causal verbs against declared design. In a non-causal design, verbs such as "drives," "causes," "leads to," and "X reduces Y" overclaim. Their T18 pattern lists the verbs and the design condition. Source: `.claude/skills/scholar-polish/SKILL.md` (T18). Our claim-strength ladder is guidance in `argument.md`, with no script behind it. A checker could take the design label from the paper and flag these verbs. Keep it a P2 question, since the verb list has many honest uses.
- Abstract boilerplate gate. Empirical abstracts should not spend space on "not causal estimates" or "observational associations only." The boundary belongs in Methods, Results, or Discussion, unless the venue asks for it. Source: `scripts/gates/abstract-boilerplate-check.sh`. Note the tension with our guardrail 3 (limitations stay). Their rule is about where a limitation sits, not whether it is stated. We could add it to the `academic` abstract form as a placement note.
- Effect-size wording against effect size. Their effect-size gate flags a narrative that calls an effect strong or large when the reported R-squared is tiny (their audit case had R-squared between 0.025 and 0.064). Source: `scripts/gates/effect-size-narrative-check.sh`. Script-detectable if the paper states the number. Our `evaluation.md` asks for uncertainty, but nothing reads the size word against the number.
- Generic-definition opener. "X refers to the networks and norms that..." as the first sentence of a paragraph, when the reader already knows X. Source: `scholar-polish` T7. Regex-detectable at paragraph start. Our list has throat-clearing openers but not textbook definitions.
- Method-section bullet tell. Specification lists rendered as bullets with formulas inside them. Source: `scholar-polish` T19. Script-detectable: a bullet that contains an equation or a `- M1 (label):` shape in the Methods section. Our `patterns.md` covers bullet lists of bare noun phrases, not formula bullets.

## Anti-slop we are missing

- Textbook opener, made-up example: "Trust is a belief that others will cooperate." Regex-detectable at paragraph start. Source: `.claude/skills/scholar-polish/SKILL.md` (T7). Not in `ours.md`.
- Overcorrected passive avoidance. Their T11 warns that a writer who cuts every passive makes the prose worse. Our #55 says to fix agentless passives, and nothing warns against the reverse. Model-read only. Source: `scholar-polish` T11.
- Adjective stacking in a single sentence, made-up example: "a particularly important and highly significant finding." Our #11 and #19 cover the same inflation at the word level, so this is a small add. Source: `scholar-polish` T10.

Nothing new in T1 (hedge stacks), T2 (transitions), T3 to T6 (parallelism, tricolon, anaphora, over-enumeration), T8 (metacommentary), T9 (uniform length), T12 (conclusion echo), T13 (lexicon), or T14 (performative depth). Each already appears in `ours.md`, with the same examples or stronger ones.

## Leave behind

- Human micro-pattern injection (T-section "Tiny Topos", Step 2.3). The skill adds two to four invented "human" marks per page, including deliberate em dashes at a quota. That games a detector instead of improving the prose, and it contradicts our guardrail against fabricated voice. Do not copy.
- Em-dash quota. "Keep 1 to 2 em dashes per page" conflicts with our no-em-dash rule.
- Uniform sentence length as a fault, which pushes toward variation for its own sake. Our rhythm rule is safer.
- Ideal-length rewriting with "aggressive" intensity. It rewrites argument structure, which their own rules forbid.
- The scale of the suite. Dozens of gate scripts, several of which check one journal convention each.

## Red flags

None seen in the files read. The skill says its process traces carry aggregate metrics only, with no raw rows or verbatim quotes (`scholar-polish` Setup). The LICENSE restricts commercial use, which matters if we copy anything.

## Read

- README.md (first 20 lines)
- .claude/skills/scholar-polish/SKILL.md (header, dispatch, setup, pattern headings, T1, T7, T10, T14, T18, T19, grep hits only for the rest)
- .claude/skills/scholar-auto-research/scripts/gates/abstract-boilerplate-check.sh (first 60 lines)
- .claude/skills/scholar-auto-research/scripts/gates/citation-cluster-quality-check.sh (header)
- .claude/skills/scholar-auto-research/scripts/gates/effect-size-narrative-check.sh (header)
- .claude/skills/scholar-auto-research/scripts/gates/introduction-argument-architecture-check.sh (3 lines, a wrapper)
- .claude/skills/scholar-auto-research/tests/fixtures/phase5-seed/review/agents/style_ai_patterns.md (one-line stub, no pattern list)

Not read: scholar-write, the other 25 skill folders, the agent prompts, the Chinese README, and most gate scripts.

Verdict: medium
