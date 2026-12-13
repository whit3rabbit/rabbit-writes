# omar-a-hassan/medsci-agent

URL: https://github.com/omar-a-hassan/medsci-agent
Commit: c8b5d02
License: MIT (LICENSE)
Category: Discipline-Specific Packs

## What it is
An OpenCode and MCP agent for biomedical research. It wraps about 28 tools for drug ADMET, protein structure, single-cell analysis, imaging, PubMed search, and sandboxed code execution, with local MedGemma and TxGemma models for interpretation. It is a tool server, not a writing aid. The writing-relevant parts are its operating guardrails and two method skills (systematic review and hypothesis generation).

## Worth borrowing
- Label where each finding came from. When the domain model is unavailable, the agent returns the raw tool output and labels its own interpretation as "LLM interpretation (not domain model)." Our `rabbit-papers` has no provenance label on sentences. This is the same idea as per-citation source tags. Source: `.opencode/skills/operational-guardrails/SKILL.md`, section 4.
- Hypothesis template with a mechanism. "IF [condition], THEN [measurable outcome], BECAUSE [proposed mechanism]," followed by a falsifiability check: what experiment would test it, what controls, which statistical test. Our `argument.md` asks for a falsifiable claim but not a stated mechanism in the same sentence. Source: `.opencode/skills/hypothesis-generation/SKILL.md`, sections 3 and 4.
- Search log fields. Record the date, database, exact query, and result count for every search. We ask for the query and date in novelty searches, not the count. Source: `.opencode/skills/literature-review/SKILL.md`, "Search Strategy", step 4.
- Confidence per finding in three levels with a stated basis (direct data, indirect or partial, inference). Our `argument.md` strength ladder covers wording, not a per-finding grade. Source: `operational-guardrails/SKILL.md`, section 6.

## Anti-slop we are missing
Nothing new. The only tone rule is a banned-verb list for science ("never proves or confirms"), which our strength ladder already implies. The repo has no machine-writing patterns.

## Scripts and resources
None worth reopening. The MCP servers and the Python sidecar are tool plumbing. I did not open them.

## Leave behind
- Sequential execution of tool calls, with a rule against the word "parallel" in plans, exists because a local model queues calls and times out. That is a constraint of their stack, not a writing practice.
- The "Never provide definitive medical diagnoses" line and the clinical-advice rules are scope limits for a clinical tool. They do not apply to a writing plugin.
- The ACE learn command rewrites a persistent skillbook after each run. That changes the agent's future behavior without a review step, which is the wrong default for us.
- The literature-review skill names PRISMA and Cochrane RoB tools. Useful for a systematic review, and we do not write systematic reviews in this plugin yet. Use only if we add that form.

## Red flags
- None seen for injection text or telemetry in the files I read. `copilot-instructions.md` is a normal project guide for AI coding agents, and its rules are about code style and architecture.
- Network calls: the literature-review skill's example calls NCBI Entrez, and the README says PaperQA uses whichever backend `opencode.json` names. The `server-acquisition` package, which fetches documents under a "policy-controlled" mode, was not opened. Check it before use.
- Fabricated claims: none seen in the files I read. The README's demo figures and benchmarks were not checked.

## Read
- `.opencode/skills/operational-guardrails/SKILL.md` (full)
- `.opencode/skills/literature-review/SKILL.md` (full)
- `.opencode/skills/hypothesis-generation/SKILL.md` (full)
- `.github/copilot-instructions.md` (first 3 KB of 3.6 KB)
- `.opencode/commands/ace-learn.md` (first 2.8 KB)
- `README.md` (first 4 KB of 34 KB)
- Not read: the other agent and skill files under `.opencode/`, the MCP packages, `specs/`, and `CONTRIBUTING.md`.

Verdict: low
