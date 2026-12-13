# imbad0202/academic-research-skills-codex

URL: https://github.com/imbad0202/academic-research-skills-codex
Commit: 7534051
License: Copyright (c) 2026 Cheng-I Wu. The root README badge says CC BY-NC 4.0, so no text can be copied into our MIT plugin.
Category: Skill Suites

## What it is

A Codex adapter (v3.24.6) for the Academic Research Skills suite, which is the same product as the upstream `imbad0202/academic-research-skills` repo already logged in `docs/paper-research/SOURCES.md`. It routes to several workflows (deep research, academic paper, review, revision, citation check, disclosure, and others) through a root `SKILL.md`. The `plugins/ars-codex/skills/` tree mirrors `skills/`, and the per-directory file counts match.

## Worth borrowing

- Keep the AI-use inventory three-state. Each category is `KNOWN(none)`, `KNOWN(list)`, or `UNKNOWN`, and `UNKNOWN` halts the disclosure draft. A missing log entry never erases a use the author reports. Source: `academic-paper/references/disclosure_mode_protocol.md`, inputs 4. We stop at "the venue sets the rules" (guardrail 5) and do not collect the facts. This fills that gap.
- Keep three epistemic labels apart on every lookup result: a resolver observation, a heuristic match, and a record that a check ran. A check that ran and found nothing is not a clean result. Source: `shared/bibliographic_integrity_signals.md`, epistemic boundary. Our `--lookup` says `found` is not verification. This is the same idea with the labels named.
- Stale cache entries never read as clean. Source: same file, retraction authority section, which uses a 30-day revalidation rule. Relevant if `--lookup` ever caches answers.
- Tortured-phrase check against a user-supplied phrase list, bound to the list's SHA-256. Source: same file, v1.2 profile. This is a paper-mill signature, not an AI signature, and we have no check for it. A script can do the list match with no model. Ship no list in our repo, because the source list is not redistributable.

## Anti-slop we are missing

- Tortured phrases, where a synonym swap replaces a standard term. Invented example: "scrutinized prime neural network" for "deep learning model." A script can match a list, and only a reader can tell a real term from a swap. Source: the v1.2 profile above. This is a fingerprint-style check, not a voice check.
- A citation whose title matches a known phrase-swap list but whose abstract is missing. Their rule is to report the missing abstract as unchecked, never as clean. Script-detectable as a state. Source: same file.

## Scripts and resources

- `skills/academic-research-suite/ars/scripts/check_prisma_trAIce_freshness.py`: a CI check that warns when an upstream checklist drifts. Not opened in full. Only the name and the doc that cites it were read.
- `skills/academic-research-suite/ars/shared/bibliographic_integrity_signals.md`: the signal contract. Worth reopening for the label vocabulary.

## Leave behind

- The 3,000-file tree, about 120 check scripts, and a 100,000-token full run. We are a single engine, and this scale does not fit a plugin.
- Simulated review panels that score papers. Our `review.md` explicitly gives no score, and that is the right call.
- The PRISMA-trAIce checklist is labeled by its own authors as preliminary and unvalidated. ARS still blocks on its Mandatory items. We should not turn an unvalidated checklist into a hard gate.
- The style-calibration protocol uses six dimensions. Our stylometry covers rhythm and fingerprint, but citation narrative-versus-parenthetical ratio may be new. I did not check whether `voice-setup` measures it, so this is unverified.
- Chinese-only and not carried over: the Chinese-language README and the `ja-JP`, `ko-KR`, `es-ES`, and `pt-BR` variants. Nothing in the English core depends on them.

## Red flags

None seen in the files I read. The skill frontmatter allows `Bash(python *)`, which is normal for a suite with scripts, but it means the router can run Python. `codex/hooks/hooks.json` and `ars/pi/wrapper.js` exist. I did not open either, so their behavior is unchecked.

## Read

- `README.md` (first 2,500 characters)
- `skills/academic-research-suite/SKILL.md` (first 80 lines)
- `skills/academic-research-suite/ars/shared/prisma_trAIce_protocol.md`
- `skills/academic-research-suite/ars/shared/bibliographic_integrity_signals.md`
- `skills/academic-research-suite/ars/academic-paper/references/disclosure_mode_protocol.md` (first 90 lines)
- `skills/academic-research-suite/ars/shared/style_calibration_protocol.md` (first 110 lines)
- Searched the `ars/` tree for disclosure, slop, humanizer, and tell terms (search only, no file opened in full beyond the above)

Verdict: medium
