# houlaisan/deai-academic-zh

URL: https://github.com/houlaisan/deai-academic-zh
Commit: 408f14f
License: MIT per the batch list. The README install line points to a different repo name (houlaisan/ai_detect_for_sanqian), and the SKILL.md frontmatter uses that name too. The repo and its own install instructions disagree.
Category: Writing Quality & De-AI

## What it is
A Chinese-language skill for rewriting undergraduate and master's theses to lower AIGC scores on Chinese detectors (维普, 知网). Its methods are word swaps, "burstiness injection" (mixing very short and very long sentences), paragraph merging, and adding implementation detail. Its only evidence is one thesis, scored before and after (53.34% to 16.32%).

## Worth borrowing
Nothing new.
- Its five-question test (system-specific detail, a measured value, a mechanism, boundary conditions, "would this hold in someone else's paper") covers ground we already have: the portability test in `patterns.md`, and the scope and mechanism checks in `rabbit-papers/references/argument.md`.

## Anti-slop we are missing
Nothing new. The phrase list is Chinese. Its English equivalents ("it is worth noting", "not X but Y") are already in `patterns.md`.

## Scripts and resources
None. The repo has two Markdown files and a LICENSE.

## Leave behind
- The goal is to lower detector scores, not to improve the text. A method built to pass a detector is the wrong target for us, and porting it would make the engine a detector-evasion tool for students.
- Burstiness injection is designed to move a detector statistic. Our academic register skips burstiness on purpose, because real papers have even sentence lengths.
- Its zero-fabrication rule conflicts with its own method. The "插入实操细节" step tells the author to add a specific implementation detail, with lines like "光这套过滤逻辑的 SQL 拼接就调了好几轮" (the SQL filter logic took several rounds of tuning). That is an invented experience. Our guardrail 1 forbids it.
- It advises adding uncertainty phrases ("这算是一个遗留问题", roughly "this is a leftover problem") so the text reads as human. That is camouflage, not evidence.
- It says zero-width character replacement is now detected and is a bad idea. That is correct, and our hidden-text check already flags those characters. No action needed.
- The results (53.34% to 16.32%, 0% on CNKI) come from one thesis and one detector version, with no data attached. Nothing here can be checked, and the README presents them as findings.

## Red flags
- Fabricated claims: the invented-experience advice and the unverifiable detector numbers, both described above.
- Stated purpose is to evade AIGC detection in academic work. This is not prompt injection. The files I read contain no text aimed at an AI reader and no network calls.

## Read
- `SKILL.md`, full.
- `README.md`, full.
- Not read: `LICENSE`. License taken from the batch list.

Verdict: none
