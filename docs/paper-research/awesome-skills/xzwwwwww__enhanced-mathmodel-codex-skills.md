# xzwwwwww/enhanced-mathmodel-codex-skills

URL: https://github.com/xzwwwwww/enhanced-mathmodel-codex-skills
Commit: 7374c12
License: none (no license file)
Category: Academic Writing & Drafting

## What it is

Eight Codex skills, in Chinese, for writing a mathematical modeling competition paper (CUMCM style) from a problem statement. The pipeline parses the problem, recommends models, writes experiment templates, cleans data, splits the paper into roughly 2,000 "micro-units," merges them into Markdown and Word, and runs a rule-based QA audit. The audit is the part relevant to us.

## Worth borrowing

- A repeated-paragraph check. `quality-assurance-auditor/scripts/audit_paper.py` splits the draft on blank lines, keeps paragraphs of 60 characters or more, and fails the audit when any paragraph appears twice. Our `paper_check.py` checks labels and citation keys for duplicates but not repeated prose, and a generated or pasted draft can repeat a block. Exact-match duplicates are cheap and script-only. Source: `skills/quality-assurance-auditor/scripts/audit_paper.py`, the `repeated` block in `audit_final_text`.
- A missing-image check for Markdown. The same script reads each `![...](path)` link, resolves it against the project root and the output directory, and reports any file that does not exist. Our `paper_check.py` follows LaTeX inputs and missing included files, but I did not find a Markdown image-path check. Source: `audit_paper.py`, `audit_images`.
- An evidence map from scoring point to paper location. Each row names the claim the reader is asked to check, the evidence that supports it, and the section, figure, or table that carries it. Our `argument.md` already has a claim and evidence map, so this is a confirmation, not a new idea. Source: `skills/modeling-paper-rubric-and-model-selector/SKILL.md`, section C.

## Anti-slop we are missing

- Placeholder residue in Chinese, such as "此处插入", "待补充", and "内容生成中." Our `[MISSING: ...]` covers the same job in English, and the repo's list adds the template strings that a generator leaves behind. A future English list would cover residue like "Lorem ipsum" and "Insert figure here." Source: `audit_paper.py`, `PLACEHOLDER_PATTERNS`. This is covered in part by our unfilled-placeholder pattern (#8), so treat it as a list to extend.

Not new, and a warning. The skill tells the author to pad: "允许凑字数" (padding is allowed) and "鼓励使用 ... '万金油'语句" (encouraged to use all-purpose filler such as "综上所述," which means "in summary"). Our filler and transition patterns say the opposite. Do not add any of this to our catalog.

## Scripts and resources

- `skills/quality-assurance-auditor/scripts/audit_paper.py`: the repeated-paragraph and missing-image checks above. Worth opening again. Its keyword checks for "baseline" and "validation" are weak, noted below.
- `skills/quality-assurance-auditor/references/qa_checklist.md`: the required-items checklist for a modeling paper, with a list of high-risk failure signals. The signals are useful, such as "a model named with no variables, formula, objective, or steps" and "figures used only for EDA with no link to a conclusion." Those are reading checks, not scripts.

## Leave behind

- Pads on purpose. Padding advice is the first thing to remove. Several templates also count target lengths per sentence, which invites filler.
- Presence checks on single keywords. The QA script passes a paper that says "baseline" or "validation" once anywhere. It is a keyword check dressed as a gate, and the README admits that QA "only checks structure."
- "Zero interaction" orchestration: the orchestrator tells the agent not to ask the user before it runs the full pipeline. That conflicts with our rule that a paper's author decides claims and content.
- Hardcoded Windows paths for one user (`c:\Users\...`) in the workflow skill.
- The micro-unit generator writes paragraphs from a template with placeholders, so most of the text is boilerplate. The offline generator's output was not opened, and I do not describe what it writes.
- The memory keeper compresses a working notes file to under 100 lines on a fixed rule, and archives by hand. That is a workflow for one agent's session state, and this repo does not need it.

## Red flags

- Network activity: the optional data step calls another skill (`authoritative-data-harvester`) to fetch external data into `crawled_data/`. I did not open that skill, so I do not know what it fetches or from where.
- The orchestrator is written to run a full pipeline without asking, and the QA step only blocks on the checks listed. Not an injection, but a design choice to keep out of our tools.
- No injection text found. The skills address only their own agent, with workflow instructions.

## Read

- README.md (full)
- skills/quality-assurance-auditor/SKILL.md (full)
- skills/quality-assurance-auditor/references/qa_checklist.md (full)
- skills/quality-assurance-auditor/scripts/audit_paper.py (first 220 lines)
- skills/paper-micro-unit-generator/SKILL.md (full)
- skills/paper-workflow-orchestrator/SKILL.md (full)
- skills/modeling-paper-rubric-and-model-selector/SKILL.md (full)
- skills/context-memory-keeper/SKILL.md (full)

Verdict: low
