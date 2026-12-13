# stephenturner/skill-deslop

URL: https://github.com/stephenturner/skill-deslop
Commit: a906154
License: MIT per the batch list. `references/tropes.md` says it is adapted from tropes.fyi, and the README credits stop-slop by Hardik Pandya. Neither source license is in the repo, so the MIT grant does not clearly cover that text.
Category: Writing Quality & De-AI

## What it is
A "deslop" skill: one SKILL.md with ten core rules, quick checks, and a 1 to 10 rubric per dimension (revise below 35 of 50), plus four reference files (phrases, structures, tropes, before/after examples). English only. Examples lean toward scientific and blog prose.

## Worth borrowing
- Ordinal-opener sequences. Three paragraphs or sentences in a row that open "The first X is... The second X is... The third X is..." read as a list dressed as prose. Not in our catalogue. Script-checkable as a run of ordinal openers. Fix is to make it a list or merge the points. Source: `structures.md`, "Listicle in a Trench Coat", and `tropes.md` of the same name.
- Verbatim paragraph duplication. `tropes.md`, "Content Duplication", describes a whole paragraph repeated in a long piece, which happens after a bad merge. Our engine has a trigram-repetition check at P2, which may catch some of this, but I found no duplicate-paragraph check. A normalized-hash check would be exact and cheap. Probably a P0 for a paper, since it reads as a merge error.
- Already covered, skip: dead metaphor and invented concept labels (`craft.md`, `patterns.md`), throat-clearing openers (#21), repeated sentence openers (`patterns.md`, the anaphora entry), and lazy extremes (`patterns.md`, "everyone" and "nobody").

## Anti-slop we are missing
- Ordinal-opener sequences. Made-up example: "The first risk is cost. The second risk is latency. The third risk is drift." Script-checkable. Advisory, not a defect.
- Verbatim paragraph duplication. Made-up example: the same paragraph appears twice in a methods section after a merge. Script-checkable with an exact hash. P0 in a paper, advisory elsewhere.

## Scripts and resources
None. No scripts in the repo.

## Leave behind
- `examples.md` presents "after" rewrites with figures and citations I cannot verify. Examples: "Beaulieu-Jones and Greene re-ran 68 papers... only 40% reproduced" and "A 15-person sync... averages 47 minutes (Atlassian, 2019)". They look made up to illustrate a rewrite. Do not reuse them as sources. They would break our rule against invented numbers.
- The rubric and its 35 of 50 pass mark have no stated basis. Our engine states no score on purpose.
- "Kill all adverbs" (`phrases.md`) is too blunt for academic prose, where "approximately", "only", and "statistically" carry meaning. SKILL.md says domain terms are fine, so the blanket adverb rule contradicts it.
- Provenance is unclear. Two reference files are adapted from sources the repo does not license. Our notes should not treat the phrase lists as MIT-clean.
- Most of its phrase lists already appear in our lexicon or `patterns.md`. I did not count them, but the overlap is large, so the marginal value is low.

## Red flags
- None for injection or network. The fabricated-looking example figures above are the closest thing to a fabricated claim.

## Read
- `SKILL.md`, full.
- `README.md`, full.
- `references/phrases.md`, full.
- `references/structures.md`, full.
- `references/tropes.md`, full.
- `references/examples.md`, full.
- Not read: `.gitignore`. License taken from the batch list.

Verdict: low
