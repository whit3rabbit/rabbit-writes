# eesjgong/scholar-skill

URL: https://github.com/eesjgong/scholar-skill
Commit: c7cfa2a
License: MIT
Category: Reading, Summarization & Q&A

## What it is

An OpenClaw skill for reading academic papers into an Obsidian vault. It sorts papers by priority (P0 to P2), reads each at one of three depths (L1 five-minute triage, L2 standard, L3 deep), and splits what it learns into semantic, episodic, and procedural memory files. Ships in parallel English and Simplified Chinese packages.

## Worth borrowing

- Tie reading depth to priority before reading starts. P0 gets the deep pass, P2 gets triage only. Our `rabbit-papers` plan mode has no triage step for a pile of candidate papers. Source: `en/protocols/READING-STRATEGY-v2.1.md`, "Priority routing".
- Skip a paper whose full text cannot be obtained, and record the reason, rather than writing notes from the abstract. This fits guardrail 1 in our `rabbit-papers` SKILL.md. Source: `en/protocols/READING-STRATEGY-v2.1.md`, "Important" item 3.
- Route high-stakes changes to a confirmation note the owner must answer, and default to the current state when unsure. Our skills have no equivalent for "the tool wants to change a standing thing". Source: `en/templates/Procedure-Human-Confirmation.md`, "Decision Principles".

## Anti-slop we are missing

Nothing new. This repository is a reading and note-taking workflow, not prose-quality tooling. It has no writing rules to compare against our catalog.

## Scripts and resources

- `en/scripts/configure.py`: setup and vault detection. Not opened in full. Only worth a look if we ever build a vault setup step.

## Leave behind

- Memory layers (semantic, episodic, procedural) add files faster than a reader can review them. The protocol sets item counts per level (5 to 8 for L2), but nothing in the repository checks that the counts or the notes stay within those bounds.
- Quality checks are checklists the model is asked to tick. No script checks any of them.
- Several docs link to a different GitHub owner (`shengjie`) than the install instructions (`EESJGong`). Provenance is unclear.
- Depends on several other skills (`obsidian-direct`, `arxiv-watcher`, `durable-task-runner`) installed through ClawHub. Those dependencies were not reviewed.

## Red flags

Nothing that instructs the reading agent to act on outside content. Install steps clone third-party repositories and point at a hard-coded `~/.openclaw` path. The repository prose is marketing-heavy ("Why It Feels Different"), with no measured claims.

## Read

- `SKILL.md` is `en/SKILL.md` (full)
- `en/protocols/READING-STRATEGY-v2.1.md` (first 120 lines)
- `en/templates/Procedure-Human-Confirmation.md` (full)
- `README.md` (first 80 lines)
- Searched the tree with `st` for network and injection-style strings

Verdict: low
