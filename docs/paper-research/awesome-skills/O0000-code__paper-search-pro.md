# O0000-code/paper-search-pro

URL: https://github.com/O0000-code/paper-search-pro
Commit: 2b55e08
License: Apache-2.0 (LICENSE.txt, plus NOTICE.md and THIRD_PARTY.md). The SKILL.md frontmatter says it is vendored from futurehouse/paper-qa, also Apache 2.0.
Category: Literature Search & Discovery

## What it is

A literature search skill (version 2.5.0) over up to eight sources, led by OpenAlex. It runs in four depth tiers. A Python layer does the deterministic work, parallel classifier subagents score each paper for relevance from 0 to 10, and it writes an HTML report plus BibTeX and RIS exports. Its `CLAUDE.md` lists invariants for editors of the repo. Search and ranking are the bulk of it, which is outside `rabbit-papers`.

## Worth borrowing

- Anchored scoring with worked examples and calibration rules. `references/rcs_rubric.md` gives each score band a definition and two or three real titles as examples. It also says to round down when torn between two scores, to flag uncertainty rather than guess, and that "a famous author is not automatically 10." Our `references/review.md` defines severity (sinks, weakens, polish) in words only. Borrow: add one worked example per severity level and the round-down rule for borderline cases. Source: `references/rcs_rubric.md`, "Scoring discipline."
- Index gaps are data gaps. `references/citation_chasing.md` says OpenAlex has empty reference lists for many pre-2000 papers, so an empty backward list means the index is missing data, not that the paper cites nothing. A literature-review form should record which coverage gaps came from the index. Source: `references/citation_chasing.md`, "Empirical warnings."
- Journal metric naming. `CLAUDE.md` (rule R-04) says OpenAlex, SJR, and CAS metrics are partitions or open impact and are never called "Impact Factor." Only the JCR figure is. A `paper_check` P2 advisory on the phrase "impact factor" unless the sentence names JCR would catch the mix-up. Judgment still needs a reader.

## Anti-slop we are missing

- "A multitude of" and "numerous" and "various." `references/summary_writer.md` lists these with "interesting," "important," "comprehensive," and "significant" as AI-flavored words. Our lexicon has the last three and not the first three. These are candidates only. "Various" and "numerous" are ordinary words, so they could only be density-scored, and each needs a corpus measurement before it goes in. Source: `references/summary_writer.md`, "What to avoid."
- Failure to commit. `references/summary_writer.md` calls "There are many perspectives" a failure to commit and asks the writer to name two or three. Example I made up: "There are many views on how to measure fairness." A regex can flag "there are many (views|perspectives|approaches)" as a P2 question. Only a reader can tell whether the next sentence names them. I did not find this in `ours.md`.

## Scripts and resources

- `references/rcs_rubric.md`: the anchored scale above. Worth reopening.
- `references/citation_chasing.md`: the empty-reference warning above.

## Leave behind

- The pipeline needs five API keys and calls about eight external services at runtime. None of that fits a plugin that writes prose.
- Installed-path discovery in `SKILL.md` (STEP 0) scans about fifteen agent home directories for itself. It works, but it is noisy.
- `allowed-tools` lists Bash, Write, Edit, and Task. That is broad for a search skill.
- Stop rules in `references/stop_decision.md` are a search budget, not a writing rule.

## Red flags

- Runtime fetch of journal rank data from public GitHub mirrors (`CLAUDE.md`, the note on journal-rank data). The repo avoids committing copyrighted rank data, which is the right call. The fetch itself is a network call the user should know about.
- `SKILL.md` has a section addressed to "agent callers" that routes them to one command. Benign, and it is an instruction to an AI reader. Noted per the brief.
- No injection text seen in what I read.

## Read

- `SKILL.md` (first 200 lines)
- `CLAUDE.md` (full, 34 lines)
- `references/rcs_rubric.md` (first 120 lines)
- `references/summary_writer.md` (full)
- `references/citation_chasing.md` (full)
- `references/stop_decision.md` (first 80 lines)

Not read: the other 20 or so references, `evals/evals.json`, `scripts/`, `tests/`, `README.md`, `NOTICE.md`, `THIRD_PARTY.md`.

Verdict: low
