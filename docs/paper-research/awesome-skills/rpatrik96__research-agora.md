# rpatrik96/research-agora

URL: https://github.com/rpatrik96/research-agora
Commit: fe527dd
License: MIT (LICENSE file, copyright 2025 Patrik Reizinger)
Category: Skill Suites

## What it is
A Claude Code marketplace for ML research with four plugins: `discover` (novelty and literature), `write` (diagnosis and abstract, experiments, and review), `verify` (claim, citation, statistics, and proof audits, with a shared evidence scale), and `toolkit` (LaTeX, figures, rebuttal triage, experiment tracking). Read in depth: the `write` and `verify` plugins. The `toolkit` and `discover` plugins were read by heading only.

## Worth borrowing
- One evidence scale, defined once, with a downgrade rule (plugins/verify/config/EVIDENCE_SCALES.md). Empirical claims get L1 to L6, theorems get T1 to T6, and the two are never averaged. The rule is that an empirical claim with code available but not checked against it drops one level, so an unverified L1 is an L2. Our `argument.md` strength ladder grades the verb, not the evidence, and has no downgrade for unchecked evidence. Add the downgrade rule. The file also says a level must come from the paper and never from what a model recalls, which is our "never fill the evidence cell from memory" rule stated as a grading rule.
- Theory and experiment graded separately (same file). Our claim map in `argument.md` uses one Evidence column for proofs, tables, and citations alike. Give proofs their own status.
- Claim graph with a real cycle check (plugins/write/commands/argument-autopsy.md, "Scripted Passes"). Each claim lists the claims it depends on, and `graphlib.TopologicalSorter` reports a cycle. This catches circular reasoning mechanically. Our `argument.md` has a reverse outline but no dependency check. A stdlib script of about 20 lines fits our no-dependency rule.
- Paragraph-level diagnosis with named failure modes (plugins/write/commands/writing-diagnosis.md). Examples: Idea Soup (two points in one paragraph, no topic sentence possible), Buried Lede (the claim is in sentence 3 or 4), Orphan Transition, Scale Mismatch, and Jargon Cliff. The file asks for three answers per finding: what pattern, why it fails for a reader, and how the author can spot it next time. These are model-judged and our engine has no paragraph-level layer. Add them as a reading pass in `review.md` or the draft mode, not as regexes.
- Unanchored comparison phrases (plugins/verify/agents/claim-auditor.md, "Vague Comparisons" and "Novelty Red Flags"). "Outperforms previous methods," "state-of-the-art results" with no benchmark or date, and "faster than" with no baseline are checkable by regex as P2 questions. "Simple yet effective" and "Natural choice" are on the same list. Source file above. Our `vague-attribution` and `vague third-party validation` patterns do not cover comparisons without a named baseline.
- Triage axes for rebuttal work (plugins/toolkit/commands/rebuttal.md, "Categorization Axes"): impact, effort, and type, then quadrants. Deferred with rebuttal support, as our skill already defers it.

## Anti-slop we are missing
- Unanchored comparisons, as above. Scriptable as a P2 advisory. Made-up example: "Our method outperforms prior approaches by a wide margin." Source: plugins/verify/agents/claim-auditor.md.
- "Simple yet effective" and "Straightforward extension" as methodology hedges that assert a property without showing it (same file, "Methodology Red Flags"). Scriptable as a short phrase list. Made-up example: "A straightforward extension of the standard loss suffices." Our pattern #36 (vague declaratives) does not name these.
- "Under standard conditions" and "in practice, this works well" as hidden assumptions (same file). Scriptable as a P2 phrase list and already close to our hedge-stack pattern, so treat as an extension of #41, not a new pattern.

## Scripts and resources
- `plugins/write/commands/argument-autopsy.md`, "Scripted Passes" (lines 39 to 83). The graph cycle check and the evidence inventory snippet.
- `plugins/verify/config/EVIDENCE_SCALES.md` (whole file, 65 lines). The scale and the downgrade rule.
- `plugins/write/commands/writing-diagnosis.md`, "Pattern Library" (lines 60 to 198). Named paragraph patterns, each with a spot-it test. The spot-it test "cover sentences 1 and 2" is the most useful part.
- `plugins/verify/agents/claim-auditor.md`, "RED FLAGS TO DETECT" (lines 102 to 130).

## Leave behind
- Venue evidence bars (EVIDENCE_SCALES.md, "Required levels by venue"). The table gives levels and seed counts per venue tier from memory. Our guardrail 5 says venue rules must come from the call, not from memory. Do not copy the numbers, and do not describe the table as current.
- Several plugin commands assume a GitHub MCP server, a Slurm or HTCondor cluster, and LaTeX toolchains. Out of scope for a plugin that runs on a laptop.
- The `figures` command ships TikZ examples for neural-network and transformer diagrams. Not in our scope.

## Red flags
- Privacy and transmission: `docs/privacy-gdpr.md` tells the user to set environment variables that turn off telemetry and feedback uploads. This is a sensible instruction, and the doc says plainly that Claude Code sends the full file context to the API. Our `rabbit-papers` should say the same about what leaves the machine.
- `plugins/toolkit/commands/agora-feedback.md` posts a public GitHub issue on the user's account. It previews the payload, then sends only on `--confirm` with a token valid for 15 minutes. This is an intentional outbound action, gated and disclosed in the file. Not an injection.
- `site/static/privacy.html`, `docs/git-backup.md`, and `plugins/toolkit/agents/artifact-packager.md` contain push and upload steps for users' own repositories. Intentional, not hidden.
- No injection text found in the files read.

## Read
- plugins/write/SKILL.md (full)
- plugins/verify/config/EVIDENCE_SCALES.md (full)
- plugins/write/commands/argument-autopsy.md (headings, lines 39 to 92)
- plugins/write/commands/writing-diagnosis.md (lines 1 to 100 and headings)
- plugins/verify/agents/claim-auditor.md (headings, lines 84 to 130)
- plugins/verify/micro-skills/citation-verifier.md (headings only)
- plugins/toolkit/commands/rebuttal.md (headings only)
- plugins/toolkit/commands/figures.md (headings only)
- plugins/toolkit/commands/agora-feedback.md (lines 20 to 110, grep for outbound steps)
- docs/privacy-gdpr.md (grep for transmission lines)
- plugins/discover/SKILL.md, plugins/toolkit/SKILL.md (not opened, listed only)

Verdict: medium
