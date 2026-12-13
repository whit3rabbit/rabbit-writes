# andrehuang/academic-writing-agents

URL: https://github.com/andrehuang/academic-writing-agents
Commit: d4d9d3a
License: MIT
Category: Academic Writing & Drafting

## What it is

A Claude Code plugin with 12 agents and one orchestrator skill (`/academic`) for thesis and paper work. Reviewers only report, action agents edit, and every agent reads one file of 30 writing principles. The principles come from Michael Black's scientific-writing guide and the author's supervision notes.

## Worth borrowing

- Carry audit findings into the fix step. The orchestrator hands each editing agent the reviewer findings that touch its scope, so fixes answer named issues. Our `revise` mode works from agreed edits, not from a saved audit. Source: `skills/academic/SKILL.md`, "Cross-Agent Findings Sharing".
- Persist review output to a dated file and skip unchanged sections on the next pass. This matters for a thesis that takes months. Their check uses `git diff --since`, which misses uncommitted edits. A content hash per section is the better key. Source: `skills/academic/SKILL.md`, "Incremental Review".
- Paragraph bridges (A2) and paragraph closers (A4). The engine scores sentences and registers, not the join between two paragraphs. A model has to judge the join. A script can flag a closing sentence that is a bare citation or ends in "which we detail below". Source: `principles/academic-writing.md`.
- Figure order (A3). Figures should appear in the source in the order the text first cites them. A script can compare first `\label` position with first `\ref` position. I did not find this check in the `rabbit-papers` files I searched.

## Anti-slop we are missing

- Subfigure rows aligned with `[b]` (D6). A grid of `subfigure` blocks where some have captions and some do not will shift. Script can flag `[b]` inside a multi-row figure. Source: `agents/latex-layout-auditor.md` and `principles/academic-writing.md` D6.
- Bibliography titles with unprotected acronyms (E3). Example: `title = {Fine-tuning a Vision Model on ImageNet}` loses its capitals in BibTeX. Script can check a list of known acronyms against brace-free titles. Source: `agents/bibliography-auditor.md`, section 3.
- Placeholder bib fields such as "to appear" or "forthcoming" (E3). Script can flag them. Source: `principles/academic-writing.md` E3.
- Captions that give a layout and no message (D7). Example: `\caption{Left: training loss. Right: validation loss.}` with no takeaway. A regex finds captions that open with a panel name. The judgment about the takeaway needs a model. Our `figures-tables.md` covers abbreviations and units, not this. Source: `principles/academic-writing.md` D7.
- "for" used for a partial list (B1). Example: "benchmarks for vision, language, and speech" implies a closed set. Only a model can tell whether the list is partial. Source: `principles/academic-writing.md` B1.

## Scripts and resources

- `principles/academic-writing.md`: the 30 principles in one file. Worth a read as a checklist for the `audit` mode. Do not import it as-is: several items are taste, such as A7 (the nugget) and B4 (thesis voice).

## Leave behind

- Every agent hardcodes `/Users/owl/.claude/principles/academic-writing.md`. The plugin does not work on any other machine as shipped.
- No scripts and no tests. Every check is a prompt. Nothing can be re-run to see whether a rule fired.
- B2 bans the whole "not X, but Y" construction. That overreaches. A real contrast is sometimes the right sentence.
- F1 says to hide limitations in a peer-reviewed paper until results build trust. This conflicts with our guardrail 3 in `rabbit-papers` (limitations and negative results stay). We should not adopt F1.
- The README counts 12 agents and 30 principles, and the principles file has more checkable rules than the agents actually enforce. The count is marketing.

## Red flags

None seen. The bibliography agent uses WebSearch and WebFetch to check arXiv status. That is network use by design, not telemetry. No instruction in the files was addressed to an AI reader.

## Read

- README.md
- principles/academic-writing.md
- agents/prose-polisher.md
- agents/writing-reviewer.md
- agents/logic-reviewer.md
- agents/bibliography-auditor.md
- agents/latex-layout-auditor.md
- skills/academic/SKILL.md

Verdict: low
