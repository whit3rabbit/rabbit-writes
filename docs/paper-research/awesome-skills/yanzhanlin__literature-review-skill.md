# yanzhanlin/literature-review-skill

URL: https://github.com/yanzhanlin/literature-review-skill
Commit: 7328261
License: MIT (2026, YAN)
Category: Literature Search & Discovery

Chinese-language repository. Ideas that carry over to English are listed under the first heading below. Ideas that only fit Chinese degree rules are listed separately.

## What it is

A five-skill suite for a literature review pipeline: search (PICO, SPIDER, PRISMA-S), access (a six-level legal access ladder), reading (Keshav's three passes, Cornell and Zettelkasten notes), review writing (concept matrix, gap types, Boote and Beile scoring), and a thesis chapter 2 variant. A top-level router skill picks the sub-skill. Most of the content is a set of reference notes that cite the methodology papers.

## Worth borrowing

Carries over to English:

- Self-scoring bias correction. The Boote and Beile scorecard tells the author to subtract one point from a self-score, and to have a peer score it when the two differ by two or more. Source: `skills/文献综述写作/assets/boote-beile-scorecard.md`. Our `literature-review` form has tells but no scored gate. A 12-item checklist with a fixed fix order (fix the author-chain problem first, then concept organization) would give `rabbit-papers` a review-shaped checklist. Possible, but it duplicates the Boote and Beile method and needs a license check of the paper's own wording.
- Gap taxonomy with a signal and an example per type. Six types (evidence, knowledge, practical, methodological, empirical, theoretical), each with an identification signal and a template sentence. Source: `skills/文献综述写作/references/gap-types.md`. Our `argument.md` has only structural versus quantitative. The taxonomy is more usable as a scan list when a student is hunting for a topic. The cited source is Miles (2017), so cite it and do not copy the table.
- Synthesis moves as a list of named sentence frames (contrast, categorize, progression, conflict). Source: `skills/文献综述章节/references/synthesis-vs-summary.md`. Mostly already in our `literature-review.md` form under Tells, but the form names no positive moves. Small addition if we extend the form.

Chinese-only: a thesis citation mix (30 to 40 percent Chinese sources, a degree-committee norm) and the mainland access ladder (CNKI, Wanfang). Neither is a writing practice.

## Anti-slop we are missing

- Author-chain paragraphs. A review where three or more consecutive sentences open with `Surname (Year)` reads as a bibliography. Our `literature-review.md` tells this in prose, and no check fires on it. A script could count consecutive sentences that start with a capitalized surname followed by a year in parentheses. Detectable by script, with a regex on the first two tokens of each sentence. Example I made up: "Lee (2019) tested X. Park (2020) tested Y. Shah (2021) tested Z." Source: `skills/文献综述写作/references/synthesis-vs-summary.md`, the summary example.
- Fake synthesis closers. A sentence such as "This suggests that X may miss important conditions" with no named condition after it. Model reading only, because the check needs to know whether the condition was named. Source: `skills/文献综述写作/references/synthesis-vs-summary.md`, the synthesis example.

## Scripts and resources

- `skills/文献综述写作/assets/boote-beile-scorecard.md`: the scoring sheet with the self-score rule. Worth reopening if we build the review gate above.
- `skills/文献检索/assets/picos-worksheet.md`: a search-terms worksheet. Not needed, since our tools do not search.

## Leave behind

- Most of the repository is reference prose with citations to methodology papers. We cannot verify those citations from the files alone, and the repository does not say it checked them.
- The search skill cites PRISMA-S and a 2020 database comparison as if they settle which database to use. They do not, and the skill does not say what it did instead.
- The reading skill's appraisal checklists are long (30 items for empirical work) and generic. Several items, such as "Cronbach's alpha at least .70", are rules of thumb presented as requirements.
- The routing `SKILL.md` lists about ten trigger phrases in each direction. It works as a router but adds nothing to our engine.

## Red flags

None seen. No network calls in the files read. The access skill describes contacting authors for papers (Level 4 with email templates). That is a request to a third party and a user action, not something the agent does.

## Read

- README.md
- SKILL.md
- skills/文献综述写作/SKILL.md
- skills/文献精读/SKILL.md
- skills/文献精读/references/critical-appraisal.md
- skills/文献综述写作/references/gap-types.md
- skills/文献综述写作/references/prompt-critical-synthesis.md (first 1,200 characters)
- skills/文献综述章节/references/synthesis-vs-summary.md
- skills/文献综述写作/assets/boote-beile-scorecard.md
- skills/文献检索/SKILL.md (first 1,800 characters)

Not opened: the other reference and asset files, the access ladder, and the citation tables.

Verdict: low
