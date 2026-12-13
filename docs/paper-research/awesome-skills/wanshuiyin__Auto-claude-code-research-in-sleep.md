# wanshuiyin/Auto-claude-code-research-in-sleep

URL: https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep
Commit: ae2e4ae
License: MIT (LICENSE, Copyright 2026 wanshuiyin)
Category: Autonomous Research Systems

## What it is

ARIS, a set of about 82 research skills for Claude Code and other agent CLIs. It covers idea generation, experiments, paper writing, and review loops, where a second model family reviews what the first one writes. The README is mostly marketing and product links, and the working parts are in `skills/shared-references/` and `tools/`.

## Worth borrowing

- **Evaluation type labels with a claim ceiling.** Every experiment declares its evaluation type: `real_gt` (full performance claims), `synthetic_proxy` ("proxy consistency" only), `self_supervised_proxy` (relative improvement only), `simulation_only` ("in simulation" qualifier), or `human_eval` (inter-rater statistics). Why it helps: our `argument.md` strength ladder grades the verb, but nothing grades what kind of ground truth sits under the number. File: `skills/shared-references/experiment-integrity.md`, Evaluation Types.
- **Normalization fraud, by name.** Dividing a metric by the model's own max, or rescaling so the proposed method scores 0.99, is prohibited. Min-max normalization must include the baselines, and raw and normalized scores are reported side by side. Why it helps: our `evaluation.md` asks for metric direction but does not forbid self-normalization. File: `experiment-integrity.md`, Score Normalization Fraud.
- **Verdict states that do not silently pass.** The paper-to-evidence audit returns `NOT_APPLICABLE` when there are no numeric claims, `BLOCKED` when there are claims but no raw files, `WARN` for rounding drift only, `FAIL` for any wrong number or config mismatch, and `ERROR` when the reviewer call fails. Why it helps: `ours.md` does not list a split between rounding drift and a wrong number, or a state for "nothing was checked." File: `skills/paper-claim-audit/SKILL.md`, Verdict decision table.
- **Recompute stated deltas.** The audit's own example is a paper claiming a 15 percent gain when the table gives 12.8 percent. A script can compute "improves by X percent" from the two table cells and compare. Why it helps: a numbers check that goes beyond "the number appears in the table." File: `skills/paper-claim-audit/SKILL.md`, Why This Exists.
- **Zero-context auditor with a fixed input list.** The auditor receives the paper and the raw result files only. It does not receive the experiment log, prior audits, or the executor's summary. Why it helps: `review.md` says the same in one line, but this list names what to withhold: prior review rounds, leading questions, and statements about what was changed. File: `skills/shared-references/reviewer-independence.md`.
- **Taste rubrics need a separation check.** Score three known-good and three known-bad exemplars first. If a bad one scores at or above a good one, the rubric is broken. If no anchors exist, the output says `calibration: none`. Why it helps: a way to validate any graded score in our engine, including the voice-match score. File: `skills/shared-references/taste-calibration.md`.
- **Injection scan with scope by source.** Text the user did not write (fetched abstracts) gets a warning. User-mediated writes (memory files, graph edges, installed skills) get a block, and a blocked item is replaced by a visible placeholder while the raw text goes to a quarantine log. Why it helps: our engine already detects hidden text and injection, but does not split warn from block by where the text came from. File: `skills/shared-references/injection-hygiene.md`.

## Anti-slop we are missing

- **Filler intensifiers and fillers.** "actually," "very," "really," "quite," "basically," "essentially," and "It is worth noting that." A list-based script can flag these. The source list is short. I could not confirm that our lexicon covers the intensifiers. Source: `skills/shared-references/writing-principles.md`, Remove Low-Information Fillers.
- **Scale words on a small study.** "Robust," "extensive," or "across settings" in a section that states N = 2 or a single seed. A script can flag the co-occurrence if it reads the N. Source: `experiment-integrity.md`, Insufficient Scope. I did not see a rule in `ours.md` that ties a word to a sample size.
- **Sentence-opening demonstratives with no noun.** "This shows the method is robust." The fix in the source is to name the noun. A script can flag sentence-initial "This shows" or "This suggests." Deciding whether the noun is really missing needs a reader. Source: `writing-principles.md`, Reduce Ambiguous Pronouns.

## Scripts and resources

- `tools/verify_papers.py`: checks citations against arXiv, Crossref (DOI), and Semantic Scholar (fuzzy title match with a threshold). Overlaps our `paper_check.py --lookup`, but it adds a fuzzy title threshold and a cache with a time-to-live.
- `skills/shared-references/experiment-integrity.md` and `reviewer-independence.md`: short, and worth reopening as design notes.
- `skills/paper-claim-audit/SKILL.md`: the zero-context audit, its verdict table, and the thread-independence rule.

## Leave behind

- The platform. Most of the repository is 82 skills, MCP servers for Codex and Gemini review, ARIS-Code CLI, plugins, and a monitor widget. The method is the useful part, and we do not need the infrastructure.
- Every review slot is a paid external model call. The cost and rate of these loops are not measured in the README.
- The taste-calibration protocol needs six curated exemplars per skill, which someone has to write and keep current.
- The writing principles are a mix of Neel Nanda, Karpathy, Gopen and Swan, and a few named practitioners. Most are opinions, not measured rules. The file attributes each one to its writer, which is good, but nothing is measured.
- Marketing: a Hugging Face badge, a "Paper of the Day" claim, a SuperARIS product plug, and star counts.

## Red flags

- None of the injected kind in the files I read. `injection-hygiene.md` cites its pattern source (NousResearch hermes-agent, MIT) and says its own scan is a tripwire, not a boundary. That is the right framing.
- `tools/verify_papers.py` sends paper titles and DOIs to arXiv, Crossref, and Semantic Scholar. Its `verify_doi` takes a user-supplied email, which is presumably sent to Crossref. I did not trace the request. It is a network call the user should know about. `mcp-servers/` contains servers for Gemini and Claude review, and `paper-poster-html`, `grant-proposal`, `patent-pipeline`, and `qzcli` are off-topic for us. I did not open any of them.

## Read

- `README.md` (first 40 lines only) and `LICENSE`
- `skills/shared-references/reviewer-independence.md` and `experiment-integrity.md`
- `skills/shared-references/taste-calibration.md` and `injection-hygiene.md`
- `skills/shared-references/writing-principles.md` (One-Sentence Contribution Test, Openings to Delete, Contribution Bullets, Fast Revision Questions, Remove Low-Information Fillers, Vocabulary Signaling, Pre-Submission Checklist)
- `skills/shared-references/citation-discipline.md` (Core Principle and Placeholder Policy only)
- `skills/paper-claim-audit/SKILL.md` (lines 1 to 65, and the verdict and thread-independence sections)
- `skills/writing-systems-papers/SKILL.md` (lines 37 to 50, 99 to 118, 155 to 167)
- `tools/verify_papers.py` and `tools/review_gate.py` (function lists and endpoints via grep)

Not read: `skills/paper-write/SKILL.md` (697 lines), the other 75 or so skills, `tools/extract_paper_style.py`, `skills/shared-references/review-tracing.md`, the MCP servers, and the tests.

Verdict: medium
