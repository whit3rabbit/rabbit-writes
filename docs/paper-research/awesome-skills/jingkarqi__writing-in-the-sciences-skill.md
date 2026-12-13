# jingkarqi/writing-in-the-sciences-skill

URL: https://github.com/jingkarqi/writing-in-the-sciences-skill
Commit: 533fa61
License: MIT (LICENSE file, 2026 jingkarqi)
Category: Academic Writing & Drafting

## What it is

A Codex skill for scientific and technical writing, built on a Stanford Coursera course in writing science. It routes a request to one of nine modes (manuscript, review article, grant, letter, personal statement, peer review, lay summary, news, general revision), then loads a short reference file. The repository is 39 MB, mostly `assets/`, which holds course-note mirrors and one `.docx`.

## Worth borrowing

- Reserve "significant" for statistical significance in Results. `references/manuscript.md` says this. Our `lexicon.json` lists "significant" only in tier 3, scored at density, so one loose use in a results paragraph is never flagged. A script can flag a sentence that contains "significant" but no p-value, interval, or named test. Source: `references/manuscript.md`, Results.
- Reviewer reading order. `references/publishing-and-peer-review.md` says a reviewer reads the abstract, then tables and figures, then the full paper, then the introduction, methods, results, and discussion. Our `review.md` gives no reading order. Adding one line to the review mode would tell the subagent where to look first, and it would catch a figure that carries a claim the text never makes.
- Check that every reference supports the claim beside it, not only that it exists. `references/process-and-revision.md`, Final Checks. Our `paper_check.py` confirms that keys resolve. Support is still a model judgment, and our `argument.md` already asks for it, so this is confirmation rather than a new tool.

## Anti-slop we are missing

- Nominal verb phrases such as "conduct an analysis" and "perform an evaluation" in place of the verb. Example I made up: "We conducted an evaluation of the retrieval step." A script can match verb-plus-article-plus-action-noun. I confirmed by search that `lexicon.json` has no "conduct" entry. Source: `references/core-style.md`, Sentence-Level.
- "There is" and "there are" as clutter openers. Example I made up: "There is a gap in how prior work handles drift." A script can match these at sentence start. I confirmed by search that `lexicon.json` does not list them. I did not check the regex patterns in `rwlib`, so one may exist there. Source: `core-style.md`.
- Acronyms not defined within each section, and not redefined in long papers. A script can check the first use of an all-caps token in each section for a parenthetical definition, with some false hits on standard acronyms. I found no acronym check in our code. Source: `core-style.md`.
- Significance claims with no test named in the sentence (the same item as the first bullet above, restated as a sentence-level check). Model reading is still needed for whether the test was right.

## Scripts and resources

None. The repository contains no scripts apart from `agents/openai.yaml` metadata.

## Leave behind

- `assets/` holds course-note mirrors (`source-unit-*.md`) and a `.docx`, all titled after the Stanford course units. I read only the table of contents of Unit 02. The material appears to reproduce course content, and its copyright status is unclear. We should not copy any of it, and this repo should not be cited as a source for course wording.
- The nine-mode router is heavier than we need. Our plugin already routes by register and form.
- The rule "tables and figures first, abstract last" is the same as our `rabbit-papers` section order in spirit, but our order differs (results, method, introduction, related work, discussion, abstract). Neither is cited from a source here.
- Most of the workflow repeats generic writing advice. The useful rules are short and already in our voice and register docs.
- Skills for grants, letters, and personal statements are outside a research paper and are not relevant to `rabbit-papers`.

## Red flags

- The assets appear to mirror copyrighted course material. This is a licensing concern, not an injected instruction, and the repo's MIT license may not extend to third-party course content.
- No injection text, telemetry, or network calls seen in the files I read.

## Read

- SKILL.md
- README.md (first 30 lines)
- references/core-style.md
- references/manuscript.md
- references/process-and-revision.md
- references/publishing-and-peer-review.md
- assets/Unit 02 - Verbs/source-unit-02-verbs.md (first 12 lines, table of contents only)

Not read: the remaining reference files (grants, letters, personal statements, broader audiences, review articles). They fall outside a research paper.

Verdict: low
