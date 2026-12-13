# wen-chen/dr-cook

URL: https://github.com/wen-chen/dr-cook
Commit: 6d757c6
License: MIT (LICENSE file, Copyright 2026)
Category: Discipline-Specific Packs

## What it is

A research suite of 20 modules behind one router (`SKILL.md`): paper writing, grant writing, rebuttal and cover letters, English and Chinese polishing, a paper reviewer with a self-review mode, citation checking, literature review, and bioinformatics and visualization. The writing modules are the relevant part. Each module has a SKILL.md, a references folder, and a test file.

## Worth borrowing

- A three-way rebuttal triage. Each reviewer comment is marked fully accepted, partly accepted, or respectfully rebutted, and each class has its own opener. Rebuttals never open with "No." Why it helps us: `rabbit-papers` says rebuttal letters are not covered yet, and this gives the deferred mode a concrete structure. Source: `modules/writing/rebuttal-writer/references/tone-calibration.md` (Respectful-assertive and Respectful tiers).
- Phrases that imply failure in a rebuttal: "we tried to," "we attempted to," "we hoped to." Replace with the action taken. Why: a short list we can check mechanically. Source: same file, "Phrase-Level Language Rules".
- A rejection-appeal layout. Open with a formal request, state the contribution in two sentences, and give each fatal concern its own labeled subsection that leads with the strongest counter-evidence. Source: same file, "Measured-assertive".
- Replicate type as its own self-review check. The checklist flags a t-test run on three technical replicates that is then described as biological replication. Why: our evaluation reference asks for the number of runs but not which kind. Source: `modules/review/paper-reviewer/references/self-review-checklist.md` (Dimension 3).
- A sentence-start check. Two or more consecutive sentences that begin with "The" get rewritten. Why: this is script-detectable and not in our catalog. Source: `modules/language/english-polisher/references/academic-style-guide.md` (Sentence Structure).

## Anti-slop we are missing

- Runs of "The"-initial sentences. Example I made up: "The model was trained on 2,000 slides. The labels came from two pathologists. The split was done by patient." A script can count consecutive sentences that start with "The". Source: `academic-style-guide.md` (Sentence Structure). This is a rhythm tell, a narrower one than our uniformity check.
- Rebuttal boilerplate. "Obviously," "clearly," "of course," and "as is well known" in a response letter. These sit close to our confidence-calibration item (27), and the rebuttal context is where they cost the most. Source: `tone-calibration.md`, Phrase-Level Language Rules.

## Scripts and resources

- `modules/writing/rebuttal-writer/references/tone-calibration.md`: the triage and opener rules. Read it before writing any response letter.
- `modules/review/paper-reviewer/references/self-review-checklist.md`: six dimensions with red-flag lists. Dimension 3 (statistics) and Dimension 6 (references) are the most usable.
- `modules/language/english-polisher/references/academic-style-guide.md`: grammar and word choice rules, plus a 35-word sentence ceiling.

## Leave behind

- The two files disagree on sentence length. `english-polisher` sets a 35-word ceiling, and the self-review checklist flags sentences over "~40 words." A repository that cannot agree with itself on a threshold should not be copied for thresholds.
- Several numbers have no source: a self-citation ratio under 20 percent, "one em-dash pair per paragraph," and a 6 to 8 point minimum font.
- The Oxford comma is stated as "required." Our engine treats it as an advisory that no regex can settle, and the venue may differ.
- The module names are a router with a command menu, and most of the routing is about the agent's own dispatch. We would not copy that structure.
- Grant and budget modules are out of scope for `rabbit-papers`.
- The Chinese-language sections (tone for Chinese, term mapping) only apply to Chinese output. Nothing in them carries over to English prose.

## Red flags

None seen in the files I read. The modules write results to a shared `context_output` field, which is an internal design choice and not an injection. I did not read the literature-downloader module, which handles paper retrieval and may make network calls, so I cannot say what it does.

## Read

- `SKILL.md` (first 30 of 97 lines)
- `modules/language/english-polisher/SKILL.md` (full)
- `modules/language/english-polisher/references/academic-style-guide.md` (full)
- `modules/writing/rebuttal-writer/references/tone-calibration.md` (full)
- `modules/review/paper-reviewer/references/self-review-checklist.md` (full)
- Directory listing of `modules/`, `tests/`, and `shared/`

Verdict: medium
