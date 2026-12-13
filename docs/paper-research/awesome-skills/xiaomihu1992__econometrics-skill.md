# xiaomihu1992/econometrics-skill

URL: https://github.com/xiaomihu1992/econometrics-skill
Commit: f2cd976
License: MIT
Category: Data Analysis & Statistics

## What it is

A skill plus a Python library of 17 causal-inference estimators (OLS, propensity scores, IV, difference-in-differences, regression discontinuity). The SKILL.md tells a coding agent to fix the identification strategy first, run a data diagnostic, then call the estimator and interpret it in plain language. It has English and Chinese versions.

## Worth borrowing

- Name a falsification test for each identifying assumption. The SKILL.md asks for an identification memo that says what would falsify the design. Our `skills/rabbit-papers/references/argument.md` asks for a claim that could be false, and `discussion.md` asks for alternative explanations. Neither asks, per identifying assumption, which observation would break it. Concrete addition for the method and discussion sections: one falsification check per assumption, with the result reported either way. Source: SKILL.md, "Advanced mode deliverables", items 2 and 7.
- Specification grid as a reported artifact (baseline, preferred, richer controls, clustering, sample restrictions). Our `evaluation.md` covers ablations and fair baselines but not a grid of analytic choices shown in one table. Small gap, and it only applies to quantitative papers. Source: SKILL.md, item 3.

## Anti-slop we are missing

Nothing new. The SKILL.md has a short list of discouraged habits ("Don't dump summary() output and call it done"), but these are workflow advice, not prose patterns a checker could find.

## Scripts and resources

- `references/interpretation.md`: reporting templates per method family. Useful only as a reference for quantitative papers. Not opened in detail.

## Leave behind

- Trigger-word stuffing in the frontmatter description (a long list of Chinese and English keywords). Weak for us, and a skill description is not a paper.
- Known-limitations section that lists defects of the library (IV standard errors, a non-doubly-robust AIPW, an IPW square-root step, index-based event-study lead and lag). The approach is sound: tell the user about tool defects. But these are claims in SKILL.md that I did not verify in `lib/`, so I am not repeating them as facts.
- Chinese duplicate of the SKILL.md and of most references. Doubles the maintenance surface for no gain on our side.

## Red flags

None seen. No network calls in the files I read, no instructions aimed at an AI reader beyond normal skill guidance.

## Read

- `README.md`
- `SKILL.md` (about 16,000 of its characters, including the "Known library limitations" and "Common pitfalls" sections)

Not opened: `references/*`, `lib/*`, `examples/*`, `agents/`, `SKILL.zh-CN.md`.

Verdict: low
