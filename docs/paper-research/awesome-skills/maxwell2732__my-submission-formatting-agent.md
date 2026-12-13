# maxwell2732/my-submission-formatting-agent

URL: https://github.com/maxwell2732/my-submission-formatting-agent
Commit: 2937ff7
License: none (no license file)
Category: Submission, Formatting & Conversion

## What it is
A Claude Code workflow for reformatting a research manuscript to a journal's author guidelines. It ingests a .docx, .tex, .pdf, or .md file, reorders sections, drafts missing required sections with a visible marker, and exports a .docx with a compliance checklist. The README and CLAUDE.md say the agent never changes data, results, or conclusions. The README is mostly Chinese, and the ideas below are language-neutral.

## Worth borrowing
- Paired provenance markers for machine-drafted text. Every auto-drafted section sits between an opening and a closing HTML comment (`<!-- DRAFT: requires author review -->` ... `<!-- END DRAFT -->`), and a check fails any opening marker with no close. Source: `.claude/agents/proofreader.md`, section 3, and `.claude/rules/proofreading-protocol.md`. Our `paper_check.py` flags an unfilled `[MISSING: ...]` but has no span-level marker for text a model wrote. Scriptable: yes, a regex count of openings and closings. Good fit for `rabbit-papers` draft mode, since `rabbit-papers` already marks gaps and does not mark drafted prose.
- Propose, then approve, then apply. The proofreader writes a report with current text, proposed text, and category, and edits nothing until the author signs off. Source: `.claude/rules/proofreading-protocol.md`, "Three-Phase Workflow". Our `revise` mode edits "only what was agreed", but we do not have a written proposal file as the step between. The gain is an audit trail.
- A report that lists each issue as file, location, current text, proposed text, category, and severity. Source: `.claude/agents/proofreader.md`, "Report Format". Useful as a shape for `paper_check.py --json` output, which we already have in some form.

## Anti-slop we are missing
Nothing new. The proofreader checks grammar, typos, and style, and it names "informal language" and "overly colloquial phrases" as categories. Our patterns catalogue already covers those, and the repo gives no detectors.

## Scripts and resources
- `scripts/quality_score.py`: a rubric that subtracts points for issues such as an unclosed draft marker (10 points) and a citation format change (5 points), and gates at 80, 90, and 95. Worth opening only as a negative example. See "Leave behind".
- `.claude/agents/proofreader.md`: the category list for a proofread pass. Worth one read for the draft-marker check.

## Leave behind
- The score. Points such as "broken citation 15" and "equation overflow 20" are invented weights with no evidence behind them. Our rule is no score, and a number like this would look like measurement. The script's docstring calls the scores "objective", which they are not.
- Auto-drafting missing sections. It is marked, but the guardrail in `rabbit-papers` says a gap is `[MISSING: ...]`, not prose. A journal rule that asks for a Declarations section does not justify drafting claims the authors did not make.
- CLAUDE.md lists `/validate-bib` and `/lit-review` as commands. The file listing has no commands directory, so I could not find their code. Treat them as unverified.
- The `[LEARN:category] wrong -> right` memory convention is a reasonable idea and a private habit. We have the auto-memory system already.

## Red flags
None seen in the files I read. The README has a privacy note about `manuscripts/`, cut off in my read. I saw no injection text. The verifier agent has Bash access and runs repo commands, which is expected for its job. The README does not carry a license, so default copyright applies and nothing here should be copied.

## Read
- README.md (first 2,500 characters)
- CLAUDE.md (all 115 lines)
- .claude/agents/proofreader.md (all)
- .claude/agents/verifier.md (first 80 lines)
- .claude/rules/proofreading-protocol.md (all)
- scripts/quality_score.py (first 60 lines and the manuscript rubric block)

Verdict: low
