# njzjz/wenxian

URL: https://github.com/njzjz/wenxian
Commit: 08bf884
License: LGPL-3.0 (LICENSE file)
Category: Reference & Citation Management

## What it is

A Python CLI that turns a DOI, PMID, arXiv ID, or paper title into a BibTeX entry (or plain text or Markdown). It queries external metadata APIs and ships a small Agent Skill wrapper around `uvx wenxian`.

## Worth borrowing

Nothing new.

The one idea that carries over is that an identifier-first lookup is the reliable path and a title search is the fallback. Our `paper_check.py --lookup` already asks Crossref and arXiv about each entry and reports `found` or `unknown` rather than guessing. Read from `skill/SKILL.md`.

## Anti-slop we are missing

Nothing new. The repository is a citation generator, not a prose guide.

## Scripts and resources

None worth reopening. The package code is under `wenxian/feeder/` (one file per metadata source). I did not open it.

## Leave behind

- `skill/SKILL.md` tells the agent to run `uvx wenxian ...` with no version pin, so every call runs whatever the latest published release is. For a tool that writes into a user's `references.bib`, pin the version.
- The same file says to append batch output with `>> references.bib` on the agent's own initiative. We would keep writes to a `.bib` behind an explicit ask.
- Its install instruction pipes a remote shell script (`curl ... | sh`) into a shell. Fine for a README a human reads, weak as a step an agent is told to run.
- The README points at a web app and a GitHub bot that answers issue comments. Neither belongs in a plugin.

## Red flags

Network calls are the product: each run queries external metadata APIs by design. Nothing in the two files I read asks the model to fetch a URL or change a setting. The SKILL.md and README contain no injection text. No telemetry seen in the two files read.

## Read

- `README.md` (full)
- `skill/SKILL.md` (full)

Not opened: `wenxian/*.py`, `tests/`, `action.yml`, `noxfile.py`. The repository has two markdown files, so this writeup rests on those two.

Verdict: low
