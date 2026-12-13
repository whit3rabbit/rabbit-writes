# clawbio/clawbio

URL: https://github.com/clawbio/clawbio
Commit: 3e1c87c
License: MIT (LICENSE file, Copyright 2026 Manuel Corpas)
Category: Discipline-Specific Packs

## What it is

A bioinformatics agent suite of roughly 150 skills (genomics, proteomics, clinical variant reports, PRS, single-cell, plus a meta skill for scaffolding new skills). Almost none of it concerns prose. The useful part for us is `lit-synthesizer`, which searches PubMed and bioRxiv and writes a report, and its demo provenance test.

## Worth borrowing

- Field-by-field provenance test for shipped example records. The demo papers were once invented (the test docstring says PMIDs pointed at unrelated papers and DOIs returned 404). Now `test_demo_provenance.py` parses the saved PubMed XML and bioRxiv JSON with the skill's own parsers and asserts every demo field matches, and that every citation edge appears in PubMed's own reference list. Why it helps us: our guardrail 1 says never invent a citation, but nothing checks the examples we ship in `references/`. A test like this would catch a made-up example reference. Source: `skills/lit-synthesizer/tests/test_demo_provenance.py`.
- Check that titles quoted in SKILL.md examples are real demo titles. A small test pulls the example section and asserts its titles are a subset of the fixture titles. Why: example output drifts from real output without anyone noticing. Source: same file, `test_skill_md_example_titles_are_real_demo_titles`.
- Write the gotchas as the model's predicted mistakes, phrased as "The model will want to ...", followed by the fix. The de-summary skill does this five times. Why: it names the failure you expect rather than restating a rule. Our SKILL.md files state rules without naming the failure. Source: `skills/de-summary/SKILL.md` (Gotchas section).
- A live-versus-demo disclosure. The lit-synthesizer gotchas say live runs report nodes and zero edges because the live API path does not fill the citation list yet, and only the demo carries edges. Why: it states the gap where a user will hit it. Source: `skills/lit-synthesizer/SKILL.md` (Gotchas).

## Anti-slop we are missing

Nothing new. The repository has no prose-quality checks, and its skills are generated from a template with marketing paragraphs ("Why ClawBio: a general LLM will hallucinate ...") that our catalog would flag as promotional.

## Scripts and resources

- `skills/lit-synthesizer/tests/test_demo_provenance.py`: the provenance test above. Worth opening again if we build a fixture check for rabbit-papers or rabbit-reads.
- `skills/lit-synthesizer/examples/demo_sources/fetch_demo_sources.py`: refreshes the saved responses the test uses. Not read, referenced only.

## Leave behind

- Almost all of it is domain workflow for bioinformatics. Nothing here bears on writing quality.
- `lit-synthesizer` theme extraction is a frequency scan over 15 hand-picked terms. That is weak as a synthesis method, and the SKILL.md describes it without stating that limit.
- Live bioRxiv results cap at 5 with a hardcoded default, and the keyword filter runs after date-ordered fetch, so broad queries return nothing. The SKILL.md admits this.
- `repro-enforcer` is a stub. Its SKILL.md says "Planned" with a week-6 target, and it describes no implemented behavior.
- `skill-builder` patches `clawbio/cli.py` and `catalog.json` during a run. That is a side effect on repository files, which we would not accept from a scaffold.
- Marketing tone in every SKILL.md ("Why This Exists", "Why ClawBio").

## Red flags

None seen in the files I read. The lit-synthesizer skill sends search queries to NCBI E-utilities and bioRxiv, which the SKILL.md documents. The skill-builder side effect above is documented, not hidden.

## Read

- `skills/lit-synthesizer/SKILL.md`
- `skills/lit-synthesizer/tests/test_demo_provenance.py`
- `skills/de-summary/SKILL.md`
- `skills/repro-enforcer/SKILL.md`
- `skills/skill-builder/SKILL.md` (first 80 of 207 lines)
- Directory listings of `skills/`, `skills/lit-synthesizer/`, and the repository root

I searched for "slop", "hallucinat", "fabricat", and "humaniz" with `st` and got no output, so I did not confirm the absence of prose tooling by search. I relied on the directory listing and the files above.

Verdict: low
