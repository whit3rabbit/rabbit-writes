# bethww/lit-review

URL: https://github.com/bethww/lit-review
Commit: ae3f49f
License: MIT
Category: Academic Writing & Drafting

## What it is

A single Claude skill that walks a user through a literature review in seven gated phases, from a Socratic interview about the research question to a final integrated draft. The README is bilingual (Chinese and English). The skill file itself is English only.

## Worth borrowing

- A hard gate between phases. No searching until the research question is confirmed, and no drafting until the architecture is approved. Our `rabbit-papers` plan mode asks for the author's agreement before prose, but it does not name a gate before the search itself. The useful part is the explicit "do not search until" rule, which stops a review from starting as a literature dump. Source: `lit-review/skill.md`, "Hard Gate."
- A "gap report" for sources that could not be fetched. The skill lists each unreachable paper with its DOI and says where to save the PDF, and it forbids silently dropping a paper. Our `rabbit-reads` and `--lookup` treat unreachable records as unknown, but nothing tells the user which sources were never read. Source: `lit-review/skill.md`, Phase 3.2 and "When Access Fails."
- Name an individual scholar in the text only when that scholar coined a concept that cannot be attributed generically. Otherwise cite in a cluster. This is a citation-style rule that a reviewer will notice. Source: `lit-review/skill.md`, Phase 6, rule 2.

## Anti-slop we are missing

- Sentence-head author attribution, where each sentence opens with a named scholar and a verb of reporting. Example, made up for this note: "Chen (2019) argued that the grid matters." It is scriptable. A regex for `^[A-Z][a-z]+ (et al\. )?\(\d{4}\) (argued|found|showed|demonstrated)` at the start of a line or sentence finds it, and it is common in literature sections. Source: `lit-review/skill.md`, Phase 6, rule 1. Our `vague-attribution` pattern covers the opposite failure, so this is a separate check.
- The "nobody has studied X" gap claim. No check in the repo catches the phrase (a search of `skills/` for "nobody has studied" and similar finds nothing). A regex could flag `(no one|nobody|no study) has (yet )?(studied|examined|addressed)`. `rabbit-papers/references/argument.md` frames gaps as structural or quantitative but does not catch the phrase. The fix this skill gives is the useful part: name the adjacent work and what it left unintegrated. Source: `lit-review/skill.md`, anti-pattern 4.

## Scripts and resources

None. The repo has one markdown file and a README.

## Leave behind

- The journal tier list is hardcoded for urban and China studies, and the tiers themselves are judgment, not evidence. Any list of "must use" journals will age and will not transfer to our academic register.
- The reference to a personal web-access skill and an MCP server that the repo does not ship. A reader cannot run those steps as written.
- The three tiers rank MDPI and SCIRP as "search clues only." That is a field opinion. It belongs in a user's own profile, not in a default rule.
- The "Phase 1 must complete first" and the "seven phases" are ceremony for a single review. Our plan mode already does the job in fewer steps.

## Red flags

None seen. The skill contains no text addressed to an AI reader beyond its own workflow instructions, and it makes no network calls on its own.

## Read

- README.md (full, bilingual)
- lit-review/skill.md (full)

Verdict: low
