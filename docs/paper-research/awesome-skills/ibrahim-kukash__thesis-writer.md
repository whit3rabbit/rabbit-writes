# ibrahim-kukash/thesis-writer

URL: https://github.com/ibrahim-kukash/thesis-writer
Commit: adcf0cf
License: MIT
Category: Writing Quality & De-AI

## What it is

A Claude skill (v6.2.0) for MSc and PhD thesis chapters with three modes: write a section, scan it with a Python checker (scripts/ai_scan.py), and fix flagged passages. A subagent reviews the scanner output in context. Chapter profiles set citation density and comparison rules for each chapter type.

## Worth borrowing

- Two-paper rule for literature reviews: no two consecutive paragraphs may each discuss one source. A mechanical check on our literature-review form, which names the single-source list as a tell but has no count. File: SKILL.md, Step 2.
- Chapter-specific thresholds: the same scanner runs with different citation, number, and comparison targets for intro, lit review, methods, results, discussion, and conclusion. ours.md shows no chapter-level split inside our academic register. File: scripts/ai_scan.py, CHAPTER_PROFILES (lines 96 to 157). The norms are cited as published and I did not check them.
- Objectives-to-results count: N objectives in the introduction should map to N results sections. Our claim and evidence map already covers the idea, so the count check is only a mechanical add-on. File: SKILL.md, "Match objectives to results".

## Anti-slop we are missing

- Two consecutive single-source paragraphs. Made up: two paragraphs in a row, each about one author-year. A citation parser can count distinct author-years per paragraph. File: SKILL.md, Step 2.

Everything else in its scanner (banned words, however chains, starter repetition, em dashes, copula avoidance, -ing tails, rule of three, clause density, hedging, connective balance) is already in our catalog.

Punctuation entropy (scan.py, check 28) is not in our catalog as far as ours.md shows. It is cited to two arXiv papers I did not open. Test it against our stylometry before adopting it.

## Scripts and resources

- scripts/ai_scan.py: worth reopening only for check 28 (punctuation entropy) and the chapter profiles. The rest duplicates our catalog.
- references/ai-patterns.md: 23 patterns, read in full. Mostly our catalog in different words.
- Not opened: references/chapter-rules.md, references/viva-questions.md, tests/test_ai_scan.py, CHANGELOG.md.

## Leave behind

- Citation regex is wrong for most author-year styles. It counts only "(2019)" and "et al.", so "(Smith, 2019)" is never counted. Line 617: `re.findall(r'\(\d{4}\)', text)`.
- Flags "However," "Notably," and "Importantly," as crutches. humanizer_academic says these are legitimate academic markers, and our academic register already relaxes them. Keep our handling.
- The score (100 minus 15 per critical, 5 per medium, 2 per minor, plus a bonus) and the PASS line at 80 have no calibration or data behind them.
- Cites a 61 percent false-positive rate for non-native writers and perplexity medians (21.2 and 35.9). I did not verify these. Do not quote them.
- The "independent" QA subagent runs on the same model family, so it shares the writer's blind spots. The skill calls it independent.
- Its banned-word list is the 2023 to 2024 set. The skill's own text says these lexical tells decay.

## Red flags

None seen. No network calls or install steps. The skill asks the agent to run its scanner and to write .docx output, which is normal for this kind of skill.

## Read

- SKILL.md (full)
- references/ai-patterns.md (full)
- scripts/ai_scan.py (full)
- LICENSE (first lines)

Verdict: low
