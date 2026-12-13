# aipoch/medical-research-skills

URL: https://github.com/aipoch/medical-research-skills
Commit: e12621d6
License: MIT
Category: Discipline-Specific Packs

## What it is

A large collection of medical research skills: 605 SKILL.md files under `scientific-skills/` in five categories (Academic Writing, Data Analysis, Evidence Insight, Protocol Design, Other), a second curated index under `awesome-med-research-skills/`, and a `skill-auditor` that scores skill output. Most skill descriptions use one shared template. The writing-related ones are generators for abstracts, limitations, results, methods, figure legends, and rebuttals, plus a blind-review sanitizer.

## Worth borrowing

- Self-citation flagging without replacement. The sanitizer has a `--highlight-self-cites` mode that marks self-citations and does not rewrite them. Our `rabbit-papers` cs-ml pack tells the author to cite their own work in the third person under double-blind review, but no checker looks for it. A flag-only check for "our previous work" phrasing is a small, real addition. Source: `scientific-skills/Academic Writing/blind-review-sanitizer/scripts/main.py`, `SELF_CITATION_PATTERNS` and the `highlight_self_cites` option.
- Anonymity scan on acknowledgments, funding, and contact details. The same script looks for acknowledgment and funding headings, emails, and phone numbers. Our `cs-ml.md` already names acknowledgments, links, and file metadata as things the checker misses, so this confirms a gap but the regexes are not worth copying. Source: same file, `ACKNOWLEDGMENT_TITLES` and `EMAIL_PATTERN`.
- Reference-grade audit rubric for generated academic text. `skill-auditor/references/specialized_evaluation_academic_writing.md` scores terminology, logic, design understanding, and tone, and it penalizes association stated as causation. Our `review.md` already checks association against cause through the strength ladder in `argument.md`, so the rubric adds nothing new except a numeric score we deliberately do not use.

## Anti-slop we are missing

Nothing new. The generated text in this pack is template prose. The "limitations" tool asks for "balanced tone (honest but not self-defeating)", which is a request to soften the limitations section. Our guardrail 3 says limitations stay. Our `patterns.md` already covers the vocabulary these templates use.

## Scripts and resources

- `scientific-skills/Academic Writing/blind-review-sanitizer/scripts/main.py`: the self-citation patterns are the only part worth reading again. The institution rule is a defect (see Leave behind).

## Leave behind

- The sanitizer's institution rule destroys prose. The pattern is `\b[A-Z][A-Za-z\s]*{keyword}[A-Za-z\s]*\b` compiled with `re.IGNORECASE`, so `[A-Z]` matches any letter and the character class spans whole words across spaces and line breaks. I ran the same regex in isolation on three made-up sentences, not the script itself. "Results from the school board trial were mixed, so we ran a second cohort." became "[INSTITUTION], so we ran a second cohort." "Our lab results agree with prior work on sleep and mood in adults." became "[INSTITUTION]." Any manuscript that uses the words School, Lab, Center, or Department in ordinary prose gets corrupted. Do not use it as a reference for anonymization.
- Shared boilerplate. Hundreds of SKILL.md files use one description template ("Use X for academic writing workflows that need structured execution, explicit assumptions, and clear output boundaries") and one validation command (`python -m py_compile scripts/main.py`). That validates syntax, not behavior.
- Self-declared risk tables (for example, "Instruction Tampering: Low") with no evidence behind them.
- A `node_modules` directory is committed under `scientific-skills/Other/html-to-pdf/`. Vendored dependencies in a skill pack are unreviewed code.

## Red flags

- 152 of the 696 Python files call `subprocess`, `os.system`, or a network library. 142 of them sit under `scientific-skills/`. I did not review them.
- The `node_modules` directory above is vendored third-party code inside a skill. Nobody here has read it.
- No injection text aimed at an AI reader found by the scan. The two hits were in a vendored `socks` README.

## Read

- `scientific-skills/Academic Writing/blind-review-sanitizer/SKILL.md` (first 3,500 characters)
- `scientific-skills/Academic Writing/blind-review-sanitizer/scripts/main.py` (first 2,500 characters, plus the `_remove_institutions` and `_remove_author_names` functions)
- `scientific-skills/Academic Writing/study-limitations-drafter/SKILL.md` (first 2,800 characters)
- `skill-auditor/references/specialized_evaluation_academic_writing.md` (first 2,800 characters)

Not opened: the other 600-plus skills, the `awesome-med-research-skills/` index, `scripts/`, `tests/`, `skill-auditor/SKILL.md`.

Verdict: low
