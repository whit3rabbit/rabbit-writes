# flonat/flonat-research

URL: https://github.com/flonat/flonat-research
Commit: fbb0d35
License: MIT (2026, Florian Burnat)
Category: Skill Suites

## What it is

A client-neutral research framework for Claude Code and Codex with 536 markdown files, about 90 skills, a set of agents, rules, and hooks. The academic-writing core is `proofread`, `voice-editor`, `weakness-scanner`, `referee2-reviewer`, and a shared citation-integrity contract. The repository is large and the sample here is about 25 files. Most of the rest covers task management, presentations, posters, and course work.

## Worth borrowing

- Causal-language audit against the design. The proofread category flags "X causes Y" when the design is observational, and it sets an allowed verb per design: DiD, RDD, or IV allows "we estimate the causal effect" with qualifiers, OLS with controls allows "we find a relationship", and correlational work allows no causal verb. Source: `skills/proofread/references/check-categories.md`, "Causal Language Audit". Our strength ladder covers the same ground, but only as a table a human reads. A scanner for the verb list, keyed on a design word such as "difference-in-differences", "instrument", or "regression discontinuity" in the same section, would make it mechanical.
- Text-to-table number cross-check. Every number in the prose must match its table or figure, and every table must be referenced in the text. Source: `skills/proofread/references/check-categories.md`, "Numeric Text to Table Cross-Check". We check abstract against body (`paper-abstract-number`) but not body against tables. Part of this is a script (sample size and p-value strings) and part is a model reading.
- Preprint staleness. A citation whose entry looks like a preprint (arXiv, SSRN, NBER URL, or a `@techreport` or `@unpublished` entry) should be checked for a published version, and flagged as a major issue if one exists. Source: `skills/proofread/references/check-categories.md`, "Preprint Staleness". Our `--lookup` already asks Crossref and arXiv whether an entry exists. Asking whether an arXiv entry now has a journal DOI is a small extension.
- Stamped check receipts. The citation-integrity contract hashes every in-scope `.tex` and `.bib` file with SHA-256 into a manifest. Each check writes the hash list next to its report, and the assembler refuses to combine reports with mismatched digests. Source: `skills/shared/citation-integrity-receipt.md`, "Files and frozen scope". Our checkers print results with no record of which file bytes they read. The `rabbit-papers` checker documents no such record, as far as the skill text says. Adding a digest to the `--json` output would stop a stale report from passing as current.
- Separation of duties. Bibliography checks do not judge prose, and claim checks do not resolve metadata. Source: `skills/shared/citation-integrity-receipt.md`, "Ownership boundary". Our `paper_check.py` mixes both, and splitting them has a cost.
- Verify a response letter against the manuscript. The referee agent says to check any claim in an author's response against the primary artifact, not against the letter. Source: `agents/referee2-reviewer.md`, "Data-fence". Relevant if `rabbit-papers` adds a rebuttal mode, which it currently defers.

## Anti-slop we are missing

- Causal verbs on observational designs. Example I made up: "Income causes better sleep, using a survey of 900 adults with no instrument." Detectable by script with a design-word and verb-list pair in one paragraph. This is a claim-strength check, not a pattern check, and it belongs in the paper checker.
- Significance used without its meaning. "The effect is significant" with no statistical or practical qualifier. The proofread skill flags it as ambiguous. A script can flag bare "significant" in a results paragraph that has no nearby "p <" or "statistically". Our `tier3` list already scores `significant` at density, so the new check is a narrower rule, not a new word.
- Coefficient with no units. "A coefficient of 0.031" with no scale. A model reading is needed here, because the check depends on what X and Y are.

## Scripts and resources

- `skills/proofread/references/check-categories.md`: the eleven categories with their thresholds. Worth reopening for `rabbit-papers` audit mode.
- `skills/shared/citation-integrity-receipt.md`: the manifest and receipt contract. Worth reopening if the digest idea is taken.
- `agents/referee2-reviewer.md`: the data-fence and the report-path rule. A usable template for the data-fence in our review pass.

## Leave behind

- `skills/voice-editor/SKILL.md` gives a "30 to 40 percent of AI output must be edited" rule, with thresholds for too much and too little editing. No source is given for the numbers, and they are presented as a fact about the work. Do not adopt the figures.
- The voice editor's three-tier slop list duplicates ours and adds nothing.
- The repository ships managed copies into `~/.claude/`, `~/.agents/`, and `~/.codex/`. The README says to pick one checkout as the installer source on a machine, because two checkouts overlap. That is a real cost. Read the install step before running it.
- The proofread severity scale is described in words only, so two reviewers would disagree on the edges. The rest of the repository is course, poster, and task-management content, which is out of scope.

## Red flags

None seen in the files read. The referee agent treats the manuscript and any reviewer letter as data. `AGENTS.md` and `AI.md` are framework configuration with placeholders, not instructions to act outside the project. The install step writes to home-directory folders, which the README states, but it changes the user's machine outside the project.

## Read

- README.md (first 1,800 characters)
- AGENTS.md
- AI.md (first 1,500 characters)
- MEMORY.md (first 600 characters)
- skills/voice-editor/SKILL.md (first 4,000 characters)
- skills/shared/rhetoric-principles.md (first 4,000 characters, deck writing, out of scope)
- skills/proofread/SKILL.md (first 3,500 characters)
- skills/proofread/references/check-categories.md (three sections, by search)
- skills/weakness-scanner/SKILL.md (first 3,000 characters, scope only)
- skills/shared/citation-integrity-receipt.md (first 2,500 characters)
- agents/referee2-reviewer.md (first 2,000 characters)

Not opened: the other 500-plus files. Most of the skills folder was not read, including `paper-critic`, `devils-advocate`, `latex-polish`, and `review-response`, which may overlap ours.

Verdict: medium
