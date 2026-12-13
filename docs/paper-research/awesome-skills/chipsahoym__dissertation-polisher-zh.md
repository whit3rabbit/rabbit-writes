# chipsahoym/dissertation-polisher-zh

URL: https://github.com/chipsahoym/dissertation-polisher-zh
Commit: e88ee2b
License: MIT per the batch list. The README says (in Chinese) that the project follows the license of its upstream project. I did not open LICENSE or trace that upstream chain.
Category: Writing Quality & De-AI

## What it is
A Chinese-language Claude skill for polishing Chinese computer science PhD theses. It reads PDF, DOCX, or LaTeX, checks 44 AI-pattern items plus thesis-format rules from a Peking University writing guide, and writes a per-chapter Markdown review. It is adapted from humanizer-zh, which is adapted from blader/humanizer.

## Worth borrowing
English-carrying (these work in any language):
- Abbreviation discipline. Expand an abbreviation once at first use, then use one short form everywhere. Flag "SRM" alternating with "SRM model". Script-checkable: find each "Full Name (ABBR)" and flag earlier or later uses of other forms. Source: SKILL.md, B21 and the error list in section 4. I found no acronym logic in `paper_check.py` or `rwlib`, so this is a real gap for `rabbit-papers`.
- Term table across chapters. List each key term with every rendering it gets and flag the variants. Source: SKILL.md, B8 and step 4. Our `argument.md` asks for one name per concept, but nothing builds the table. Useful for long theses, low for short papers.
- Figure references. Ban relative position words ("the figure above", "the table below") and require numbered references. Script-checkable. Source: B7. A grep of our scripts and references found no such check.
- Borrowed-figure attribution. A figure taken from another paper needs a source line in its caption. The author's own comparison plot does not, even when it shows baseline outputs. Source: B7 and section 8. Our `figures-tables.md` says nothing about reused figures.
- Venue name consistency in the bibliography. One venue form across all entries. Source: B10. `bib.py` checks required fields, but I found no check that the same venue is written two ways.

Chinese-only, do not port: 我们 ban, 本文 and 本章 scope words, the no-punctuation rule for Chinese captions, 首先/其次/最后 ordering, Chinese thesis margins and font sizes, and the 摘要 character band.

## Anti-slop we are missing
- Scope drift in chapters, where "this thesis" stands in for "this chapter" (B2, B27). An English form exists in a single-author thesis. A script cannot tell the two scopes apart, so it would be a model-read check.

## Scripts and resources
- `SKILL.md` (root): the full rule set and the report template in sections 10 and 12. Worth reading again only for the abbreviation and figure rules.
- `codex/dissertation-polisher-zh/SKILL.md`: a second copy of the rules that uses `pdftotext` and `rg`. Not needed.

## Leave behind
- The example rewrites invent numbers and a citation. Examples: "在 PSNR 指标上达到 32.5dB" and "Zhang 等人[12]的实验表明该方法在 CIFAR-10 上达到 95.3% 的准确率". The fix for a vague claim is to add a figure the author may not have. That breaks our guardrail 1, which says never invent a number or citation and write `[MISSING: ...]` instead.
- The 7-dimension score (70 points) has no stated basis. Our engine states no score on purpose.
- Its "only report problems that exist" rule is sound, but 44 plus 36 plus 17 rules make a long list that a reader must triage.
- Its suggested mechanical route for DOCX writes to `/tmp`. Minor.

## Red flags
- None seen. No injection text, no network calls in the files I read. It only reads input files and writes a report.
- The invented example figures above are the closest thing to a fabricated claim.

## Read
- `SKILL.md` (root), full.
- `README.md`, full.
- `codex/dissertation-polisher-zh/SKILL.md`, first 40 lines only.
- Not read: `LICENSE`, `codex/.../agents/openai.yaml`, `.gitignore`.

Verdict: low
