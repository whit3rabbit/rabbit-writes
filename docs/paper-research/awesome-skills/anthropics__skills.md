# anthropics/skills

URL: https://github.com/anthropics/skills
Commit: c82f95b
License: none at the repository root. `skills/pdf/LICENSE.txt` and `skills/discernment-nudge/LICENSE.txt` are Apache 2.0 and "complete terms in LICENSE.txt". The other skills carry their own license files, which I did not check.
Category: PDF / OCR / Document Parsing

## What it is

Anthropic's public collection of skills for documents, design, and tooling: pdf, docx, pptx, xlsx, doc-coauthoring, skill-creator, and others. Most of it is outside our scope (slides, spreadsheets, generative art, Slack GIFs). For papers the useful parts are the PDF guide, the co-authoring workflow, and one short skill that asks a follow-up question after a substantive answer.

## Worth borrowing

- Ask two or three follow-up questions after a substantive draft, each tied to a number, step, or assumption in the draft. The skill sets this cap, allows it once per conversation, and turns it off when the user asked for a quick answer, asked for a check, or supplied the material. Our `rabbit-papers` draft mode ends with open items, but it does not ask the author questions tied to specific claims. Source: `skills/discernment-nudge/SKILL.md`, "Writing the prompts" and "Output format".
- Predict five to ten questions a reader would ask, then have a fresh sub-agent answer them from the document alone. Mark each answer right or wrong against what the author meant. Our `rabbit-papers` review mode gives a fresh agent the manuscript and a checklist, but it does not test comprehension. Source: `skills/doc-coauthoring/SKILL.md`, Stage 3, Steps 1 and 2.
- Ask the fresh reader what the document assumes it already knows. This catches undefined terms and missing context in an abstract or README. Source: `skills/doc-coauthoring/SKILL.md`, Stage 3, Step 3.

## Anti-slop we are missing

Nothing new. The closing question list in `discernment-nudge` is close to our item 1 (chatbot artifacts), but it does not use the phrases that item 1's regex looks for, so the regex would miss it.

## Scripts and resources

- `skills/pdf/scripts/extract_form_structure.py` and `check_bounding_boxes.py`: form filling and field overlap checks. Not relevant to papers.
- `skills/pdf/SKILL.md` names pdfplumber and pypdf for text and table extraction, with an OCR step through pytesseract for scanned pages. Our `rabbit-reads` already handles PDFs, so compare its extraction with this before adding anything.

## Leave behind

- The `pdf` guide is a generic tutorial on merge, split, and watermark. Nothing in it is about paper structure.
- `doc-coauthoring` assumes a stage-one interview of the user before any drafting. That suits a team proposal, not a single-author paper with a draft already written.
- The reader-testing step tells the agent to "announce" each stage to the user. That is more ceremony than a paper needs.
- Most of the repository (slides, spreadsheets, art, GIFs) has nothing to do with our plugin.

## Red flags

None seen in the files I read. The pdf scripts and the discernment-nudge instructions do not fetch or run anything from outside the skill.

## Read

- `skills/discernment-nudge/SKILL.md` (full)
- `skills/doc-coauthoring/SKILL.md` (outline, and Stage 3 in full)
- `skills/pdf/SKILL.md` (first 150 lines, and the OCR lines)
- `skills/pdf/scripts/` (listing only)
- `skills/academy-guide/SKILL.md` (front matter) and `skills/academy-guide/LICENSE.txt` (first lines)
- Front matter of every other skill. I did not open docx, pptx, xlsx, webapp-testing, mcp-builder, or skill-creator.

Verdict: low
