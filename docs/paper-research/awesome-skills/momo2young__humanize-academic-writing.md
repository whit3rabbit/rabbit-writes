# momo2young/humanize-academic-writing

URL: https://github.com/momo2young/humanize-academic-writing
Commit: 5ced868
License: MIT (Copyright 2025 MomoYOUNG)
Category: Writing Quality & De-AI

## What it is

A skill for social science papers written by non-native English speakers who drafted with an AI tool. It has two stdlib Python scripts: ai_detector.py scores six heuristics (sentence uniformity, transition words, abstract phrases, type-token ratio, passive voice, and paragraph openings) into an "AI probability". text_analyzer.py reports sentence and vocabulary metrics. The guidance (SKILL.md and docs/) asks for paragraph-by-paragraph rewrites with a rationale. Documents are in English and Chinese.

## Worth borrowing

- Keep explicit signposting for non-native academic writers. social-science-patterns.md, "Strengths to Preserve", says clear signposting helps readers and should stay. Our academic register marks signposting strict (references/context.md, last column). For an ESL author that may strip structure they need. This is a question for the register owner, not a change to make now.
- Per-paragraph Original, Revised, and Rationale blocks, where each rationale names the pattern fixed. Our revise mode reports findings, not paragraph pairs. Low value on its own. Could be the output shape for rabbit-papers revise mode.
- Discipline phrase pairs, marked "AI-like (avoid)" or "Good", for each social science field. Our academic register is one field. Only worth it if rabbit-papers grows more field packs. cs-ml.md is the existing pattern.

## Anti-slop we are missing

Nothing new. Repeated "The [noun] [verb]" openers, transition words, intensifiers, hedge stacks, and vague attribution are already in patterns.md or stylometry.py.

One gap that is not in this repo as a tell, but is in our catalog's blind spot: Methods passives. slopbuster says passive voice in Methods is the convention to keep, and this repo says it is acceptable there, varying by field. patterns.md pattern 55 (agentless passives) has a carve-out for terse reference registers but none for Methods, and research-paper.md does not mention it. I did not confirm whether the academic register fires pattern 55 inside Methods. Check before deciding.

## Scripts and resources

- scripts/ai_detector.py: heuristics only. Not worth running for us.
- scripts/text_analyzer.py: its type-token ratio is a raw ratio that falls with length. stylometry.py already uses MATTR, a length-robust version. Not worth keeping.

## Leave behind

- text_analyzer.py, format_report, line 240: `report.append(..., end="")`. list.append takes no keyword arguments, so the single-file report raises TypeError. I did not run it. This comes from reading the source.
- ai_detector.py prints "Overall AI Probability: Very High". The score is a weighted sum of hand-picked heuristics with thresholds that cite no source (for example, "AI typically has variance_ratio < 0.3"). It is not a probability. Never present a heuristic as a probability.
- The passive percentage divides a regex match count by sentence count, so a text can exceed 100 percent. The sentence splitter also merges any sentence that starts with a lowercase letter or a quote.
- The stated goal of "reduce AI detection markers" and the advice to "add unexpected word choices" for perplexity aim at detectors, not readers. Our engine does not aim to pass detectors, and the rabbit-rewrites path should not adopt that goal.
- The skill tells the model to add named scholars, numbers, and p-values. The "human" examples contain citations and results with no source: "Card 1999" with an 8 to 10 percent return (rewriting-principles.md, section 5), "p<0.01" (social-science-patterns.md, section 3), and 1,200 participants (rewriting-principles.md, section 9). A model that copies the pattern will invent citations. Our guardrail 1 forbids this.
- The rewrite rules push the model to strengthen or soften claims without asking (for example, "The data shows" becomes "suggest a correlation ... causal mechanism unclear"). The softening is a claim-strength change. Our rabbit-papers guardrail 2 says that needs the author's yes.

## Red flags

No injection text in the files I read. Both scripts are local and stdlib only, with no network calls. The fabricated-looking citations and statistics in the examples are the main risk (see above), and they are not labelled as illustrative.

## Read

- SKILL.md
- docs/rewriting-principles.md
- docs/social-science-patterns.md
- scripts/ai_detector.py
- scripts/text_analyzer.py

Not read: README.md, FAQ.md, QUICKSTART.md, docs/examples.md, and the _CN files.

Verdict: low

Best single idea: keep explicit signposting for non-native academic writers, which our strict academic register currently removes.
