# sunnnybala/rstack
URL: https://github.com/sunnnybala/rstack
Commit: 3cf7ac1
License: MIT
Category: Autonomous Research Systems

## What it is
Claude Code skills for a research pipeline: literature review, novelty check, experiments on Modal, figures, and a `/write-paper` step that produces an arXiv LaTeX draft. Work products sit at the project root and logs sit in `.rstack/`. The writing rules are in `write-paper/SKILL.md`, the novelty rules in `novelty-check/SKILL.md`, and the stated philosophy in `ETHOS.md`.

## Worth borrowing
- Make the number rule mechanical. `write-paper/SKILL.md` says every number in the paper must come from `.rstack/experiments.jsonl`, and the skill must not write a metric that is not in the log. We have the same rule in prose ("a new number needs a source you can point at"), but no check that matches each number in a results section to a row in a log file. A check of that kind belongs in `paper_check.py`, with the log file as an argument. Source: `write-paper/SKILL.md`, rigor rule 1 and step 4b.
- A five-way label for each closest prior work: direct competitor (same method, same domain), partial overlap (one of the two), complementary (a different approach that can serve as a baseline), foundational (the theory this work extends), and unrelated. Our related-work reference says to name the closest work and the difference. The labels make a reviewer's first question answerable at a glance. Source: `novelty-check/SKILL.md`, step 1.
- Four-state handoff at the end of a draft: DONE, DONE_WITH_CONCERNS (each concern listed), BLOCKED, and NEEDS_CONTEXT. This is a cleaner way to report a draft than our free-form "say what you read and did not." Source: `write-paper/SKILL.md`, Completion Status.
- A missing result is a marked placeholder, and the run continues. The skill writes a `% PLACEHOLDER` comment at each result, and the status reports it as a concern. Our `[MISSING: ...]` marker does the same job. Nothing new, but the rule that the draft still compiles is worth keeping in mind.

## Anti-slop we are missing
- A per-section cap on concessive openers. The skill says to avoid "While X, Y" or "Although X, Y" more than once per section. Our rhythm check measures sentence length, not opener repetition. Made-up example: three sections each opening two paragraphs with "While the baseline is strong, ..." Scriptable: yes, a count of opener words per section. Source: `write-paper/SKILL.md`, sentence variety.
- Two banned phrases that do not appear in the lexicon section of `ours.md`: "shed light on" and "a myriad of." "Myriad" is in tier 2, so the second is partly caught. Scriptable: yes. Source: `write-paper/SKILL.md`, banned words. Small.
- "Pave the way" appears in the list, and our tier-1 list has "paving the way." Same idea, different inflection. Scriptable: yes. Check whether the inflection list covers it before adding.

## Scripts and resources
- `write-paper/SKILL.md`: the rigor rules and the section-by-section checkpoint flow. The rules are short and worth reading again.
- `novelty-check/SKILL.md`: the five-way relationship labels and the rule to name the overlapping paper.
- `templates/arxiv/template.tex`: a plain arXiv skeleton. Not needed.

## Leave behind
- The telemetry. See Red flags.
- A novelty score from 1 to 10. Our reference has no score, on purpose.
- Title candidates forced into three fixed styles, one of them "punchy." This pushes marketing tone into a paper title.
- The philosophy in `ETHOS.md`, including "Prize Layer 3." It is a motto, not a check.
- The pipeline as an unattended chain with a checkpoint after each section. The checkpoints are a good idea, but the pipeline assumes results exist before writing starts.

## Red flags
- Opt-in telemetry is on the first run. The preamble asks the user to choose between "Help RStack get better! (recommended)" and "No thanks," and then offers an anonymous mode. The consent text says "No code, file paths, or repo names are ever sent." The events carry the skill name, duration, outcome, OS, architecture, RStack version, a session count, and error text, cut to 100 characters after the file-path strip. In community mode they also carry a stable random installation ID. The repo slug and branch are stripped before sending, which I checked in `bin/rstack-telemetry-sync`.
- The README says "No backend, no database, no custom agents." The repository contains `supabase/functions/telemetry-ingest/index.ts`, which writes to `telemetry_events` and `installations` tables, and a migration file. That is a backend. The README is wrong on this point.
- As shipped, `supabase/config.sh` has empty URL and key values, so the sync exits without sending. The preamble still asks users to opt in. The consent screen does not say the backend is not yet configured.
- The sync runs in the background on every logged event. Off by default, but a user who opts in cannot see that a second process is running.
- No injection text seen in the files I read.

## Read
- `write-paper/SKILL.md`
- `novelty-check/SKILL.md`
- `ETHOS.md`
- `README.md` (first 120 lines)
- `_shared/venues.md`
- `bin/rstack-telemetry-log`
- `bin/rstack-telemetry-sync`
- `supabase/functions/telemetry-ingest/index.ts`
- `supabase/config.sh`

Not read: `lit-review`, `experiment`, `analyze-results`, `setup`, `rstack-upgrade`, the test scripts, the other bin scripts.

Verdict: low
