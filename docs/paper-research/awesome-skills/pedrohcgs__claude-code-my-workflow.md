# pedrohcgs/claude-code-my-workflow

URL: https://github.com/pedrohcgs/claude-code-my-workflow
Commit: fe70774
License: MIT
Category: Academic Writing & Drafting

## What it is

A Claude Code project template for empirical economics: Beamer and Quarto slides, R and Stata code, and about 50 skills and 37 rules under `.claude/`. The writing parts are `/humanize` (detect-only AI-tell audit), `/verify-claims` (fresh-context fact check), `/validate-bib`, `/vaccinate` (qualifying a checker against seeded defects), `/voice-profile`, and the rule `writing-with-ai.md`. I read the writing rules and those five skills. I did not read the README or `CLAUDE.md`.

## Worth borrowing

- Qualify a checker before trusting it. `/vaccinate` plants one known defect per run into a copy of a real artifact, keeps a clean control, and reports recall, false-positive rate, and a baseline. Their point: a check that never fails looks the same as one that cannot. Our `scripts/test_validate_checks.py` does this for `validate.py`. The baseline column is the part we lack. For the model-judged paths in `rabbit-rewrites` and `rabbit-reads`, we should ask whether a grep or a diff catches the same seeds. Source: `.claude/skills/vaccinate/SKILL.md`.
- Vaccinate's rules for the test itself. Verify each seed violates something, since a seed the artifact already permits creates no defect. Run each seed in a fresh context. Use at least two replicates per class. Fix the tolerance before the comparison, never after. Source: `.claude/skills/vaccinate/SKILL.md`, "Protocol" and "Anti-patterns".
- Three verdicts for a citation, not two. `/verify-claims` separates a fabricated reference (fail closed), a claim the source contradicts (fail closed), and a source that cannot be reached (warn, do not gate). It also has an `EXPLAINED` tier for a numeric mismatch the author justifies with a named alternative. Our `rabbit-papers` `lookup.py` reports existence only. Source: `.claude/skills/verify-claims/SKILL.md`, Phase 4.
- Claim and citation pairs. For each cited claim, record what the draft attributes to which work, then check that the source supports that attribution. `lookup.py` cannot do this, but a fresh-context verifier can. Source: `.claude/skills/verify-claims/SKILL.md`, Phase 1.
- Readability and provenance are two problems. The rule separates prose that reads poorly (fix by editing) from prose that reads as machine text to a detector (no edit fixes it). Our README should say which problem the engine addresses. Source: `.claude/rules/writing-with-ai.md`, top table.

## Anti-slop we are missing

- A window-level paragraph shape check. Three consecutive paragraphs each follow topic, three examples, summary. A per-paragraph check misses this. Script can count sentence openers and list counts per paragraph over a sliding window. I found no window rule in `stylometry.py` or `patterns.md`. Source: `.claude/skills/humanize/SKILL.md`, category 4.
- Formulaic section openers. "This section does X" at the start of every section. Script can count the opener across sections. Check first whether `patterns.md` already covers it. Source: `.claude/skills/humanize/SKILL.md`, category 8.
- Hyphenation excess. Three or more compound modifiers in one paragraph ("data-driven", "well-established"). Script can count against a list. Low value. Source: `.claude/skills/humanize/SKILL.md`, category 9.

## Scripts and resources

- `.claude/skills/vaccinate/references/defect-library.md`: not opened, but the class list is the part to read. It is named in the SKILL.md.
- `.claude/skills/voice-profile/SKILL.md`: the one-subagent-per-document pattern with a fixed six-heading note schema. Our `voice-setup` may already do this. Compare before copying.

## Leave behind

- The "measured finding" behind `writing-with-ai.md` is one anecdote. An article was polished, then scored 100% AI-written by Pangram. The repo gives no score history, tool version, sample size, or repeat run. It is presented as a measurement. It is a hypothesis. The rule then generalizes it to "a model cannot make its own output stop reading as model output" and "the only thing that changes the underlying statistics is a human writing the sentences." Both claims go beyond the evidence shown. Do not cite them in our docs.
- `/humanize` severity thresholds (more than 8 HIGH findings per 1,000 words means "AI-drafted") have no stated basis or calibration. Treat them as the author's guess.
- `/humanize` has no rewrite mode, and it reads `voice-profile.md`. That design is sound for us. Our engine has a mechanical fixer and a model rewrite path. The repo's argument goes against the model path. Our `PROOF.md` should answer it with measurements, not with the anecdote.
- The `/humanize` categories overlap with our `patterns.md` in most places (transitions, lexicon, hedge stacks, promotional framing). I did not check every category against our lexicon.
- `/voice-profile` says a trait belongs in the profile only if it appears across most of the corpus, with counts. I searched `voice-setup/SKILL.md` for "most of the corpus" and "appears in" and found neither. If our profile builder does not use a frequency threshold, it should.

## Red flags

None in the files I read. The skills run detect-only and say so. The `paulgp/econ-ai-detector` link is a public repo the author names for measurement. I did not follow it. I did not open the scripts, the hooks, or the CI files, so I cannot speak to network calls or telemetry in those.

## Read

- .claude/rules/writing-with-ai.md
- .claude/skills/humanize/SKILL.md
- .claude/skills/vaccinate/SKILL.md
- .claude/skills/verify-claims/SKILL.md
- .claude/skills/validate-bib/SKILL.md
- .claude/skills/voice-profile/SKILL.md

Verdict: medium
