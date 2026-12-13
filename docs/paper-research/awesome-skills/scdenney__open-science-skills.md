# scdenney/open-science-skills

URL: https://github.com/scdenney/open-science-skills
Commit: 71f2c6f
License: CC BY-NC 4.0 (non-commercial, so no text is copied into this MIT plugin)
Category: Discipline-Specific Packs

## What it is
A library of about 46 Claude Code skills (45 each for Codex and Antigravity) for computational social science and digital humanities. It covers survey design, LLM text classification, OCR, manuscript QA, reporting checklists, and a referee-side reviewer. Its paper-facing skills are the useful part for us.

## Worth borrowing
- Trace every reported number to its producer. `results-trace` follows each number in the text, table cells, and figure values back to the script line and output file that made it. It compares the two values and sorts each mismatch as rounding, transcription, or substantive. Numbers no code produces are listed as orphans. Why: `argument.md` says a number nobody can trace comes out, but `paper_check.py` only checks abstract numbers. A trace table is the mechanic behind that rule. Source: `codex/results-trace/SKILL.md`. Needs the author's code, so it applies at the submission stage.
- Check each claim against its cited source, with a gate first. `fact-check` reads the project's per-source Markdown files and sorts each claim as contradicted, unsupported, overclaimed, out-of-scope, or misattributed, quoting the source verbatim. It stops at a pre-flight gate when the knowledge base is missing or holds unconverted PDFs. Why: `rabbit-papers` checks that a citation exists, not that it supports the sentence. Our `rabbit-reads` notes are the natural knowledge base. Source: `plugin/skills/fact-check/SKILL.md`.
- Second pass on each review finding. `paper-review-lite` runs cross-checkers that verify each finding against the quoted passage, and it drops any finding not pinned to a quote. Why: `rabbit-papers` review mode relays findings with no check after the reviewer step. A verify-then-report step would cut the unpinned ones. Source: `plugin/skills/paper-review-lite/SKILL.md`.
- Separate two AI-use questions. `llm-use-disclosure` splits "did a model help write this" from "did a model produce or process the evidence," and builds the inventory from logs and scripts rather than memory. Why: `rabbit-papers` guardrail 5 defers to the venue, but the venue's two questions differ and authors answer one. Source: `codex/llm-use-disclosure/SKILL.md`.
- "Not checked" stays visible. `citation-check` marks any lookup that did not run as `NOT CHECKED` and never fills it in from plausibility. Overlaps with our `unknown`, so only the label is new.
- Rebuttal design, for when we build one. `referee-response` orders the revision by dependency and checks that each point is answered somewhere. The author writes the substantive answers. `rabbit-papers` defers rebuttals, so keep this for later.

## Anti-slop we are missing
- Imputed intent and competence attacks in reviews. `journal-review` lists fraud words ("fabricated," "lied"), competence words ("careless," "sloppy"), and unsupported absolutes, and it logs each rewrite as imputed intent. Example I made up: "The authors clearly did not care about the baseline." A lexicon can catch the attack words. The intent claim needs a model reading. Source: `codex/journal-review/SKILL.md`, the tone guard step.
- Rhetorical questions in a referee report. The same skill bans them. Our pattern 33 covers rhetorical openers in prose, not in review text. Source: `codex/journal-review/SKILL.md`, Phase 5.

## Scripts and resources
- `codex/results-trace/SKILL.md`: the trace table and mismatch classes. Worth opening again when we build number tracing.
- `plugin/skills/fact-check/SKILL.md`: the pre-flight gate and the claim categories.
- `plugin/skills/paper-review-lite/SKILL.md`: the cross-check cascade. Read the opening only, 52 KB in total.
- `plugin/scripts/check-links.py`: link checker, not read.

## Leave behind
- Model names pinned in the policy file (GPT-6.2 Astra, Fable 5.2, and others). The file records two pin moves within about two months, so version pins in a skill age fast.
- A referee-side, social-science reporting standard (APSA, JARS, CONSORT, DA-RT). The venue outranks it, which the repo also says.
- Heavy orchestration: 11 sub-agents for one review, and multi-model committees on several CLIs. Expensive and hard to test.
- The skills credit a CC BY-NC source (Cheng-I Wu's Academic Research Skills). Credit is right. Copying prose is not allowed for us.

## Red flags
None seen. The repo runs other model CLIs (for example `codex exec`) from skills, which is the design, not an injection. Some cited statistics in the skill bodies (for example a 14 of 24 mismatch figure) are sourced to a paper I did not check.

## Read
- `README.md` (first ~2500 characters)
- `MODEL-POLICY.md` (first ~1400 characters)
- `AUDITS.md` (first ~1400 characters)
- `codex/results-trace/SKILL.md` (first ~1800 characters)
- `plugin/skills/fact-check/SKILL.md` (first ~1800 characters)
- `plugin/skills/paper-review-lite/SKILL.md` (first ~1800 characters)
- `codex/figure-table-audit/SKILL.md` (first ~1800 characters)
- `codex/citation-check/SKILL.md` (first ~1800 characters)
- `codex/llm-use-disclosure/SKILL.md` (first ~1800 characters)
- `plugin/skills/referee-response/SKILL.md` (first ~1800 characters)
- `codex/methods-reporting/SKILL.md` (first ~1800 characters)
- `codex/journal-review/SKILL.md` (anti-slop passages, via search)
- `codex/paper-tex/SKILL.md` (anti-slop passages, via search)

Verdict: medium
