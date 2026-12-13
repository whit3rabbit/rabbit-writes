# huangkiki/dailypaper-skills

URL: https://github.com/huangkiki/dailypaper-skills
Commit: cf19b4e
License: Apache 2.0
Category: Reading, Summarization & Q&A

## What it is

A set of Claude Code skills that fetch daily arXiv and Hugging Face papers, score them against the user's research interests, and write Obsidian notes for each paper. The paper reader skill produces full structured notes with a critical verdict, every figure, table, and equation, and concept notes that link across papers.

## Worth borrowing

- Check formula prose against the formula. The note checklist names five error types: a variable that is both free and bound, text that names a property the equation does not show (its example is "stop-gradient" written in words with no operator in the formula), notation that drifts from the paper, wrong summation bounds, and missing operators. Our `rabbit-papers` `method.md` has no such check. Source: `skills/paper-reader/references/quality-standards.md`, the five-error table (the file is in Chinese, but the checklist carries over to English).
- Before saying an experiment is missing, check the appendix and supplements. The skill treats material you have not read as unverified, not absent. Our `review.md` tells the reviewer to name what "you cannot find", but it does not say to search the supplement first. Source: `skills/paper-reader/SKILL.en.md`, "Independent critical verdict".
- When a paper has no reliable flaw, say the validated scope and stop. Do not invent a criticism to look rigorous. Our `review.md` asks for findings and never says a clean paper may get none. Source: `skills/paper-reader/SKILL.en.md`, the "Key gap or boundary" bullet.
- Count the figures, tables, and equations in the source, then compare the count with the output. Our `paper_check.py` reports unreferenced figures but never compares a source inventory with the draft. Source: `quality-standards.md`, "提取完整性自检清单" (completeness checklist).

## Anti-slop we are missing

- Text that claims a property the nearby equation or table does not carry. Made-up example: "the loss is symmetric in both arguments" printed above a formula with no symmetric term. A script can flag the lexical side, for example a named property with no matching symbol in the adjacent display math. Only a model reading the pair can judge whether the formula supports the claim. Source: `quality-standards.md`, error type 2.

## Scripts and resources

- `skills/paper-reader/references/quality-standards.md`: the formula and completeness checklists. Worth opening again.
- `scripts/verify_invariants.py`: proves scoring properties with Z3. Only useful if we ever need a formal proof of a ranking rule. Not for prose.

## Leave behind

- The repository mixes Chinese and English. The English `SKILL.en.md` files are shorter than the Chinese originals, so the two can drift. Nothing checks that.
- The verdict emoji scale (fire, eyes, warning, and so on) is a rating layer that our house style does not use.
- Many rules say "must", "never", and "do not" in a single paragraph. Those rules are hard to follow as a set.
- Scoring and ranking code is out of scope for us.

## Red flags

- `skills/paper-reader/paper_daemon.py` line 171 runs `claude -p` with `--permission-mode acceptEdits --dangerously-skip-permissions` on papers pulled from the web and from the user's Zotero library. A paper's text can then steer a process with edit rights and no permission prompts.
- `web-viewer/app.py` line 310 binds the server to `0.0.0.0:8080`. Its routes have no authentication. `POST /api/claude` (line 274) starts `claude -p ... --dangerously-skip-permissions` with the vault as the working directory and the request body as the prompt. Anyone who can reach the port can run that agent in the vault.
- Fetch scripts call arXiv, Hugging Face, and GitHub. Those hosts fit the stated purpose. I did not trace the request bodies, so I cannot say what, if anything, they send.

## Read

- `skills/paper-reader/references/quality-standards.md` (full)
- `skills/paper-reader/SKILL.en.md` (first 130 lines)
- `scripts/verify_invariants.py` (first 110 lines)
- `skills/daily-papers-review/SKILL.en.md` (first 90 lines)
- `skills/paper-reader/paper_daemon.py` (lines 130 to 180)
- `web-viewer/app.py` (lines 270 to 310, and route list via search)
- Searched all Python, Markdown, JSON, and JS files with a pattern for injection phrases, subprocess, and network calls

Verdict: low
