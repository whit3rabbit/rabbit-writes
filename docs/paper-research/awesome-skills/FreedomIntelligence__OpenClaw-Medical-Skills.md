# FreedomIntelligence/OpenClaw-Medical-Skills

URL: https://github.com/FreedomIntelligence/OpenClaw-Medical-Skills
Commit: b1f9b6e
License: none (no LICENSE file in the repository)
Category: Discipline-Specific Packs

## What it is

An 869-directory collection of agent skills, mostly bioinformatics recipes (`bio-*`) and clinical or drug-discovery agents, plus a small set of writing skills (`scientific-writing`, `scientific-manuscript`, `peer-review`, `citation-management`, `literature-review`, `writing-skills`). The writing skills are general scientific-writing guides that are not tied to a de-AI method.

## Worth borrowing

- An abbreviation budget. Only abbreviate terms used three or four times or more, and cap new abbreviations at three or four per paper. Why it helps us: our abstract form says to define abbreviations, but it sets no count. Source: `skills/scientific-writing/references/writing_principles.md` (section 5, abbreviation abuse).
- A nominalization table. "Give consideration to" becomes "consider", "conduct an investigation" becomes "investigate", "achieve a reduction" becomes "reduce". Our clarity phrases include "make a decision" but not the rest of this set. Source: `skills/scientific-writing/references/writing_principles.md` (Nominalization).
- Observation versus interpretation as a separate check. The file pairs a measured change with the sentence that interprets it and asks the writer to keep them apart. Our rabbit-papers results section says the same thing in prose, but there is no check. Source: `skills/scientific-writing/references/writing_principles.md` (Accuracy, "Distinguish observations from interpretations").
- Parallel structure in lists of aims. The file gives a broken three-item aims sentence and its fix. This is a model-judged check. Source: same file, Logical Organization.

## Anti-slop we are missing

- Verb-phrase nominalization ("perform an analysis" for "analyze"). A script can match a list of these phrase shapes. Example I made up: "We performed an assessment of the cohort." Source: `skills/scientific-writing/references/writing_principles.md` (Nominalization and the wordy-phrase tables).
- Ambiguous pronouns across two groups. Example I made up: "Group A received the drug and Group B received placebo. They improved." Needs a model to read the referent. Source: `skills/scientific-writing/references/writing_principles.md` (Common Clarity Problems).
- Anthropomorphic subjects for data. Example I made up: "Table 1 tells us the cohort was balanced." A small phrase list catches "tells us" and "wants to". Source: `skills/scientific-writing/references/writing_principles.md` (Anthropomorphism).

## Scripts and resources

- `scripts/validate_skill.py` at the repository root. Not opened, so I cannot say what it checks.
- `skills/scientific-writing/references/writing_principles.md`: the most reusable file in the batch, mostly as a list of tables. Read the Nominalization and Accuracy sections.

## Leave behind

- Journal limits and reference styles are stated from memory. The `scientific-manuscript` file gives a Blood word limit of 4000 and a Nature limit of about 3000, with no source. Our guardrail 5 says venue rules come from the venue's current guide, not from memory.
- The Nature reference example uses author-year formatting. I believe Nature uses numbered superscript references, so check it against the venue before trusting that file.
- `scientific-writing/SKILL.md` makes AI-generated figures mandatory ("every scientific paper MUST include at least 1-2 AI-generated figures"). That conflicts with our figures reference, which says a placeholder never carries curves or numbers, because a made-up plot gets mistaken for a real one.
- `writing_principles.md` gives "Flesch 60 to 70 is acceptable for scientific papers" with no source.
- The abbreviation and parallelism rules conflict with some venues. The file itself says venue style wins, so these are defaults, not rules.

## Red flags

- `skills/scientific-manuscript/SKILL.md` opens with a proprietary copyright notice ("unauthorized copying ... is strictly prohibited"), a "Proprietary" license line, and an author-signature comment at the end. The repository has no license file. This is a licensing conflict, not an injection. We should not copy text from this skill or from anything else in the repository.
- `skills/scientific-writing/SKILL.md` directs the agent to run `scripts/generate_schematic.py` as a default step, and the text says an external image model does the drawing. The script itself is not opened, so I cannot confirm the network behavior. It is documented, not hidden.
- Nothing I read asks the agent to act on content outside its task.

## Read

- `skills/scientific-writing/references/writing_principles.md` (full)
- `skills/scientific-writing/SKILL.md` (first 150 of 483 lines)
- `skills/scientific-manuscript/SKILL.md` (full)
- `skills/peer-review/SKILL.md` (first 120 of 565 lines)
- Directory listing of `skills/` and a count of skills per writing directory

I did not open `citation-management`, `literature-review`, `writing-skills`, or `paper-2-web`. A regex scan for de-AI terms (delve, slop, humanize, em dash, hedge) over the writing directories matched six lines, all in `writing_principles.md`, and I did not check each match beyond the hedging section. I saw no AI-tell word list in the writing skills I read.

Verdict: low
