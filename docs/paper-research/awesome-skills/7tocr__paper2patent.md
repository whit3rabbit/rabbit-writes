# 7tocr/paper2patent

URL: https://github.com/7tocr/paper2patent
Commit: 53d0a2d
License: MIT (LICENSE), plus a `CLAUSE.md` of community terms (see Leave behind)
Category: Submission, Formatting & Conversion

## What it is

A skill that turns an academic paper into a Chinese invention patent application: abstract, claims, specification, drawings, delivered as DOCX and PDF, with a separate drafting-notes file. It ships a deterministic claim checker (`check_patent_draft.py`) and drawing and document generators. The skill is duplicated under `.claude/skills/` and `skills/`, with identical files.

## Worth borrowing

- **Ask for disclosure status before drafting.** The skill's intake asks whether the paper is on arXiv, accepted, public as code, or talked about, and dates each one (`references/patentability-and-disclosure.md`, section 1 and the decision table). A preprint or public code release can make the paper itself prior art. Our `rabbit-papers` plan mode never asks for preprint or release dates, and double-blind review has the same timing problem. Adding a plan-step question about prior postings is worth doing. A script can find an arXiv ID, a DOI line, or "Published in" text in the manuscript and report it as a finding.
- **When status is unknown, list the question first.** The skill's `direct` mode proceeds, but puts the open question at the top of its notes rather than guessing (`SKILL.md`, Intake, and the decision table). We say "ask the author" in general. Writing the unknown as the first line of the output is a small, concrete form of that.
- **Two severities with a rule for warnings.** The checker exits nonzero on any ERROR, and every WARN must be answered with a reason it is a false alarm (`references/quality-checklist.md`, section A). Our P0 and P2 split is similar, but we do not require the author to write down why a warning is safe to ignore.
- **Keep notes out of the deliverable.** Gaps, drafting remarks, and the support map go to a separate handover file, and the application file holds only the disclosure (`SKILL.md`, step 6). We already keep verdict text out of manuscript prose, but we do not produce a separate notes file for a manuscript.
- **Refuse to render a drawing whose font lacks the glyphs.** `generate_patent_drawings.py` stops rather than emit boxes for missing characters (`SKILL.md`, last paragraph before step 7). Relevant only if we ever render non-Latin figure labels.

## Anti-slop we are missing

Nothing new. The claim-language rules (no 等, 约, 可以, 优选 in claims) are the patent form of our hedge and vagueness checks. The structure rules are patent-specific.

## Scripts and resources

- `skills/paper2patent/scripts/check_patent_draft.py`: formal checker. Worth reopening for the ERROR/WARN split and the `check_*` layout. I read the function list only.
- `skills/paper2patent/references/quality-checklist.md`: a checklist that separates automated checks from a fidelity audit done claim by claim. The fidelity step (every claim feature points to a paper location) is the same idea as our claim and evidence map.
- `skills/paper2patent/references/patentability-and-disclosure.md`: the disclosure decision table. Read it for the idea, not for the law. The law is specific to China and dated.

## Leave behind

- **Copyright contradiction.** `LICENSE` is MIT. `CLAUSE.md` says the prompt templates are "保留所有权利" (all rights reserved), and it states that its terms carry no MIT force. `LICENSE` and `CLAUSE.md` disagree, so a reuser cannot tell what is granted. Not something we copy.
- **Dated legal claims.** The reference hard-codes a CNIPA order and effective dates (2026-01-01 guideline, 2024-01-20 regulations). Those rot. Our plugin should not state foreign patent or venue rules from memory.
- **Duplicate skill trees.** The same SKILL.md, references, and scripts appear twice. Any drift is silent.
- **Heavy scope.** Patent drafting, drawing rendering, and PDF export are far from a manuscript checker. Only the disclosure question and the notes split carry over.

## Red flags

None seen for injection. `CLAUSE.md` threatens DMCA takedowns against reuse and asks readers to report others. That is a licensing posture, not an instruction to the model. The SKILL.md tells the agent not to store the user's paper or drafts in repository files, which is correct.

## Read

- `skills/paper2patent/SKILL.md` (full)
- `skills/paper2patent/references/quality-checklist.md` (full)
- `skills/paper2patent/references/claims-and-specification-rules.md` (full)
- `skills/paper2patent/references/patentability-and-disclosure.md` (lines 1-60)
- `CLAUSE.md` (full)
- `scripts/check_patent_draft.py` (function list and rule names only, via `st`)

Not opened: `README.md` (54 KB), `CHANGELOG.md`, `evals/`, the remaining references, `generate_patent_docx.py`, `generate_patent_drawings.py`, `export_patent_pdf.py`, `patent_common.py`.

Verdict: low
