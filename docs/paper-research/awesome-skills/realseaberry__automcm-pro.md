# realseaberry/automcm-pro

URL: https://github.com/realseaberry/automcm-pro
Commit: 90c4727
License: MIT (LICENSE file, Copyright 2026 RealSeaberry)
Category: Discipline-Specific Packs

## What it is

An agent pipeline for mathematical modeling competitions (CUMCM and MCM/ICM). It runs problem analysis, modeling, verification, sensitivity analysis, LaTeX writing, and compilation under a gated SOP with checkpoints. Most of the text is in Chinese. The writing-relevant parts are the AI-use disclosure generator, the anonymity gate, and the writing self-check in the CUMCM skill.

## Worth borrowing

- Generate the AI-use disclosure from the work log, never from memory. The script builds a standalone disclosure from `worklog.md`, in the contest's required sections, and it never inserts the text into the paper. The README says declaring AI use is a deliberate manual decision. Why it helps us: `rabbit-papers` guardrail 5 covers venue rules but not how to produce the disclosure, and our agent already keeps an audit trail. Source: `README.md` (官方格式合规, and the `scripts/ai_usage_doc.py` entry) and `CHANGELOG.md` (the ai_usage_doc entry).
- A worked disclosure record. The demo file lists the tool name and version, the date, the stages where it was used, the pipeline mode, and an excerpt of the interaction log. Why: a concrete shape for the disclosure that our skill can copy in our own words. Source: `demo/2025A/CUMCM_Workspace/output/AI工具使用详情.md`.
- A heuristic anonymity gate. `quality_gate.py anon-check` matches self-referential phrases and labeled fields, and it runs in the launch check. Why it matters: our `references/packs/cs-ml.md` says the checker does not look for double-blind leaks. A phrase gate for "in our previous work" and author-name fields would fill that gap. Source: `README.md` (官方格式合规) and `CHANGELOG.md` (anon-check entry).
- Prohibitions on unverified claims. The SOP forbids citing a model result before its verification script passes, and forbids saying "verified" when the code has not run. Why: our guardrail 1 covers invented numbers but not verification claims. Source: `AutoMCM_SOP.md` (7. 绝对禁止清单, items 2 and 6).

## Anti-slop we are missing

- Colloquial process words in a paper. The writing check replaces "ran it once" and "it seemed to work" with "numerical experiments verified" and "solution results show." Example I made up: "We tried a few settings and it seemed to work." A phrase list can catch "tried" and "seemed" in Methods and Results. Source: `.claude/skills/cumcm-master/SKILL.md` (写作禁止项, "禁止口语化").
- Unescaped LaTeX specials and unmatched `\begin` and `\end` pairs. This is a mechanical build check, not an AI tell. A script can do it fully. The CUMCM skill lists these as checks after each chapter. Our `paper_check.py` covers citations, labels, and included files, and I did not confirm whether it checks environment pairing. Source: `.claude/skills/cumcm-master/SKILL.md` (4.3 写作自我反思清单).

## Scripts and resources

- `scripts/ai_usage_doc.py` (named in README and CHANGELOG, not opened): the disclosure generator.
- `quality_gate.py anon-check` (named in README and CHANGELOG, not opened): the anonymity gate.
- `AutoMCM_SOP.md` section 7 (绝对禁止清单): the list of absolute prohibitions. Worth reading for the verification rules.

## Leave behind

- Automatic self-approval. In the AP mode, the AI reviews its own checkpoint and advances without a human. The SOP says so directly. We should not copy a gate that the same agent passes.
- The pipeline is built to produce a full competition paper with little human input. The README tells the user to own the independence rule, but the design still makes a finished paper the default outcome.
- The disclosure rules cite a 2025 trial regulation in Chinese, and the MCM format is COMAP's. Neither is current for us, and our guardrail 5 says the venue's own current rules win.
- The Los Alamos exploration layer, the RAND Delphi step, the Skunk Works mode, and the Lean addon are out of scope for writing.

## Chinese-only versus carries over

Carries over to English: generating the disclosure from the work log, the worked disclosure record, the anonymity phrase gate, the verification prohibitions, and the environment-pairing check.

Only works in Chinese: the phrase list for colloquial Chinese process words, the CUMCM section list, and the regulation citations.

## Red flags

None seen in the files I read. The README includes a disclaimer that the tool is for study and that competition teams must work independently. That is a usage note, not an instruction to the agent.

## Read

- `AutoMCM_SOP.md`: the outline, lines 308 to 316 (Phase 5), and lines 351 to 365 (prohibitions)
- `.claude/skills/cumcm-master/SKILL.md`: lines 166 to 175 and 227 to 250, plus a grep for writing rules
- `README.md`: lines 274 to 282 and 812 to 826
- `CHANGELOG.md`: lines 178 to 186 and 213 to 218
- `demo/2025A/CUMCM_Workspace/output/AI工具使用详情.md` (first 1800 characters)
- `LEAN_GATE_DESIGN.md` (first 12 lines)

I did not open the Python scripts, the auto-mcm skill (1146 lines), or the 2020 demo.

Verdict: medium
