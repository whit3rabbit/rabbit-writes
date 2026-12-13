# agents365-ai/365-skills

URL: https://github.com/agents365-ai/365-skills
Commit: 0a1679d
License: none at the repo root (no LICENSE file). Some plugin frontmatter says MIT and some plugins are said to come from private or frozen sources (README). Copy nothing.
Category: Literature Search & Discovery

## What it is

A marketplace of about 30 agent plugins, 221 markdown files in all. Most are unrelated to writing: diagrams, text-to-speech, image and video generation, Obsidian, and a coding-agent harness. The research plugins are `scholar-deep-research` (an eight-phase literature review pipeline), `scientific-thinking-general` and `-biology` (reasoning checklists), `grant-thinking-general` (proposal logic), `journal-meta` (paper metadata lookup), and several search and download tools.

## Worth borrowing

- A bibliography preprint check. `plugins/scholar-deep-research/.../references/pitfalls.md` (item 4) and `.../quality_assessment.md` ("Preprint handling") say a claim should not rest only on preprints, and an arXiv-only entry should be marked as a preprint in the body. The same file says a preprint with over 100 citations and over 12 months without a journal version gets a note. Our `paper_check.py` already reads `.bib`, so flagging entries with an `eprint` field and no `journal` field, and claims that cite only those entries, fits the current design. This is the best idea in the batch.
- A required finding per self-review item. `.../assets/prompts/self_critique.md` asks for a one-line finding on every item "even if the answer is 'checked, no issue found, here's why.'" It also says an empty findings list is itself a flag. Our `review` mode gives a status per finding but does not require a line when a check passes. Source: `self_critique.md`, top section, and `pitfalls.md` item 10.
- The single-source claim test. `self_critique.md`, item 2: for each claim with one supporting source, ask whether the paragraph stays honest if that source is wrong. If not, find a second source or downgrade the verb. Our claim and evidence map has an evidence column but no count of sources per claim.
- The honest-reader test. `self_critique.md`, item 13: find any sentence that sounds more confident than the cited paper's own framing. When the cited entry has an abstract, a script can compare hedge words in the sentence against the abstract. A model reading is needed for the rest.
- A retraction check before citing. `quality_assessment.md`, "Retraction check," names Crossref's `is-corrected-by` relation and OpenAlex's `is_retracted` flag. Our `--lookup` already calls Crossref and checks existence only. Adding these two fields is a small extension.
- A title lookup can return the wrong version. `plugins/journal-meta/skills/journal-meta/SKILL.md`, step 1: a title search returns one top match, which may be a preprint or a re-indexed copy, so confirm the DOI and year. Our `--lookup` says "found is not verification," which is right but does not mention this case.

## Anti-slop we are missing

Nothing new. The scientific-thinking skill asks for a label on each claim (observed, inferred, assumed) and warns against treating a label as a mechanism. Our strength ladder in `argument.md` covers the same ground.

## Scripts and resources

- `plugins/scholar-deep-research/skills/scholar-deep-research/assets/prompts/self_critique.md`: the fourteen-item checklist. Worth reopening for the review mode.
- `plugins/scholar-deep-research/skills/scholar-deep-research/references/quality_assessment.md`: preprint, retraction, and sample-size notes. Read it before adding any of the checks above.

## Leave behind

- Most of the repository does not apply to us.
- `journal-if` bundles a CSV of impact factors (README). Clarivate's JCR data is copyrighted. `paper-search-pro` deliberately avoids committing this kind of data, and we should not copy the CSV.
- The sample-size smell table in `quality_assessment.md` gives numbers with no source. Use the idea, not the numbers.
- The scholar-deep-research pipeline is script-heavy, with seven sources and several phases. We do not need that.

## Red flags

- `paper-fetch` (README row) has a seven-source PDF fallback that includes Sci-Hub. Same concern as in the `gs-skills` writeup. Not something we should adopt.
- The scientific-thinking and grant-thinking skills run `git ls-remote` against the skill's origin once a day and offer `git pull` if the tag is newer. Benign, and it asks first. Noted.
- No injection text seen in what I read.

## Read

- `README.md` (first 100 lines)
- `plugins/scientific-thinking-general/skills/scientific-thinking/SKILL.md` (first 150 lines)
- `plugins/scientific-thinking-general/skills/scientific-thinking/checks.md` (full)
- `plugins/grant-thinking-general/skills/grant-thinking-general/SKILL.md` (first 150 lines)
- `plugins/grant-thinking-general/skills/grant-thinking-general/checks.md` (full)
- `plugins/journal-meta/skills/journal-meta/SKILL.md` (first 120 lines)
- `plugins/scholar-deep-research/skills/scholar-deep-research/SKILL.md` (first 150 lines)
- `plugins/scholar-deep-research/skills/scholar-deep-research/references/quality_assessment.md` (full)
- `plugins/scholar-deep-research/skills/scholar-deep-research/references/pitfalls.md` (full)
- `plugins/scholar-deep-research/skills/scholar-deep-research/assets/prompts/self_critique.md` (full)

Not read: the other 200 or so markdown files, including the `paper-fetch`, `journal-if`, `zenodo`, and `asta` skills, and every script. The batch file gave 221 markdown files, so this read covers about 5 percent of them. The verdict rests on the research plugins only.

Verdict: medium
