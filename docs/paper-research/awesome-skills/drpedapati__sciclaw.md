# drpedapati/sciclaw

URL: https://github.com/drpedapati/sciclaw
Commit: 2cc8c2d
License: MIT (2025, Sipeed Ltd. and PicoClaw contributors, per the license file's copyright line)
Category: Skill Suites

## What it is

A Go agent runtime for research work, forked from PicoClaw, with about a dozen repository skills (writing, experiment provenance, benchmarks, docx review, PHI cleaning, image and chart tools) and a large vendored dependency tree. Most of the 175 markdown files are vendored library docs. Only the skills and the project spec are relevant here. The MIT copyright line names the upstream project, so keep that attribution if anything is adapted.

## Worth borrowing

- Evidence grade on every run record. Each experiment record ends with a validation status and a grade of strong, partial, or insufficient, plus a claim boundary. Source: `skills/experiment-provenance/SKILL.md`, "Required provenance fields" and step 5. Our strength ladder grades the verb in a sentence. This grades the run behind it. A `rabbit-papers` plan could keep one such line per planned experiment, so the claim map has a place to point.
- Freeze the scenario before the run. The benchmark skill says to fix the scenario definition and the acceptance criteria before any run, and to write summary sentences only after the data is logged. Source: `skills/benchmark-logging/SKILL.md`, "Workflow" steps 1 and 5. Our `evaluation.md` says to state the setup once. Adding "fixed before the first run" is a one-line change.
- Failure logging with a retry policy. Source: `skills/benchmark-logging/SKILL.md`, step 4. Our guardrail 3 keeps negative results. A count of retries is the missing half, because a result after five tries is not the same as one on the first.

## Anti-slop we are missing

Nothing new. The one writing skill that touches this area, `humanize-text`, is the counter-example and is covered under Leave behind.

## Scripts and resources

- `skills/experiment-provenance/SKILL.md`: the six required fields. Worth reopening for the plan mode.
- `skills/benchmark-logging/SKILL.md`: the minimum record and the freeze rule.
- `skills/docx-review/SKILL.md`: writes tracked changes and comments into an existing Word file. Worth noting for a future `revise` path, because our `--against` guard reads only `.tex` and `.md`. A tracked-changes output would fit an author who works in Word.

## Leave behind

- `skills/humanize-text/SKILL.md` teaches the rewriter to beat AI detectors. It lists "bypass AI detection" as a trigger, adds a "detection risk" rating to each output, and tells the writer to add "personal touches" such as "In my experience" and "Mild opinions". Those invent first-person claims in text the author will sign. Our project's aim is the reverse: keep the author's claims and remove machine patterns. Do not adopt any of it.
- The same skill advises deliberate imperfection (typos, sentence fragments, starting with "And"). That lowers the quality of a manuscript on purpose.
- `skills/scientific-writing/SKILL.md` is a 900-byte checklist with no rules behind its items.
- `docs/` contains release announcements and a CVE note. Not relevant to writing.

## Red flags

- `AGENTS.md` tells the agent that repository guidance "takes precedence over similarly named user-level skill copies". That is an instruction to an AI reader about its own configuration. Noted, not followed.
- `skills/humanize-text/SKILL.md`, described above: it asks for invented opinions and first-person experience in text that is published as the author's.
- `skills/phi-cleaner/SKILL.md` is a detect-and-remove tool for clinical text. It says it is not a compliance determination. Fine as stated.
- `workspace/skills/weather/SKILL.md` calls a third-party weather service with a place name in the URL. Not writing-related, but it is a location sent to an outside host.
- The README says the runtime sends no telemetry. The files read do not check that claim.

## Read

- README.md (first 2,000 characters)
- spec.md (first 1,200 characters)
- AGENTS.md
- workspace/AGENT.md (first 1,000 characters)
- skills/humanize-text/SKILL.md
- skills/scientific-writing/SKILL.md
- skills/experiment-provenance/SKILL.md (first 2,500 characters)
- skills/benchmark-logging/SKILL.md (first 1,200 characters)
- skills/docx-review/SKILL.md (first 3,000 characters)
- skills/phi-cleaner/SKILL.md
- grep across non-vendor markdown for injection, telemetry, and key-handling terms

Not opened: the Go source, the other skills (quarto, pubmed, pptx, pdf, image tools), the workspace persona files beyond the first, and the vendored README files.

Verdict: low
