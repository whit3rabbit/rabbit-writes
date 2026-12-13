# pengkangzhen/scientific-research-plugin

URL: https://github.com/pengkangzhen/scientific-research-plugin
Commit: 8fd6071
License: MIT (LICENSE file)
Category: Peer Review & Response

## What it is

A large Claude Code plugin for research work: paper review, Chinese and English polishing, reference checking, figure and slide making, Zotero helpers, and a research-before-build gate. Most of it is Chinese-language. I read eight files: the `ai-tone-audit`, `hedge-audit`, `reference-verifying`, `term-audit`, and `paper-polishing` skills, `agents/jargon-check.md`, `hooks/research_gate.py`, and one research note. The rest (posters, slides, Zotero, attic) was not read.

## Worth borrowing

Chinese-language ideas: the Z1 to Z12 tell catalog in `ai-tone-audit`. The bullets below carry over to English unless a line says otherwise.

- Field-level reference checks with stated tolerances. Title match after normalizing LaTeX and case, at 0.75 token containment. First-author surname matched both ways. Year within plus or minus one, since online-first and issue years differ. Venue, volume, and pages are recorded but not judged, because abbreviations are noisy. Our `paper_check.py --lookup` only reports found or unknown. Source: `skills/reference-verifying/SKILL.md`, phase 2.
- A named error list for references: invented author, wrong first initial, author list shifted or cut, reversed page ranges, volume and year conflict. Each becomes a test case. Source: same file, phase 2.
- Preprint upgrade check. Read the arXiv journal-ref and comment fields first. If a published version exists, cite it. Source: same file, phase 5.
- Adverse results get a fresh-context recheck before they count. A "does not exist" verdict is rerun by a reviewer that has not seen the first answer. If the recheck does not support it, the item becomes `unconfirmed` and stays for a human. Nothing is dropped silently. Source: same file, phase 4.
- Hedge placement by section. Results reports, Discussion interprets, Limitations concedes. A hedge that protects the author rather than informing the reader is a defect. The check is a question per hit: does the text after the turn help the reader, or give the author an exit. Source: `skills/hedge-audit/SKILL.md`, the five-type table and the two-way test.
- Hedge density should rise from Results to Limitations. An inverted gradient, where Results is more hedged than Discussion, is the strongest red flag they name. Our `rabbit-papers` has no per-section density. Source: same file, pipeline step 6.
- A before and after gate on the scanner. After a rewrite, the scan runs again against the saved baseline and fails if any new hit appears, or if the total score does not fall. Our `scan.py` has no such comparison as far as `ours.md` and a grep of the script show. Source: `skills/ai-tone-audit/SKILL.md`, stage 3.
- Placeholder round trip for LaTeX edits. Each markup island is swapped for a numbered token before the rewrite, and the token must come back verbatim. The model never sees the markup it could break. Our `paper_check.py --against` checks for losses after the edit instead. Source: `skills/paper-polishing/SKILL.md`, markup extraction.
- Term signals for a noun phrase. Frequency, position in title or abstract, a blacklist of words that inflate in LLM text, and absence from the author's own published papers. The last one is a voice signal we do not have. Source: `skills/term-audit/SKILL.md`, five signals.

## Anti-slop we are missing

- Escape clauses on Results. "However, this does not necessarily mean..." after a clean claim. A regex can find the openers (`however`, `does not necessarily`, `should be interpreted with caution`). Whether the clause helps the reader needs a model. Source: `hedge-audit/SKILL.md`, R1.
- Scattered caveats that repeat the Limitations section. Script-detectable as a repeated phrase family across sections. Source: `hedge-audit/SKILL.md`, R3.
- Nominal verb wrapping, such as "carry out an analysis of X" for "analyse X." This is a Chinese pattern. In English the matching form is "conduct an analysis of" and "performed a comparison." A regex can flag the stems. Our catalog has no verb-wrapping entry. Source: `ai-tone-audit/SKILL.md`, Z8.

## Scripts and resources

- `hooks/research_gate.py`: a PreToolUse gate that checks subagent work orders for five required fields with regex, caps each subagent at a search budget, and fails open on internal error. Relevant to `rabbit-rewrites`, which drives a model through a gate. Read it if we add budgets to the local model path.
- `skills/ai-tone-audit/scripts/scan_tells.py`: the deterministic density scan. Not read.
- `agents/jargon-check.md`: a four-question test for an invented label. Used paper-wide, it asks whether the term appears elsewhere, is defined, is clear to a reviewer, and has a standard equivalent. Our catalog covers invented labels (pattern 46) without the test.

## Leave behind

- The tone guidance is Chinese. Four-character enumerations, `赋能`, `闭环`, and the `不是…而是…` shell do not carry over. Those belong to the Chinese profile, if we ever build one.
- The "do not write banned words into the prompt" rule, which they call the pink-elephant effect, is a claim from a blog post. We have not tested it.
- Model names in agent frontmatter are tied to one vendor's plan. Do not copy the frontmatter.
- The research note cites many tools and a 2026 survey. It is a bibliography in prose. I checked none of its numbers.

## Red flags

None seen in the files read. Not read: `install.sh`, `.githooks/pre-commit`, `hooks/hooks.json`. Those run on install and need a check before anyone uses the plugin.

## Read

- skills/ai-tone-audit/SKILL.md
- skills/hedge-audit/SKILL.md
- skills/reference-verifying/SKILL.md
- skills/term-audit/SKILL.md
- skills/paper-polishing/SKILL.md
- agents/jargon-check.md
- hooks/research_gate.py
- docs/research/2026-11-05-ai-tone-audit-survey.md

Verdict: medium
