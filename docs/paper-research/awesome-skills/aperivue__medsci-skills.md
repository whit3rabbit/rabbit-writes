# aperivue/medsci-skills

URL: https://github.com/aperivue/medsci-skills
Commit: fc74a45
License: MIT (LICENSE file, Copyright 2026 Aperivue)
Category: Discipline-Specific Packs

## What it is

A large pack of medical and radiology research skills, about 1,150 markdown files, covering study design, statistics, imaging ML, reporting checks, and manuscript work. The writing-relevant part is `humanize` (a de-AI pass for manuscripts) and `self-review` (deterministic checks that a senior reviewer would notice). Most of the rest is domain workflow, which we do not need.

## Worth borrowing

- Cleft and antithesis density as a measured tell. The file counts "What matters is X" and "It is X that Y" per 1,000 words, and "rather than" next to "not X but Y", with a raw-count floor so one instance never fires. The fix is the test of deleting the negative half and keeping the contrast only if a fact disappears. Why it helps: our catalog has negation runways and invented contrast pairs, but no cleft measure. Source: `skills/humanize/references/ai_patterns.md` (Pattern 27).
- Italic emphasis density. Count non-allowlisted italic spans per 1,000 body words, leave bold alone so run-in subheadings do not trip it, and allowlist statistical symbols, Latin tags, and gene or species names. Our catalog has bold overuse (item 50) but no italic measure. Source: `skills/humanize/references/ai_patterns.md` (Pattern 25).
- Rebuttal-letter tells. Editing-mechanism narration ("we softened six phrases"), internal draft line numbers that a reviewer cannot see, and tooling leaks ("grep verification returned zero"). `rabbit-papers` says rebuttal letters are not covered yet, so this fills a stated gap. Source: `skills/humanize/references/ai_patterns.md` (Patterns 22 to 24).
- A calibration table that maps evidence strength to hedge strength (strong, moderate, weak, exploratory). Our rabbit-papers strength ladder covers the verb choice, so this is a smaller addition, a hedge-count rule per tier. Source: `skills/humanize/references/ai_patterns.md` (Pattern 17).
- An overlong-sentence ceiling derived from the skill's own rule. Rule 7 gives 25 to 35 words, and the check flags anything over 70, which is twice the top, with the corpus used only to confirm that the ceiling does not condemn good prose. Source: `skills/humanize/scripts/check_sentence_variety.py`.

## Anti-slop we are missing

- Cleft fronting. Example I made up: "What matters here is the sample size." Script can count sentence-initial "What ... is" and "It is ... that" per 1,000 words. Density only, never one instance. Source: `skills/humanize/references/ai_patterns.md` (Pattern 27).
- Italic over-signposting. Example I made up: "The model was trained *on* the cohort, not *within* it." Script can count it, the allowlist is the hard part. Source: `skills/humanize/references/ai_patterns.md` (Pattern 25).
- Section-sign cross-references. Example I made up: "as described in §2.3." A script catches it with a regex. Source: `skills/self-review/scripts/check_classical_style.py` (`SECTION_XREF`), and `skills/humanize/references/ai_patterns.md` (Pattern 19).
- "From X to Y" false ranges. Example I made up: "from improved detection to workflow efficiency." Script can only find the shape, a model has to judge whether the ends sit on a continuum. Source: `skills/humanize/references/ai_patterns.md` (Pattern 12). Not in our catalog headings as far as I can see from `ours.md`.

## Scripts and resources

- `skills/humanize/scripts/check_sentence_variety.py`: SENTENCE_UNIFORM and SENTENCE_OVERLONG, stdlib only, silent under 15 sentences.
- `skills/self-review/scripts/check_classical_style.py`: `SECTION_XREF` regex, and an AI-disclosure check that reads placement from the journal profile. Read only the first 120 lines.
- Referenced but not opened: `check_rhetorical_density.py`, `check_emphasis_density.py`, `check_aphorism_density.py`. Their names appear in `ai_patterns.md`, so I have not verified their contents.

## Leave behind

- Thresholds are weakly grounded. The file says the per-1,000-word em dash limit is inherited and conventional. Cleft and rhythm thresholds come from three demo manuscripts. The aphorism rate comes from eight npj Digital Medicine Perspectives. We would need our own corpus before adopting any number.
- Patterns 1 to 18 are credited to another repository, `matsuikentaro1/humanizer_academic`, which is not in this batch. Do not copy its text without checking that license.
- The word list flags "key" as an adjective and "landscape." Our lexicon already removed "key" because it is a top-200 English word, so the list is not a model for us.
- AI-disclosure placement is a medical journal fact. Our guardrail 5 already says venue rules come from the venue, so there is nothing new here beyond the profile-file shape.
- Domain content (statistics, imaging ML, grant work) is out of scope for `rabbit-writes`.

## Red flags

None seen in the files I read. The humanize skill tells the user to copy text to `/tmp/pre_humanize.md`, which is a habit we should avoid, not an injection. I did not read the other 1,100 files.

## Read

- `skills/humanize/SKILL.md`
- `skills/humanize/references/ai_patterns.md`
- `skills/humanize/scripts/check_sentence_variety.py`
- `skills/self-review/scripts/check_classical_style.py` (first 120 lines)
- Directory listings of `skills/`, `skills/humanize/`, `skills/self-review/`, and the repository root

Verdict: medium
