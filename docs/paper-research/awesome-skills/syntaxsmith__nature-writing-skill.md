# syntaxsmith/nature-writing-skill

URL: https://github.com/syntaxsmith/nature-writing-skill
Commit: c1a8716
License: none (no license file)
Category: Academic Writing & Drafting

## What it is

A large Chinese-language skill for writing AI and machine-learning papers for Nature-family journals. It has a thin index (`SKILL.md`), fifteen reference files on story, abstract, introduction, results, and reviewer modeling, a companion figure skill, and extracts of verbatim sentences from 44 open-access papers. The English craft rules and examples carry over. The routing tables and most prose are in Chinese.

## Worth borrowing

- A five-pass referee protocol, with one hat per pass. The passes are an editor scan, a domain reviewer, a statistics reviewer, a reproducibility reviewer, and a sentence-by-sentence skeptic. Each sentence gets one of four marks: SNEER (a reviewer would scoff), NOD (a reviewer would agree), ASK (a margin question), or CUT (serves no claim). Our `rabbit-papers` review mode runs one fresh subagent with one checklist. Splitting it by hat would catch more, and the SNEER and CUT marks give a concrete output format. Source: `references/09-reviewer-protocol.md`, section 11.1.
- A claim-to-evidence pairing list. Certain words promise evidence the paper must show: "clinical-grade" needs an external cohort, "democratizes" needs open code or weights, "interpretable" needs more than a saliency map, "universal" needs more than a few datasets. A reviewer checks these first. Our `rabbit-papers` checker flags claim words as P2 questions but does not pair them with evidence. Source: `references/09-reviewer-protocol.md`, "SNEER common sources," and `references/13-antipatterns.md`, items 14 to 20.
- A caption rule that the spread and the number of runs must appear in the caption, plus the convention for box plots and the correction for multiple comparisons. Our `figures-tables.md` says to show the spread or interval and to say which it is, which covers most of this. The multiple-comparison correction is missing from our text. Source: `figure-references/05-stats-in-figure.md`, sections 6.2 to 6.4.
- The "invisible answer" test per paragraph: write the one claim the paragraph should make the reader believe, and if it cannot be written, the paragraph has no job. Our reverse-outline step already does this, so it is a confirmation. Source: `references/09-reviewer-protocol.md`, section 11.3.

## Anti-slop we are missing

- Overclaim words with no evidence word nearby. A regex could list "democratiz", "clinical-grade", "universal", and "interpretable" and check the manuscript for a code availability statement, an external validation phrase, or a count of datasets. Example, made up for this note: "We democratize access to the model." with no code availability section. This is a script-plus-model check, not a pattern. Source: `references/13-antipatterns.md`, items 17 and 19, and `references/10-voice.md`.
- A title or abstract that claims a law from one or two model families. Example: "a scaling law for X" with evidence from one family at one time point. The check is hard for a script, but a model reading the results section can compare the claim against the setup. Source: `references/13-antipatterns.md`, item 22 ("law-title without law evidence").
- "To the best of our knowledge" used more than once. Our `references/forms/research-paper.md` names it as a tell, but nothing counts it per document, so a count is a cheap addition. Source: `references/13-antipatterns.md`, item 8.

## Scripts and resources

- `figure-references/08-antipatterns.md`: nineteen arXiv-to-Nature symptoms with fixes. Only the figure-level ones matter to us, such as default colormaps, raster files for submission, and screenshots. Worth opening again for the list, not the values.
- `extracts/*.md`: verbatim sentences from 44 papers. Not for copying. Useful only as a reminder that the claims in a paper need checking, not as a source.

## Leave behind

- The figure and size numbers (column widths, point sizes, file-size limits) are tied to one journal family and a date. The repo itself says to check the venue's current guidelines, which is the right rule and the reason not to adopt the numbers.
- The "Taste" material (choosing what goes in Figure 1, the "paves the way" closer) is opinion from one author's reading of 44 papers. It is not evidence about what reviewers do.
- The verbatim extracts reproduce sentences from other people's papers, with no license on the repo. We should not copy any of them.
- The negative-space section tells authors to drop "remarkably" and "dramatically" when a number already carries the result. That is a preference, and our `tier3` list already scores "remarkable" and "remarkably" at density.
- `SKILL.md` says it avoids 必须 ("must"), yet `figure-references/05-stats-in-figure.md` uses it in its caption rules. Minor, but the repo does not follow its own style rule.

## Red flags

None seen. The skill has no text addressed to an AI reader beyond its own workflow. It makes no network calls in the files I read. The figure skill cites a web guide and a PDF from a publisher as "verified," which I did not check, so I carry none of its numbers into our repo.

## Read

- SKILL.md (full)
- _framework.md (full)
- references/08-sentence-taste.md (full)
- references/09-reviewer-protocol.md (full)
- references/13-antipatterns.md (full)
- FIGURE-SKILL.md (full)
- figure-references/05-stats-in-figure.md (full)
- figure-references/08-antipatterns.md (full)

Verdict: medium
