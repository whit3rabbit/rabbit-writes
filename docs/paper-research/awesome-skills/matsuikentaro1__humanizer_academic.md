# matsuikentaro1/humanizer_academic

URL: https://github.com/matsuikentaro1/humanizer_academic
Commit: 5aecdf0
License: MIT (2025 Kentaro Matsui, states it is based on blader/humanizer, MIT)
Category: Writing Quality & De-AI

## What it is

A de-AI skill for medical and clinical manuscripts (v3.1.0). It has about 37 patterns with before and after examples, a clarity pass before any compression, and two procedures: rebuild (for LLM-drafted Introductions and Discussions, written again from a claim ledger) and edit in place (for author-written text). A stdlib checker (scripts/humanizer_check.py) counts sentence lengths, openers, ", and" chains, repeated phrases, and numbers added in a revision. The voice target is one author's pre-2023 papers.

## Worth borrowing

- Rebuild procedure for LLM-drafted sections. Keep a list of numbers, citations, abbreviations, and quoted labels. Delete only named classes of text, with a never-delete list (results, citations, numbers, the only explanation of an own result, unique caveats, definitions, hedges). Turn the rest into a claim ledger with keyword fields, not sentences. Write from the ledger without the original. Check shared four-word wording against the input, check length against 105 percent, and report every deletion. Our rabbit-rewrites gate may already cover part of this, so check before adding. File: references/rebuild-mode.md.
- Connective-preserving edits: when an edit removes an opener, restore the link with a connective or an echoed key noun, not a bare deletion. Bare deletion makes choppy prose. File: SKILL.md, patterns 30 and 31 (paragraph cohesion checklist).
- Keep short claim sentences short. Do not merge them into a neighbour to satisfy a rhythm check. Our rhythm fixer may merge for rhythm, so check it. File: SKILL.md, pattern 34.
- Cited-literature status: five letters (E established, B body of studies, S one or a few reports, C conflicting, M mechanism), each with a reporting form. Our strength ladder covers the author's own evidence, not the sources a paper cites. File: SKILL.md, pattern 37.
- Repeated reporting verbs in parallel clauses ("showed ... showed ... showed"). Judgment fix that keeps verbs the author varied on purpose. File: scripts/humanizer_check.py, repeated_reporting_verbs. SKILL.md, pattern 36.

## Anti-slop we are missing

- Single study written as bare fact. Made up: "Long commuting shortens sleep [23]." Needs the source to decide the status, so it is judgment. File: SKILL.md, pattern 37.
- Connective use in academic prose. The author reports about 31 percent of human sentences open with a connective against about 6 percent in LLM text, across 22 sections. Treat as a hypothesis to test on our corpus, not a rule. File: SKILL.md, pattern 31.
- Compressed noun pairs joined by a hyphen or en dash ("fatigue-sleepiness cycle"). Regex is possible. File: SKILL.md, pattern 23.
- Stacked comparison conditions in one sentence, and abstract verbs with no named outcome ("adds value beyond usual care"). Judgment only. File: references/reader-clarity.md, examples 1 and 3.
- Pronouns with no referent ("This explained the difference."). Judgment only. File: references/reader-clarity.md, example 2.
- Academic word rules: "via" for "through", "yield" for "produce", "Beyond" as a transition, "where" as a loose connector, "remain" for "still", "Given" for "due to". These are one author's style, so they belong in an academic voice profile, not the default tier. File: SKILL.md, patterns 20, 21, 24, 25, 26.

## Scripts and resources

- scripts/humanizer_check.py: worth reopening. Its ", and" and repeated-phrase checks are regex heuristics and say so. The repeated-phrase threshold is 4 uses across 2 paragraphs. Its number check duplicates our verify guard.
- references/rebuild-mode.md: worth reopening as the spec for a rebuild step.
- references/reader-clarity.md: short, worth reopening for the audit questions.

## Leave behind

- Rebuild evidence is several small runs (four development sections, seven held-out Discussions, six new drafts, twelve held-out sections) from one author's field, one commercial detector, and writer models that changed across runs. The author says so. We cannot reproduce a commercial detector score.
- The writer step prefers a model from another family, which means sending text to an external service. The file says to ask first. That conflicts with local-only work.
- Author-specific rules ("never use link", "no em dashes", long sentences joined by semicolons) are one author's preferences. Do not make them defaults.
- The 0.35 shared-wording threshold and the 105 percent cap each come from one run, not a benchmark.
- The checker reports and never fails. Its ", and" flags are for reading, not for a gate.

## Red flags

None seen. The rebuild procedure sends the section name, the ledger, and the writing rules to an external model service when one is available. The file says to ask the author first. This is a data-egress path to note, not an injection. No telemetry.

## Read

- SKILL.md (full, 1,052 lines, read in two parts)
- references/rebuild-mode.md (full)
- references/reader-clarity.md (full)
- scripts/humanizer_check.py (full)
- LICENSE (full)
- Not opened: README.md, assets/, .gitignore.

Verdict: high
