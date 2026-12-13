# Orchestra-Research/AI-Research-SKILLs

URL: https://github.com/Orchestra-Research/AI-Research-SKILLs
Commit: 773a529
License: MIT
Category: Skill Suites

## What it is

A library of about 98 skills for AI research work, grouped into 23 categories. The paper-writing part is folder 20: `ml-paper-writing` (venue templates for NeurIPS, ICML, ICLR, ACL, AAAI, and COLM, plus writing and citation guides), `systems-paper-writing` (OSDI, NSDI, ASPLOS, SOSP), `academic-plotting`, and conference talks. The writing guidance draws on named researchers' advice. Most of the volume is training, serving, and infrastructure skills outside our scope.

## Worth borrowing

- Missing-alternatives rule for design decisions. For each major design choice, name at least one alternative and why it was rejected. Source: `20-ml-paper-writing/systems-paper-writing/references/writing-patterns.md` (Anti-Pattern 4). Our `rabbit-papers/references/method.md` says to report every choice made, and it does not ask for the rejected alternative. Small addition, and it fits the reviewer's likely question.
- Verifying a citation claim against its abstract. Step 4 of the citation workflow fetches the abstract by DOI and checks the claim phrase is in it. Source: `20-ml-paper-writing/ml-paper-writing/references/citation-workflow.md` (Step 4). As written, a substring match proves very little, and the skill does not say so. Our `--lookup` answers only "does a record exist," and we say that already. Note it, do not copy the check.
- Filler-word list for the clarity layer. The writing guide lists words to delete in most cases: "actually," "basically," "essentially," "quite," "a bit," "very," "really," "fortunately," "unfortunately." Source: `20-ml-paper-writing/ml-paper-writing/references/writing-guide.md` (Words to Eliminate). Checked against our lexicon: "basically," "essentially," "quite," "a bit," "very," "fortunately," and "unfortunately" are absent. "Really" and "actually" are present. Script-detectable. Put these at P2, since "very" is sometimes the right word.
- Precision table. Vague word to specific measure, such as "large" to a parameter count, and "good results" to a named metric. Source: `writing-guide.md` (Steinhardt section). Model-read only. Our `evaluation.md` asks for uncertainty, but nothing says to replace a vague size word with a number.

## Anti-slop we are missing

- Filler adverbs as above. Made-up example: "This is basically the same as the baseline." Script-detectable at P2. Source: `writing-guide.md` (Words to Eliminate). Not in `ours.md`.
- Vague superlative about a result, made-up example: "a large improvement on every benchmark." Model-read, with a number-check hint. Source: `writing-guide.md` (Precision table). Covered in part by our significance-inflation and promotional items, so this is a small gap.

Nothing new in the rest of the writing guide. Its "Avoid vacuous intensifiers" and "Avoid words signaling incremental work" lists overlap our tier lists and novelty inflation.

## Scripts and resources

- `20-ml-paper-writing/ml-paper-writing/references/writing-guide.md`: sentence-level rules and the precision table, one line.
- `20-ml-paper-writing/systems-paper-writing/references/writing-patterns.md`: four anti-patterns for systems papers, one line.
- `20-ml-paper-writing/ml-paper-writing/references/citation-workflow.md`: the five-step citation check and a BibTeX manager, one line. Not read beyond its headings and Step 4.
- Venue LaTeX templates under `templates/`: not needed, our form files cover structure.

## Leave behind

- Hedge removal as a rule. The writing guide says to drop "may" and "can" unless the author is truly uncertain, and it says to delete "significantly." That is the blanket removal that our protected-hedge reasoning rejects. Claim strength must survive compression, and a blanket cut turns a conditional claim into an assertion. Do not copy.
- "Be proactive, deliver a complete first draft." Our `rabbit-papers` draft mode writes one section and stops for the author. That is the safer default.
- Step 4 as a verification step. A substring match against an abstract is not verification, and the skill presents it as one.
- Venue template bundles and PDFs. Heavy, and they carry their own licenses.

## Red flags

- Unsourced or weakly sourced number. The skill says AI-generated citations have a "~40% error rate" in the main SKILL.md and in `citation-workflow.md`. The only source I found is a vendor blog post listed in `references/sources.md`. I did not check the blog, so treat the figure as unverified. Do not repeat it in our docs without a primary source.
- Marketing framing in the SKILL: "the most comprehensive open-source skills library" in the README. A claim we cannot check, and not a safety issue.
- The SKILL recommends installing a search service (Exa MCP) for paper search. That is a third-party dependency, not an injection.

## Read

- README.md (first 30 lines)
- 20-ml-paper-writing/ml-paper-writing/SKILL.md (front matter, first 60 lines, and lines 410 to 430 on word choice)
- 20-ml-paper-writing/ml-paper-writing/references/writing-guide.md (headings, lines 264 to 335 for word choice and filler words)
- 20-ml-paper-writing/ml-paper-writing/references/citation-workflow.md (headings, Step 4)
- 20-ml-paper-writing/systems-paper-writing/references/writing-patterns.md (lines 218 to 260, anti-patterns)
- 20-ml-paper-writing/ml-paper-writing/references/sources.md (search hit for the 40 percent figure only)

Not read: the reviewer guidelines, the checklists, the other categories, the templates, and the 22-agent-native folder.

Verdict: low
