# gabelul/slopbuster

URL: https://github.com/gabelul/slopbuster
Commit: 8215cbf
License: MIT (Copyright 2026 Gabi @ Booplex)
Category: Writing Quality & De-AI

## What it is

A markdown-only skill for de-AI editing of prose, code, commits, docstrings, and academic text. It has 24 prose patterns, 79 code patterns across six rule files, and 49 academic rules in ten groups. A 0 to 10 "human-ness" score is set by the model from three tiers of word hits. The repo has no scripts. Every file is read by the agent.

## Worth borrowing

- A specificity ratio as a density check. scoring.md counts concrete items (numbers, dates, names) against vague quantifiers ("various", "many", "numerous") and treats a ratio under 1:1 as a sign that examples are missing. Our catalog has no vague-quantifier density signal (grep of patterns.md finds none for "various", "numerous", or "several"). Scriptable. Source: scoring.md, "Specificity Ratio".
- The comment test. rules/code-comments.md says: remove the comment and see whether understanding drops. If not, it was noise. Short and checkable by a reader. Our hook does not touch commit or code comments, so this would need a scope decision first.
- The commit subject test. rules/code-commits.md says to read the subject as "if applied, this commit will ___". A subject that cannot finish that sentence is a bad subject. The commit-message hook could run this with the attribution strip. Scope decision needed.
- Academic group I, "don't close every causal chain", overlaps our pattern 56 and the "therefore" rule. Nothing new.

## Anti-slop we are missing

- Commented-out alternatives. "# Option 1: list comprehension" followed by the code it did not pick. Scriptable with a regex for comment lines that start "Option <n>". Source: rules/code-llm-tells.md, pattern 1. Our catalog is prose only.
- Canonical placeholder data. "john.doe@example.com", "4111111111111111", "SecurePassword123!" in code, docs, or tests. Scriptable as a list. Source: rules/code-llm-tells.md pattern 7 and rules/code-quality.md. Our placeholder check covers bracketed slots such as "[Your name]", not sample data. Docs use example.com legitimately, so it needs a register gate.
- Repeated "This/These + abstract noun" sentence openers. "This finding suggests... This result indicates... These findings demonstrate..." Scriptable for two or more consecutive sentences. Source: rules/academic.md rules 16, 25, and 46. Our patterns.md lists "underscores" as a lexicon word but has no sentence-opener entry for these.
- Scare quotes on ordinary words. Source: rules/academic.md rules 9 and 13. Partly scriptable (a single quoted word that is not a term). facts.py treats short quoted words as replaceable, which is related but is not a detector.

## Scripts and resources

- None in the repo. The scoring and rule files are the reusable part: scoring.md (specificity ratio), rules/code-llm-tells.md (the list of structural tells), and rules/academic.md (section guidance for Methods and Results).

## Leave behind

- The 0 to 10 score is judged by the model. README says the before and after were "scored with the tool's own three-tier system", and "--score-only" is a mode the model follows. No program computes it, so no figure in the README can be reproduced from the repo, despite the README's "reproduce it yourself".
- The scoring file's own honest caveat is useful: sentence-length variance did not separate the slop sample from the human sample (README). Keep that caveat in mind for any burstiness claim.
- SKILL.md tells the model to add specifics: "replace 'many companies' with actual names and data", and to inject opinions. Read with "Add specifics is not invent specifics" in README, the two instructions conflict, and the first one is the one a model follows.
- Academic rules 31 to 35 allow fragments and "abruptness" in academic prose. That contradicts our academic register, which is strict on subjectless fragments (references/context.md).
- Curly quotes: text-style.md says to replace all curly quotes with straight ones. Our false-positives.md says never to flag curly apostrophes alone. Ours is right for Word and Google Docs output.
- Several figures are cited as fact with no page or table: "5 to 25 times more frequent after 2023" (rules/text-language.md, attributed to Kobak 2025 and Liang 2024). I did not open either paper.

## Red flags

None seen. No injection text, no network calls in the files read, and no install step that runs code. The SKILL.md frontmatter grants Write and Edit, which a de-AI editor does not need unless the user asks for a file change.

## Read

Full: SKILL.md, CLAUDE.md, README.md, scoring.md, guides/voice-and-soul.md, docs/setup-guide.md, and all twelve files in rules/ (text-*, academic, code-*).
Not read: SKILL-OC.md, guides/style-template.md, CONTRIBUTING.md, issue templates, banner SVGs.

Verdict: medium

Best single idea: a specificity ratio, concrete items against vague quantifiers, as a scriptable density signal.
