# flyer-li/paper-analyst

URL: https://github.com/flyer-li/paper-analyst
Commit: 1e385a3
License: MIT (LICENSE, Yifei Li, 2026)
Category: Reading, Summarization & Q&A

## What it is

A Claude skill that reads one academic paper from a PDF or pasted text and writes a Chinese-language analysis: metadata, classification, contributions, method, results, and optional slide outlines. It has a strict anti-hallucination checklist and a small PDF metadata script built on pypdf.

## Worth borrowing

- Tag every contribution by where it came from. Each claim is either `[原文声明]` (stated in the paper, with a section, figure, table, or quote) or `[模型归纳]` (the model's inference, with its stated basis). See SKILL.md, "Anti-Hallucination Rules" 1 and 5, and references/quality-checklist.md, "Evidence Binding Format". `rabbit-papers` binds claims to evidence through the claim-and-evidence map, but nothing marks which sentences in a reader's own summary are the author's words and which are ours. That split is useful for `rabbit-reads` cheatsheets, where a concept card can blend the book's claim with our gloss. Check `rabbit-reads` before adopting it, because it may already keep the distinction in its source column.
- Pick the template from the paper, not from the topic. The type rubric (references/paper-type-rubric.md) needs two or more indicators per type, uses the abstract's own claim to break ties, and falls back to a "cross-disciplinary" label with both types noted. The rule "do NOT assume AI/ML" is the useful part. Our `rabbit-papers` picks `references/packs/cs-ml.md` from the venue. A check that the venue pack matches what the paper does would catch a systems paper filed under ML conventions. This is a small addition, and it fits a `plan` or `audit` step.
- Say the input quality first. The skill grades the PDF as good, degraded, or severely degraded, puts that grade in the header, lists the sections it could not read, and changes mode when the text is poor (SKILL.md Step 1, references/quality-checklist.md, "Degraded PDF Protocol"). Our `rabbit-reads` has a text-extraction step, and a grep of it found no line that reports extraction quality to the reader. A one-line header with the extraction grade would make a bad extraction visible to the reader.
- The extended mode limits prior-work claims to the paper's own reference list, with no web search, and tags the output with that limit. That is a clean way to keep a provenance boundary.

## Anti-slop we are missing

Nothing new. The repository has no prose-quality rules. Its checklist targets factual drift, not style.

## Scripts and resources

- `scripts/extract_pdf_meta.py`: pypdf metadata plus a scan heuristic (fewer than 100 characters of text in the first three pages means "likely scanned"). Simple and clear. The heuristic is crude, so do not copy it without a test on a two-column arXiv PDF.
- `references/quality-checklist.md`: the pre-output checklist and the "common hallucination patterns" table. The table is short and worth one reread for `rabbit-papers` review wording.

## Leave behind

- The output is fixed to Chinese by default and most of the tag names are Chinese. Anything that ships to English readers would need a rewrite of the tags, and the tag names are not a contract anyone else uses.
- The type rubric asks for "2+ indicators," then gives a survey type "1 indicator." The rule is inconsistent and the file does not say why.
- The paper-type labels (AI, algorithm, systems, empirical, survey, other) are a classification the skill imposes. Our packs are keyed by venue, and mixing the two schemes would confuse both.
- Step C hands the analysis to a `pptx` skill with tags stripped. That is a downstream dependency we do not have, and it is outside the writing scope.
- I did not find a test directory in the repository. Its "quality checklist" is a list of instructions the model is asked to follow, with nothing that checks the output.

## Red flags

None seen in the files read. The extended mode's "no web search" rule is a boundary, not a red flag. No network calls in the two scripts I read.

## Read

- SKILL.md (full, 144 lines)
- references/quality-checklist.md (full)
- references/paper-type-rubric.md (full)
- scripts/extract_pdf_meta.py (full)

Not opened: README.md, output-schema.md, presentation-schema.md, presentation-style-guide.md, pptx-handoff.md, scripts/extract_pdf_figures.py.

Verdict: medium
