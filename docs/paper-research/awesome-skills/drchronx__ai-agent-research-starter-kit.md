# drchronx/ai-agent-research-starter-kit

URL: https://github.com/drchronx/ai-agent-research-starter-kit
Commit: aab1133
License: PolyForm Noncommercial 1.0.0 (non-commercial only, no copying into an MIT plugin)
Category: Discipline-Specific Packs

## What it is
A Chinese-language teaching and deployment kit for using AI agents in research: lecture outlines, slides, homework, prompt banks, and a local library of skill manifests. About 3,260 files, mostly course material and Office documents. Most of it is outside writing.

## Worth borrowing
- Paper card with a per-card verification status. The card carries `verification_status` (unverified, partly verified, verified) and a separate checklist of fields a human must check, such as sample size, DOI, and table values. Why: `rabbit-reads` notes have no status field, so a reader cannot tell a checked note from a drafted one. Source: `教学资料/第02讲_核心文档处理与论文精读/paper_card_template.md`.
- Paste-ready text is kept apart from rewrite material. The card's last section says its sentences are "rewrite material, not final sentences to paste." Why: `rabbit-reads` output is cheatsheets, and a note should not read as citable prose. Same file.
- Publish-time scrub. `SECURITY_CHECK_REPORT.md` records a scrub before release: local absolute paths and the user name replaced with placeholders, key-like examples replaced, and author metadata stripped from Office XML. Why: this repo ships fixtures and sample writing, so a check that fails on `/Users/<name>` paths in shipped text would catch a leak we have not hit yet. Not in `ours.md`, so check `scripts/validate.py` before adding it.

## Anti-slop we are missing
Nothing new. The course text is written in ordinary Chinese, and its tells do not map to our English patterns.

## Scripts and resources
None worth opening again. The `reliability_audit_template.md` covers LLM-labeling kappa, which is a different job from prose checking.

## Leave behind
- Teaching material, not a method. Most files are slides, homework, and templates with empty fields.
- No tests and no checker that runs on the content.
- Vendor and platform references (AMiner, AI4Scholar, Feishu, MCP setup) that date the material and tie it to one toolchain.
- Its own security report says no live keys were found. That is a self-claim, and I did not check it.

## Red flags
None seen in the files I read. The repo is mainly teaching text, and the `.env.example` and `config.example.json` pattern is normal.

## Read
- `README.md`
- `SECURITY_CHECK_REPORT.md`
- `release_build_stats.json` (listed, not opened)
- `教学资料/第02讲_核心文档处理与论文精读/paper_card_template.md`
- `教学资料/第09讲_文本挖掘LLM标注与变量构造/reliability_audit_template.md`
- `零基础教学包/07_示例科研项目模板/AGENTS.md`
- File list of the whole tree (`find`)

Verdict: low
