# richard-kim-79/archora-skills

URL: https://github.com/richard-kim-79/archora-skills
Commit: 8743cc5
License: MIT in the README and each SKILL.md frontmatter, but no LICENSE file in the repo
Category: Peer Review & Response

## What it is

Nine short Agent Skills for a research pipeline: notes to wiki, hypotheses, experiment design, IMRaD draft, figures, statistics check, counterargument, simulated peer review, and synthesis. It is a thin front end for a hosted platform (Archora). I read the README and five of the nine skills: `peer-review`, `counterargument`, `validation`, `draft`, and `stats`. The `hypothesis`, `figure`, `synthesis`, and `wiki-sync` skills were not read.

## Worth borrowing

- Score calibration for simulated reviews. A paper with no original data is capped at 5 to 7. Reviewers are expected to disagree by a spread of about 2 points. A minor comment must not hide a major concern. A devil's advocate must find real weaknesses and not argue for sport. Our `rabbit-papers` review pass gives no score, so the caps do not apply to us. The rule that minor points must be minor is worth keeping in the `review.md` severity table. Source: `skills/peer-review/SKILL.md`, guidelines.
- A stats check with a named list of fallacy types and a severity per type. Our catalog has no per-claim statistical check. The list (p-hacking, causal language on correlational data, small sample for the claimed effect, multiple comparisons with no correction, effect size missing) is a checklist a model can run on a results section. Source: `skills/stats/SKILL.md`, fallacy table.
- An explicit "no issues found" branch that says why, instead of inventing findings for theoretical content. This matches our guardrail 1 and our rule that findings need a quote. Source: `skills/stats/SKILL.md`, "When content has no statistics."

## Anti-slop we are missing

Nothing new. The repo has no pattern list and no prose rules. Its draft checklist asks for a limitations section that is "honest, not defensive," which `forms/research-paper.md` already says in other words.

## Scripts and resources

- None. Every skill is prompt text with a markdown output template.

## Leave behind

- The draft skill tells the model to write projected results ("Based on the experimental design, we expect...") and mark them with a warning. That directly breaks our guardrail 1. A projected result in a Results section is an invented result with a label on it. Do not copy this behavior. Our `[MISSING: ...]` marker is the right form.
- The counterargument example invents a sample size and an effect size with power numbers. The numbers are illustrative and not tied to any source. Do not reuse them as examples.
- The stats skill allows a finding to be "requiring attention" with no quote or location. Our findings need a location and a quote.
- No LICENSE file. The MIT claim in the README and frontmatter is a statement, not a grant from a file. Do not copy text.
- The README is mostly platform promotion for Archora.

## Red flags

None seen in the files read. The README asks the reader to run `npx skills add` against the repo, which is a normal install path for this format but still runs remote code. Not read: the four skills listed above.

## Read

- README.md (full)
- skills/peer-review/SKILL.md (full)
- skills/counterargument/SKILL.md (full)
- skills/validation/SKILL.md (full)
- skills/draft/SKILL.md (full)
- skills/stats/SKILL.md (full)

Verdict: low
