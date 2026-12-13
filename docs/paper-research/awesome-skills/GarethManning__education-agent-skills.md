# GarethManning/education-agent-skills

URL: https://github.com/GarethManning/education-agent-skills
Commit: 17b648e
License: CC BY-SA 4.0 (LICENSE). Share-alike, so text copied into our MIT plugin would carry the license. Take ideas only.
Category: Discipline-Specific Packs

## What it is
A library of 165 teacher-facing education skills across 20 domains (lesson plans, rubrics, curriculum audits, learning science). The skills are pedagogy prompts, not writing or citation tools. Its docs are the useful part for us: a skill quality rubric, an evidence-strength scheme, and a public list of rejected practices.

## Worth borrowing
- Three-state verdict per review criterion: "supported in text," "concern," or "not established," each with a reason and a source. Our `rabbit-papers` review mode gives severity and status, but it does not separate "checked and fine" from "not checked." Source: `docs/SKILL_QUALITY.md`, "Eight review criteria".
- Evidence for one part does not validate the whole. The repo says a finding about one component does not support a claim about a composed workflow. Our `rabbit-papers` claim map can use this as a rule when a paper stacks results from separate experiments. Source: `docs/SKILL_QUALITY.md`, "Evidence and original methods".
- Distinguish study finding, theory, practitioner heuristic, and original synthesis. Our `argument.md` strength ladder covers the verb side but not the source type. Source: `docs/SKILL_QUALITY.md`, "Educational and evidence integrity".
- A public exclusions list with a reason and a key reference for each debunked practice. A similar list in `rabbit-papers` could name claims we flag when they show up in a draft, such as well-known myths cited as fact. Source: `docs/EXCLUSIONS.md`.
- Honest status labels on each guidance item. The `panel-review` skill says its numeric gates are "practitioner heuristics, not validated gates," and that a simulated panel in one session does not show improvement over shared-context review. Our `review` mode already says this kind of thing about same-family reviewers, so the idea is only a reminder to state the status of every threshold we ship. Source: `skills/professional-learning/panel-review/SKILL.md`.

## Anti-slop we are missing
Nothing new. The repo has no writing-quality rules. Its pedagogy guidance is about content design, and it does not describe machine-writing patterns in prose.

## Scripts and resources
- `scripts/validate-skills.py`: validates the frontmatter of all skills. Not opened, so I cannot say what it checks beyond the name. Worth a look only if we need a frontmatter validator for our own skills.

## Leave behind
- The skills are pedagogy, and their "evidence_strength" labels are self-assigned metadata. The repo says so itself: the labels are "not a new mapping, regrading or uniform review." Do not treat them as a rating scale for our content.
- The panel review is one session playing seven roles. The repo admits the gain over one reviewer is unproven. We should not copy the seven-role format unless we first show it helps.
- Mixed legacy values in the metadata (for example "low-moderate" and "medium") show that the schema drifted. Our validator should not learn this lesson the hard way.

## Red flags
- None seen. Injection text, telemetry, and fabricated claims were not present in the files I read. The MCP server (`mcp-server/`) was not opened, so I cannot speak to its network behavior.

## Read
- `README.md` (lines 1 to 120)
- `AUDIT.md` (first 6 KB, a historical Codex compatibility audit)
- `docs/SKILL_QUALITY.md` (first 3.5 KB)
- `docs/EXCLUSIONS.md` (first 2 KB)
- `skills/professional-learning/panel-review/SKILL.md` (first 5 KB)
- Not read: the other 900-plus markdown files, `docs/REVIEW.md`, `docs/EVIDENCE.md`, and the scripts.

Verdict: low
