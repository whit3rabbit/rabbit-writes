# appautomaton/latex-arxiv-SKILL

URL: https://github.com/appautomaton/latex-arxiv-SKILL
Commit: b5b0583
License: MIT (LICENSE file)
Category: Submission, Formatting & Conversion

## What it is

A Codex-oriented skill set for writing an arXiv ML/AI review paper in IEEEtran LaTeX. It runs a gated workflow: research snapshot, then a plan, then an issues CSV, then per-section writing with citation verification, a rhythm pass, and a QA gate. Scripts handle arXiv metadata, BibTeX export, compile checks, and CSV validation.

## Worth borrowing

- **Density rule for citations.** No three consecutive sentences without a citation, applied to review and survey sections. Abstracts are exempt (`arxiv-paper-writer/SKILL.md`, Phase 2 step 2, `references/writing-style.md`, and `references/quality-report.md`, Writing-style checks). We have no such check. `paper_check.py` only flags bib entries that are never cited (`paper-bib-uncited`, around line 258). A script can count runs of sentences with no `\cite` per section. It belongs only in review sections, so it needs a section tag, and in a research paper's Results it would be wrong.
- **Machine-checkable gate.** The skill refuses to create the issues CSV unless the plan's kickoff box is checked (`SKILL.md`, Gate 1). Our `rabbit-papers` plan and draft modes say "get agreement first" in prose. Making the gate a checkbox a script reads is a small, concrete step, if we ever add a plan file.
- **Per-section citation count.** `Verified_Citations` counts unique verified keys in a section when it is marked done (`SKILL.md`, last paragraph). Useful as a ledger, but only if the count is computed from the `.tex`, not typed in.
- **Filler phrases we do not have.** The rhythm refiner lists phrases to strip: "in the context of", "a large number of", "for the purpose of", "at the present time", "in spite of the fact that", "it should be noted", "in this regard", "as mentioned above", "as previously discussed" (`latex-rhythm-refiner/SKILL.md`, section 3 and 4). I checked `scripts/lexicon.json` and `references/patterns.md` in `rabbit-writes`. None of these phrases is there. `in order to`, `due to the fact that`, and `worth noting` are. This is a real gap, and adding them to the lexicon bumps the catalogue version, so it is a deliberate change.

## Anti-slop we are missing

- **Uncited runs.** Pattern: a long stretch of claim sentences with no citation in a review section. Example I made up: "Diffusion models dominate image synthesis. They scale well. Their sampling is slow. Guidance improves fidelity." A script can count sentences without `\cite` between two citations. It is detectable. Whether a run is a real defect still needs a reader, because some sentences are definitions.
- **Filler phrases above.** Detectable by a list. Already covered in part by pattern 13 (wordiness), but the entries are not in the lexicon.

## Scripts and resources

- `.codex/skills/latex-rhythm-refiner/SKILL.md`: the filler list (sections 3 and 4). Worth reopening for the phrase list only.
- `.codex/skills/arxiv-paper-writer/references/citation-workflow.md`: the verify-before-add protocol. Same as our rule against inventing citations.
- `.codex/skills/arxiv-paper-writer/scripts/validate_paper_issues.py`: CSV schema validation. I did not open it. Named here only.

## Leave behind

- **Randomized rhythm.** The refiner says "Vary Rhythm Stochastically" and gives target length bands (5-12, 13-22, 23-35 words). That asks for deliberate variety. We measured the opposite on the academic corpus: papers have even sentence lengths, so we skip burstiness for that register. Do not copy this.
- **Quotas.** The success criteria require 60-80 citations and 70% or more from the last three years. Quotas like that reward padding and recency over fit. Our approach (every citation read, every claim tied to evidence) is stricter.
- **Tool orchestration.** The writing workflow is wrapped in an issues CSV, plans, and four gates. Much of it is for an agent with no memory. Our checker is smaller and fits a plugin.
- **Claude and Gemini bridges.** `collaborating-with-claude` and `collaborating-with-gemini` shell out to other AI CLIs with prompt text. The author notes they should not be used with sensitive data. We would not ship a path that sends a manuscript to a second model.
- **Format-specific.** IEEEtran, arXiv registry, pdflatex. Useful for this venue only.

## Red flags

- The bridge scripts (`claude_bridge.py`, `gemini_bridge.py`) run other AI CLIs as subprocesses with the working directory set by the skill. That is a documented design. It is not injection, but it sends prompt text to another vendor's tool.
- `arxiv_registry.py` makes network calls to `export.arxiv.org` and `arxiv.org/bibtex`. Documented. Expected for an arXiv workflow.
- `.codex/settings.local.json` pre-allows `WebSearch` and `wc`. Small, but a settings file shipped in a repo grants the agent those permissions on checkout.
- `example/` contains generated plans and notes for two sample topics. Read only as sample output, not as instruction.
- None seen: no text in the files I read asks the model to do anything outside the paper.

## Read

- `.codex/skills/latex-rhythm-refiner/SKILL.md` (full)
- `.codex/skills/arxiv-paper-writer/SKILL.md` (full)
- `.codex/skills/arxiv-paper-writer/references/quality-report.md` (full)
- `.codex/skills/arxiv-paper-writer/references/citation-workflow.md` (full)
- `.codex/skills/arxiv-paper-writer/references/writing-style.md` (full)
- `AGENTS.md` (full)
- `.codex/settings.local.json` (full)
- `.codex/skills/collaborating-with-claude/SKILL.md` (lines 1-30)
- Grepped for network and subprocess calls across `.codex/skills/*/scripts/`

Not opened: `README.md`, `agent-skills-standard.md`, `example/`, `tests/`, and the Python scripts beyond the grep hits.

Verdict: medium
