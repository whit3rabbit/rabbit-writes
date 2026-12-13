# diogenes-project/diogenes

URL: https://github.com/diogenes-project/diogenes
Commit: d30d58c
License: GPL-3.0 (LICENSE file)
Category: Peer Review & Response

## What it is

A Claude Code plugin and standalone prompt for claim verification, query answering, and document fact-checking. A pipeline of sub-agents searches, scores sources, extracts evidence, synthesizes, and self-audits. Its central rule is that every factual model output must be checked by plain Python after the call, and output that fails the check is rejected.

## Worth borrowing

- Verbatim quote check. Any excerpt the model attaches as evidence must string-match the fetched source, or the coordinator drops it before synthesis. We have the reverse check in `rabbit-reads` (`check_notes.py --source` flags ten-word spans copied from the source). Nothing we ship checks that a quotation a paper or note attributes to a source appears in that source. `paper_check.py --lookup` asks whether a reference record exists, not whether the quoted words are there. Source: `docs/specs/reliability-guarantees.md`, R2 and R4. This fits `rabbit-papers` best.
- Every search result gets a disposition, selected or rejected, with a reason, and the counts must add up to the total returned. Silent drops are a defect. Our `rabbit-reads` has no step that accounts for sources it read and set aside. Source: `docs/specs/reliability-guarantees.md`, R9 and R10.
- Distinguish "searched and found nothing" from "searched and assessed." Python returns a different value for each. Relevant to `[MISSING: ...]` markers in `rabbit-papers`, which currently cannot tell a missing citation from an unsearched one. Source: `docs/specs/research-methodology.md`, R3.
- Axioms, as a separate input type that the research must assume and never test, with a rule to report contradicting evidence without discarding it. A paper's stated assumptions could use the same split. Source: `standalone/research.md`, Input Types.

## Anti-slop we are missing

Nothing new. The prose rules in this repo are about evidence, not style. The only prose-level instruction is that synthesis must not be paraphrase-only, which is covered by the verbatim check above.

## Scripts and resources

- `src/diogenes/schema_validator.py`: JSON Schema check over model output. Only worth opening if we add structured output to a skill.
- `src/diogenes/pipeline.py`, function `_verify_packet_verbatim`: the verbatim string-match gate named in R2. Read this one if we build the quote check.
- `docs/specs/reliability-guarantees.md`: the list of failure contracts. Good as a checklist, not as code.

## Leave behind

- Heavy machinery. Nine frameworks, eleven steps, dozens of schemas and a multi-agent pipeline. It is a research system, not a writing aid, and most of it does not fit a prose plugin.
- Cost is ranked below correctness and the spec says so. That suits fact-checking. It does not suit a writing tool used every day.
- The 100 percent line and branch coverage gate. Reasonable for them, not a target for us.
- GPL-3.0. Our plugin is MIT, so no text or prompt wording may be copied. The ideas above are restated in our own words.
- Repeated "Locked (baseline)" status headers and memory-file citations in the specs (for example `project_hallucination_mission`) point to notes outside the repo. We cannot check those claims.

## Red flags

None seen in the files read. Not read: `.claude/hooks/guard.sh`, `.claude/settings.json`, `CLAUDE.md`, `AGENTS.md`. Those could hold instructions aimed at an AI reader, so a reviewer should check them before any install.

## Read

- README.md (first 9 KB, the install section)
- skills/research/SKILL.md (first 220 lines)
- standalone/research.md (first 120 lines)
- docs/specs/research-methodology.md (first 180 lines)
- docs/specs/reliability-guarantees.md (first 160 lines)

Verdict: medium
