# claesbackman/AI-research-feedback

URL: https://github.com/claesbackman/AI-research-feedback
Commit: 429e9f2
License: MIT (LICENSE file, 2026 claesbackman, per the batch list)
Category: Peer Review & Response

## What it is

A set of about a dozen Claude Code skills for economics and social-science papers. Review skills read a LaTeX paper and write a referee report, with a seven-agent full review, a three-agent mechanical check, a light review, a grant review, and a code-to-paper check. Other skills turn a paper into a policy brief, a website, or slides, and one builds a voice file from the author's own papers. The review skills are set so that only a user's slash command can start them.

## Worth borrowing

- A verification pass that can drop findings. `Skills/review-paper/SKILL.md`, Phase 3, takes every critical and major finding and gives each one a verdict: keep, downgrade, drop, or merge. A finding that cannot be confirmed in the paper is dropped by default. Our `review.md` has severity and status, but no pass that re-opens the paper and tests each finding. This is the most useful idea in the repo for our review mode. The verdict table is short enough to add as a step.
- Quoted text must exist in the source. `Skills/review-paper-checks/SKILL.md` requires every issue to quote an exact string from the file, with file and section named. The verifier then checks that the quote is in the live text. Our `review.md` asks for "a short quoted line," but nothing checks the quote. A script that searches each quoted line in the manuscript would turn a style rule into a test.
- Severity rules tied to a desk rejection. The review skill reserves CRITICAL for problems that could cause a desk rejection and downgrades findings whose tag overstates them. Our "sinks, weakens, polish" scale is similar, but it has no rule for when a finding may be called fatal.
- Contribution questions in plain form. The review skill asks whether the question survives without its setting, whether the result is a new fact or a portable explanation, and whether it changes a calculation, a contradiction, or the literature. These are sharper than our `argument.md` checks. The questions come from an essay by another author, credited in the skill. Use the ideas, not the wording.
- Sample labels for voice building. `Skills/voice-builder/SKILL.md`, Phase 1, asks for each sample's authorship, its AI-assistance status, its weight (full, reduced, or exclude), and any sections a co-author wrote. Our `voice-setup` detects contamination only through P0 fingerprints. A sample edited with AI and free of tells passes. Recording the self-reported label per sample closes that gap.

## Anti-slop we are missing

Nothing new in the vocabulary sense. The repo has no word lists. The closest item is the voice builder's rule that absence is weak evidence and only the user can ban a word, which may already be in our thesaurus work. I did not check.

## Scripts and resources

- `maintenance/check.py`: repo consistency checks for skill folders, frontmatter, README lists, and citation metadata. Not opened beyond the docstring. Useful only as a model for our own `validate.py`.
- `Skills/review-paper/SKILL.md`, Phase 3: the verification prompt. Worth reopening.
- `Skills/review-paper-checks/SKILL.md`: the precision guard and the scope guard. Worth reopening.
- `Skills/pdf-to-markdown/SKILL.md`: notes that plain extraction can interleave two-column text and table cells. Our `SOURCING.md` records a related interleaving problem with PDF table cells.

## Leave behind

- Seven agents with a reference to a "top-five" journal standard. The output is heavy and tuned to economics. Our plugin is not tied to one field.
- The mechanical check is a good idea, but agents 1 to 3 of `review-paper` overlap its three checks. The duplication costs tokens.
- The paper-website skill ships a template with a sample author ("Jane Doe") and a link to the repo. Only the layout is worth keeping.
- The install one-liner clones to a fixed `/tmp/airf` path and deletes it with `rm -rf`. Harmless here, but a fixed temp path is the pattern we avoid.

## Red flags

- The one-line installer copies every skill into `~/.claude/skills`, which puts all of them in every project. Review the folder before running it.
- `review-paper-checks` lists Bash, Edit, and Write in its `allowed-tools`, and the review skills read untrusted papers. A paper with hidden text aimed at an AI reader could steer them. The skills do not say how that is handled. Our `rabbit-papers` guardrail 4 treats the manuscript as data, and this repo does not state a rule like it.
- No injected instructions, telemetry, or fabricated claims seen in the files I read. The review-paper footer asks for a citation to the author, which is normal attribution.

## Read

- README.md (first 60 lines)
- Skills/review-paper/SKILL.md (headings, Agent 7 section, Phase 3 verification prompt)
- Skills/review-paper-checks/SKILL.md (first 45 lines)
- Skills/voice-builder/SKILL.md (first 60 lines)
- maintenance/check.py (docstring only)
- A search of all skill files for network commands and bulk deletes

Not read: review-paper-light, review-grant, review-paper-code, review-pap, paper-version, paper-website, explorable-deck, explorable-beamer, and explain-diff. Their scripts were not opened.

Verdict: medium
