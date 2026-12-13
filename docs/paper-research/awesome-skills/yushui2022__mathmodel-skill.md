# yushui2022/mathmodel-skill

URL: https://github.com/yushui2022/mathmodel-skill
Commit: 458eb99
License: MIT (LICENSE file, Copyright 2026)
Category: Discipline-Specific Packs

## What it is

A pipeline of agent skills for writing a mathematical modeling competition paper (CUMCM style) from a problem statement. It runs stages S0 to S8: problem analysis, modeling code, an evidence gate, outline, chapter drafts with audits, assembly, a global rewrite, and a formatted Word and PDF. Most of the content and all of the section labels are in Chinese. The writing-relevant part is `paper-formal-writer`, which binds numbers in the prose to machine-readable metric records.

## Worth borrowing

- Numerical claim bindings. Every key result sentence has a sidecar file that lists the metric ID, the quoted sentence, the value, the unit, the transform, and an assertion strength. The audit checks that each quote is a complete visible sentence, that the value matches the recorded metric, and that the assertion never exceeds the strength recorded for the run. Why it helps us: our `paper_check.py` flags a number the body never states, and `verify.py` checks that edits keep numbers, but nothing ties a number in prose to the record that produced it, with its unit and split. This is the mechanical version of our strength ladder. Source: `skills/paper-formal-writer/references/metric-claims.md` (Write And Bind, Audit).
- Hash-bound sidecars. The claims file stores the SHA-256 of the exact Markdown bytes. Any change to the draft makes the sidecar stale, and reusing a stale sidecar fails. Why: our `--against` guard compares two files, but nothing stops a PASS from surviving an edit. Source: same file, "Write And Bind" and "Assembly".
- A global rewrite that must differ from the assembled draft. The skill rejects a final source that is a plain copy of the assembled draft. Why: a merge step can pass a check while doing no editorial work. Source: `skills/paper-formal-writer/SKILL.md` ("Assemble And Revise").
- A stale-pass rule. Any change to evidence, plan, a draft, assembly, or the final source invalidates every downstream PASS. Why: this is what our verify steps lack at the file level. Source: same file, last paragraph before "Word And S8".
- A figure paragraph shape. A lead sentence that says why the figure is there, then the figure, then an explanation, then a sentence that ties back to the conclusion. Source: `skills/paper-formal-writer/references/figure-table-writing-rules.md` (图表引用, the four-part template). Our reference says to reference each figure at the sentence that needs it, and does not give a shape.
- Do not write a conclusion from evidence that is not ready. The writer checks an evidence status first, and a non-ready status blocks any final claim. Source: same file, last line. This is a gate, while our `[MISSING]` marker is a manual flag.

## Anti-slop we are missing

- Number-swapped paragraphs written only to reach a length target. The file says to avoid them. Our paragraph-reshuffle notes may already cover this, so check before adding. Example I made up: two paragraphs that differ only in the figure value. Source: `skills/paper-formal-writer/SKILL.md` ("Writing Standard").
- Implementation language in body prose. The skill keeps reproduction paths and tool names in the appendix. Example I made up: "the script loads results.csv" in the Results section. A phrase list can catch file extensions and tool names in body text. Source: same file, "Writing Standard".
- Unsupported optimality wording. The audit flags phrases that claim an optimum with no verification record. Example I made up: "the globally optimal schedule" with no solver certificate. A phrase list catches it, but the verification itself needs the run record. Source: `skills/paper-formal-writer/references/metric-claims.md` (Write And Bind).

## Scripts and resources

- `skills/paper-formal-writer/references/metric-claims.md`: the binding contract, the most useful file here. Read it before designing a claims sidecar for `rabbit-papers`.
- `skills/paper-formal-writer/references/figure-table-writing-rules.md`: the figure paragraph shape.
- `skills/quality-assurance-auditor/SKILL.md`: a checkpoint model with PASS or FAIL, a 0 to 100 score, and a fix list. Read only the first 70 lines. The score has no stated basis, so skip it.

## Leave behind

- The whole chain is CUMCM-specific: 14,000 characters, an 18-page floor, and a Chinese section numbering. The file calls these project defaults and not contest rules, which is honest, but it means the numbers are not ours to reuse.
- The workflow has 9 stages, a guard script, memory files, and a router. That is far more machinery than a single prose check needs.
- The solver-certificate path needs a specific solver adapter. Without it, the optimality claim has no evidence type to bind to.
- The audit score is a number with no published basis.
- The skills need Python 3.11 or 3.12, LibreOffice for rendering, and several packages. That is a heavy install for a writing plugin.

## Chinese-only versus carries over

Carries over to English: the claim binding, the hash-bound sidecar, the stale-pass rule, the copy-check on the global rewrite, the figure paragraph shape, and the evidence-status gate. None of these depend on the language.

Only works in Chinese: the split labels (训练集, 测试集, 验证集, 全样本), the sentence-level Chinese rules for the figure template, and the CUMCM section numbering. An English version would need its own split labels, which is a simple change.

## Red flags

None seen in the files I read. The skill text tells the agent to resolve a placeholder path and run its own scripts from the project root. That is the skill's normal operation, and it runs local scripts that the user installs on purpose. I did not open those scripts, so I cannot say what they do.

## Read

- `skills/paper-formal-writer/SKILL.md` (full)
- `skills/paper-formal-writer/references/metric-claims.md` (full)
- `skills/paper-formal-writer/references/figure-table-writing-rules.md` (full)
- `skills/quality-assurance-auditor/SKILL.md` (first 70 lines)
I did not open `examples/cumcm2024-b-demo/` or any Python script.

Verdict: high
