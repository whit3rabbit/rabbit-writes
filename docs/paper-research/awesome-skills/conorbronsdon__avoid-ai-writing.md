# conorbronsdon/avoid-ai-writing

URL: https://github.com/conorbronsdon/avoid-ai-writing
Commit: 4c6a9b4
License: MIT
Category: Writing Quality & De-AI

## What it is

A de-AI editing skill (v3.41.0) with a large catalog in references/patterns.md (about 1,060 lines), a tiered word list, context profiles with a tolerance matrix, voice profiles, four modes (rewrite, detect, edit, structure), and a preservation validator. Most of the repo is detector code, evals, and Vale rules, which I did not open. This is the closest project to ours, and its catalog overlaps ours heavily.

## Worth borrowing

- Editorial decision cards. Each rule gets four outcomes: Apply, Edit (with an example), Keep (with an example), and Flag a gap. "Flag a gap" says to report a missing fact instead of inventing it. ours.md lists no keep or gap outcome per rule. File: references/patterns.md, the ec-* cards.
- A never-inject list for rewrites: no invented speaker experience, no manufactured stakes, no forced contrarianism, no performed candor, no staccato conversion, no invented specifics. These are failures the rewrite adds, which a detector cannot see. File: SKILL.md, "Never inject these".
- A one-line gate for each edit: did the information and stance come from the source, and does the requested scope allow the change. File: SKILL.md, "The test".
- Named versus vague references (structure mode, check 5). Count named sources and vague ones ("experts", "recent research") per piece. A number does not name its source. Useful for rabbit-papers related work and discussion. File: references/patterns.md, "Structure mode".
- Mannered prose test: would a literal phrase say the same thing more exactly. Judgment only. File: references/patterns.md, "Mannered prose".

## Anti-slop we are missing

- Less-like-X-more-like-Y reframes. Made up: "The tool feels less like a linter and more like a reviewer." Regex can match the joined frame. Fix only when the source says what changed. File: references/patterns.md, "Less like X, more like Y".
- Tradeoff-free promises. Made up: "It scales to large repos without sacrificing speed." Regex on "without sacrificing" or "without compromising" before a quality noun. Carve out literal data or downtime clauses. File: patterns.md, "Tradeoff-free promises".
- Dramatized contrast against an invented crowd. Made up: "We shipped it in 2022 while everyone else was still debating timelines." Regex on "while everyone else" with a dismissive verb. Accepts some literal false positives. File: patterns.md, "Dramatized contrast against the crowd".
- Stranded auxiliary contrast. Made up: "The tool crashed, and the logs didn't." Regex is possible. Judge by density across the piece. File: patterns.md, "Stranded auxiliary contrast".
- Numbered list inflation. Made up: "Three key takeaways:" followed by two bullets. Regex on a count word before "takeaways" or "things to know". File: patterns.md, "Numbered list inflation".
- Fake-casual props. Made up: "*checks notes*" in a formal post. A closed list of six stage directions and four wink parentheticals, so it is cheap and precise. File: patterns.md, "Fake-casual register".
- List-label periods. Made up: "- **Intros.** Years of conferences." Regex on a bold label ending in a period. File: patterns.md, "List-label periods".

## Scripts and resources

- references/patterns.md: the catalog and tolerance matrix. Worth reopening.
- skills/preservation-verifier/SKILL.md: splits protected-content loss (blocking) from residual pattern growth (warning). Our verify guard blocks on lost facts. The warning tier is the only new bit.
- skills/false-positive-reviewer/SKILL.md: keeps interpretation of a flag out of the authorship verdict. We say this in rabbit-writes, but not as a separate role.
- Not opened: scripts/ (about 60 files), detector/, vale/, evals/. Names suggest a per-rule false-positive harness (scripts/fp-measure.js, evals/fp-by-rule/). Open before relying on any number it reports.

## Leave behind

- Conflict with ours: transition words (Moreover, Furthermore, Additionally) are P2 cuts here. humanizer_academic's evidence says academic prose needs them. Keep our relaxed academic handling.
- Conflict with ours: em dashes are relaxed in essays and blog posts here. Our repo prose rule keeps em dashes at zero. Keep that.
- Much of the catalog is judgment only, and it says so. Honest, but most of its roughly 1,000 lines cannot run as a check.
- Many entries cite blog posts, vendor prompt guides, a 2026 Wikipedia revision, and industry studies. I checked none of them. Treat the figures as the repo's claims.
- Entries name 2026 model families (GPT-6 Astra, Claude Opus 5). They will age fast.

## Red flags

None seen in the files read. SKILL.md tells the agent to run bundled Node scripts (detect.js, normalize-quotes.js with --write) against the user's file. Not an injection, but it is a run instruction we would not follow from a third-party skill.

## Read

- SKILL.md (full)
- references/patterns.md (full)
- skills/preservation-verifier/SKILL.md (full)
- skills/false-positive-reviewer/SKILL.md (full)
- LICENSE (first lines)
- The file list for the rest of the tree.

Verdict: high
