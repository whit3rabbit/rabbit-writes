# 199-biotechnologies/claude-deep-research-skill

URL: https://github.com/199-biotechnologies/claude-deep-research-skill
Commit: f2f2c0f
License: none (no license file, so default copyright applies and nothing here is copied)
Category: Reading, Summarization & Q&A

## What it is

A Claude Code skill for multi-source research. It runs a phased pipeline (scope, retrieve, triangulate, synthesize, critique, package), keeps sources and evidence in JSONL files, and writes a cited report in Markdown, HTML, and PDF. Two validators check the report before delivery.

## Worth borrowing

- A deterministic claim-support check. `scripts/verify_claim_support.py` compares each claim in a `claims.jsonl` ledger with the evidence it cites. Its first version checks numbers, years, capitalized names, and word overlap, with no model call. Factual claims hard-fail when unsupported, while synthesis and recommendation claims need a trace but only a softer threshold. Our engine verifies that an edit keeps facts, numbers, and links, but nothing checks that a claim's number appears in the source the sentence cites. This is the gap `rabbit-papers` and `rabbit-reads` would fill. Source: `scripts/verify_claim_support.py`, docstring and top of file (first 70 lines read only).
- Split factual claims from synthesis in the gate. The same rule that hard-fails a missing number lets a recommendation pass with a looser trace. Our `argument.md` strength ladder covers claim strength but not which claim types need hard evidence. Source: same file.
- Validation loop with a retry cap that then stops and reports. Two validators run after each report, at most three retries, then the agent stops and lists what failed. The stop rule matches our failure-handling habit. Source: `reference/quality-gates.md`, "Validation Loop Protocol".
- A source registry with stable IDs (`sources.jsonl`) that survives context compaction. Our `rabbit-reads` notes name each source, but nothing gives a source a stable ID across sessions. Source: `SKILL.md`, "Output files", and `README.md`, "Key features".

## Anti-slop we are missing

- Vague-number swaps as a list: "several studies suggest" becomes "5 RCTs show". Our catalog already flags "studies show" and "research suggests" (vague attribution, items 9 and 10), so the pattern is known. The new part is the fix: a count and a sample size, which a checker could demand. A script can detect "several studies" but cannot tell whether "5 RCTs (n=1,847)" is true. Only the claim-support check above can. Source: `reference/quality-gates.md`, "Precision Examples".

## Scripts and resources

- `scripts/verify_claim_support.py`: the claim-support check. Worth reading in full before we write anything similar. I read only the first 70 lines.
- `scripts/validate_report.py` and `scripts/verify_citations.py`: the two validators. Not opened. The citation check is DOI resolution, which our `paper_check.py --lookup` already does.
- `reference/quality-gates.md`: the section checklist and the bibliography rules. Mostly ours already.

## Leave behind

- "ZERO TOLERANCE" bibliography rules and "UNUSABLE" language. Loud, but the rules themselves are fine.
- The autonomy principle says to infer assumptions and stop only on critical errors. Our rules say to ask before any step the user did not request, so this conflicts with us.
- The precision table's "good" examples carry invented-looking figures ("reduced mortality 23% (p<0.01)"). They are examples of style, but a model may copy the numbers. Keep any example in our voice rules clearly synthetic.
- Hard-coded output path under `~/Documents/`, a McKinsey-style HTML template, and "enterprise-grade" marketing copy.
- The optional search tool comes from the author's own Homebrew tap and asks the user to paste API keys into a config. Our plugin should not recommend that install path.
- Long-report continuation logic for reports over 18,000 words. We have no need for it.

## Red flags

None seen in the files I opened. The README tells the user to paste an API key into a CLI config, which is normal for a search tool, and the skill does not ask for keys in chat. Not opened: `reference/methodology.md`, which holds the phase instructions and the red-team personas.

## Read

- `SKILL.md` (first 120 lines, which is the whole file)
- `reference/quality-gates.md` (first 130 lines)
- `scripts/verify_claim_support.py` (first 70 lines)
- `README.md` (whole file)

Verdict: medium

Best single idea: a deterministic check that each number and name in a cited claim appears in the cited source text, with hard failure for factual claims and softer rules for synthesis.
