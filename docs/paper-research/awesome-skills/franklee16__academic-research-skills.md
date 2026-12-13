# franklee16/academic-research-skills

URL: https://github.com/franklee16/academic-research-skills
Commit: 9a4b2db
License: no top-level license file. About 160 nested LICENSE files with mixed terms, so each subfolder needs its own check before anything is copied.
Category: Discipline-Specific Packs

## What it is
A catalog of about 60 skill folders for economics, finance, and social science research, grouped by task (writing, humanizing, citations, review, figures, and more). It is a collection of other people's skills, not one design. Most of the 4,359 markdown files are in the two largest sub-collections (`Awesome-Journal-Skills-main` and `lit-review`), which I did not read.

## Worth borrowing
- Field-level metadata check for references. `reference-checker` compares each submitted reference against Crossref or publisher metadata, field by field (title, authors, venue, year, volume, issue, pages, DOI). It keeps a "match quality" column (exact, near exact, partial, mismatch, not found, ambiguous) apart from a status column. Our `paper_check --lookup` only asks whether a record exists. Source: `reference-citation/reference-checker/SKILL.md`, "Verification Workflow" and "Required Per-Round Output".
- Two more checks in that same file: flag a preprint when a peer-reviewed version exists, and flag a retracted article. Source: same file, "Check whole-list issues".
- Freeze the claim list before verifying it. `citation-check-skill` extracts claims in one pass, shows the list, and forbids new claims in the verify pass. Our `review` mode has no such freeze. Source: `reference-citation/citation-check-skill-main/SKILL.md`, "Two-Pass Architecture".
- Connective-preserving fixes. When a fix removes a sentence-opening transition, replace it or restructure the sentence, and never just delete it, or the prose goes choppy. Our safe autofix may delete one outright. Source: `humanizer/humanizer_academic-main/SKILL.md`, "Pattern 30".
- Delete-the-word test for ornamental adverbs. Delete the adverb in your head, and if no information is lost, it was decoration. Source: `humanizer/humanizer_academic-main/SKILL.md`, "Pattern 29".
- Academic exemption for analytic questions. The same file keeps "Who selects into X" and "What predicts Y" as legitimate openers in introductions and discussions. Our catalog flags rhetorical question openers without an academic exemption. Check whether our academic register handles this before relying on it.

## Anti-slop we are missing
- Ornamental -ly intensifiers in academic prose. Example I made up: "The effect was remarkably consistent across sites." Script can flag a list of words (markedly, remarkably, strikingly, profoundly). Only a reader can tell a functional adverb (approximately, consistently) from an ornamental one. Source: `humanizer_academic-main/SKILL.md`, "Pattern 29".
- Non-locative "where" after a comma. Example I made up: "We ran 40 epochs, where loss flattened." A script can flag ", where" and a reader decides whether it names a place or a condition. Source: "Pattern 24".
- "yield" used for a result. Example I made up: "The model yielded 0.91 accuracy." Script can flag it, with an exemption for chemistry. Source: "Pattern 25".
- "via" for "through" and "Beyond" as an additive opener. Example I made up: "Data were collected via a survey." Script can flag both, with an exemption for technical contexts such as "via API". Source: "Patterns 20 and 21".
- Restatement markers. "In other words," "Put differently," and "That is," followed by the same claim again. A script finds the markers, and only a reader confirms the restatement. Source: "Pattern 32".
- Statistical "linked to" for an association. A verb swap that depends on context, so a regex alone would damage noun uses. Source: "Pattern 19".
- Numbered-list inflation ("Five things to know"). Our list may cover it under item 53, but I could not confirm that from the headings alone.

## Scripts and resources
None opened. The repository has `scripts/` folders under several sub-collections, but I did not read any of them.

## Leave behind
- `defensive-writing-checker` tells the author to omit weak results, avoid limitations, and not explain failures. That directly contradicts our guardrail 3 in `rabbit-papers`. Do not adopt any of it.
- `humanizer_academic-main` optimizes for AI-detector scores. It cites a detector logit change, and its goal is a lower score, not a better sentence. That is the wrong target for us, and the rule set should not be used to chase a score.
- `humanizer_academic-main` hard-codes one author's writing profile as its voice reference. It is a personal profile and does not generalize.
- `avoid-ai-writing-main` allows one em dash per 1,000 words. Our rule is zero.
- `citation-check-skill-main` treats any rounding as a numerical error. Papers round to display precision all the time, so this rule would fail correct tables.
- `citation-check-skill-main` says its output is deterministic. An LLM run cannot promise that, and the repo gives no test for it.
- The curly-quote entry in `humanizer_academic-main` has identical before and after examples, so the rule does nothing as written.
- Heavy overlap with our catalog. Most of `avoid-ai-writing-main` is covered by our 63 patterns and lexicon.

## Red flags
- None seen for injection or telemetry in the files I read.
- The defensive-writing guidance is an ethics problem, not an injection. Recorded under "Leave behind."
- Subfolders I did not read (CNKI access, the Chinese reading tools, and the citation-manager scripts) may make network calls. Check before use.

## Read
- `README.md` (lines 1 to 140 of 260)
- `humanizer/avoid-ai-writing-main/SKILL.md` (full)
- `humanizer/academic-humanizer-main/SKILL.md` (full)
- `humanizer/humanizer_academic-main/SKILL.md` (lines 1 to about 660, through Pattern 34)
- `humanizer/defensive-writing-checker/SKILL.md` (full)
- `reference-citation/reference-checker/SKILL.md` (full)
- `reference-citation/citation-check-skill-main/SKILL.md` (full)
- Not read: top-level `CLAUDE.md`, the 260-line README tail, `paper-writing/`, `review-revise/`, `lit-review/`, `Awesome-Journal-Skills-main/` (2,626 markdown files), and all scripts.

Verdict: medium
