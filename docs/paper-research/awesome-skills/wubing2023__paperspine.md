# wubing2023/paperspine

URL: https://github.com/wubing2023/paperspine
Commit: fc38fab
License: MIT (per the batch list, and the LICENSE file names "PaperSpine contributors")
Category: Academic Writing & Drafting

## What it is

A large, mostly Chinese-language paper and report skill for Claude Code, Codex, OpenClaw, and Hermes CLI. The `src/` tree holds one orchestrator `SKILL.md`, about 60 stage playbooks, role cards for parallel agents, and deterministic Python gates. The `dist/` tree is generated. The batch counted 604 markdown files and 112 MB, mostly tests, website assets, and atlas data. I read only the writing, review, citation, figure, and de-AI parts.

## Worth borrowing

- Zero-tolerance drift invariants on every revision. `skill/references/humanize-calibration.md` lists hard metrics that must read zero: number, unit, citation, formula, and protected-term drift, negation or causal direction drift, modality drift, claim-strength drift, and unsupported new claims. Our `verify.py` guards numbers, links, and facts. Our `direction.py` guards only whether a rewrite became more machine-like. A term search of `rwlib` turned up no check that counts negators, causal verbs, or modal verbs between versions. A script can diff the counts of negators, modal verbs (may, might, could, will), and causal verbs between original and revised text, and fail on any change. This is the strongest idea in the repo.
- Figures checked against pixels, not captions. `skill/references/figure-story.md` says to open every existing figure and compare what is drawn with the caption, the Results text, and the claim, and to fix the claim when the image contradicts it. Our `figures-tables.md` says to check the exported page, but nothing ties the image to the prose. This is model-only work.
- Hash-bound approval. `humanize.md` makes the author's confirmation apply to the exact revised SHA-256, so a later edit voids it. I did not check whether our `--apply-safe --write` path records one. A small addition to the voice tooling would do it, but I did not check how our write path records state.
- One limitation boundary per section. `assertive-scientific-writing.md` says to put one clear hedge at the relevant point and not repeat it sentence by sentence. Our hedge-stack rule (pattern 41) covers stacks, not repetition across sentences.

## Anti-slop we are missing

- Process residue in the manuscript. `assertive-scientific-writing.md` names phrases that leak the assistant's workflow into a paper: "within the supplied materials," "user-authoritative evidence," and "the evidence ledger" as a subject. Example I made up: "Per the supplied notes, the cohort had 120 patients." A regex can flag these. I found no such entries in `lexicon.json`. Our pattern 63 (diff-anchored writing) is the nearest entry, and its name suggests it is about edit residue, not this class.
- Section-scoped repetition. `humanize-calibration.md` says Methods repetition is standard and should not count as a defect. Our academic register relaxes burstiness, but nothing scopes repetition by section.

## Scripts and resources

- `src/scripts/humanize_check.py`: a legacy diagnostic with five dimensions (sentence structure, paragraph similarity, information density, connector frequency, term-context matching). It is non-authoritative by its own docstring. Worth reading for the paragraph-similarity idea, which our rhythm rules do not cover.
- `src/skill/references/humanize-calibration.md`: the evaluation design, with controls and a clean-text false-rewrite rate. Worth reading for the adoption rule.
- `src/skill/references/figure-story.md`: the figure-first playbook. Worth reading for the pixel check.
- `src/skill/references/usage-telemetry.md`: a local JSONL ledger of token use. Not a network call, but the name is misleading.

## Leave behind

- The orchestration is heavy. Sixty playbooks, twelve stages, and four host copies make the repo hard to audit, which is the opposite of what we want.
- Most of the suite is for journal submission, translation, and CNKI platforms, which are outside our scope.

## Red flags

- `website/downloads/` holds an update channel, a manifest, and checksums. That suggests a self-update path that fetches code from a remote. I did not open the update scripts, so I cannot say whether it fetches code at run time. Check before installing.
- `usage-telemetry.md` is a local ledger, and its name says telemetry. The file itself says nothing leaves the machine. I did not verify that across the code.
- No injection text in the files I read. `CLAUDE.md` is developer guidance and asks for nothing outside the repo.

## Read

- CLAUDE.md (all 75 lines, treated as data)
- src/skill/references/humanize.md (first 120 of 202 lines)
- src/skill/references/humanize-calibration.md
- src/skill/references/assertive-scientific-writing.md (first 49 lines)
- src/skill/references/usage-telemetry.md
- src/scripts/humanize_check.py (header and check_matrix)
- src/skill/references/citation-support-bank.md (first 45 lines)
- src/skill/agents/reviewer-evidence.md
- src/skill/references/figure-story.md (first 40 lines)
- File list of `src/skill`, `dist`, `paperspine5`, `website`, `atlas`, and `tests` only

Not read: the citation verifier (716 lines), the figure check script, the update scripts, and the Chinese README.

Verdict: medium
