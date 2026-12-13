# yanlin-cheng/skill-thesis-writer

URL: https://github.com/yanlin-cheng/skill-thesis-writer
Commit: 0d35ef1
License: Mulan Permissive Software License v2 (木兰宽松许可证), a permissive license (`LICENSE`)
Category: Academic Writing & Drafting

## What it is

A Chinese-language thesis writing skill for undergraduate and graduate students. It covers topic framing by discipline (engineering, psychology, education, management), GB/T 7714-2015 reference formatting, statistical table generation, a quality checker, and an "AI trace removal" module. The writing guides are long. The scripts are small and mostly regex.

## Worth borrowing

- Discipline-specific required sections as a table: for each field, the expected chapter order and the special requirement (for example, a common-method-bias test for management, an ethics statement for psychology). Source: `SKILL.md`, the "学科特征匹配" table. We have no per-discipline section list, only venue rules. A short table in `skills/rabbit-papers/references/packs/` (one file per field, like our `cs-ml.md`) would fit.
- Common-method-bias and reliability reporting as explicit checklist items for survey studies (Cronbach alpha, construct validity). Source: `references/management_guide.md` and `references/psychology_guide.md`, which I only sampled. Our `evaluation.md` has uncertainty reporting but no instrument-reliability item.
- Reference formatter for GB/T 7714-2015. Source: `scripts/format_references.py` and `references/gbt7714_spec.md`. Our citation styles are in `skills/rabbit-writes/references/citations/` (ieee, apa7, and two others). A Chinese national standard is not one of them. Only relevant if we have Chinese-language users, and the rule file is the part to read.

## Anti-slop we are missing

Nothing new that a script can detect. The "降AI味" tool in `scripts/ai_humanizer.py` works on connectives, and our engine already flags the same family as a tell, as described under Leave behind.

## Scripts and resources

- `scripts/quality_checker.py`, `check_writing_style`: flags colloquial words over three uses, absolute claims such as 证明了 ("proved"), and a high share of sentences over 100 characters. The absolute-claim check is the same idea as the absolute-claim words our lexicon already covers in English. Chinese word lists only.
- `scripts/format_references.py`: GB/T 7714 formatting. Worth a look only if we add a Chinese citation style.
- `references/writing_standards.md`: a standards summary. Not read in full.

## Leave behind

- `CONNECTIVE_ALTERNATIVES` in `scripts/ai_humanizer.py` swaps each connective for alternatives in round-robin order (for example, 此外 becomes 无独有偶, then 与此同时, and so on). That is synonym cycling, which our `patterns.md` #44 names as a tell in its own right, and it does not change what the sentence says.
- `_add_hedging` in the same file rewrites 证明了 to 一定程度上证明了 and 表明了 to 初步表明了 by plain string replacement, with no check on the evidence. That silently weakens or strengthens a claim, which our guardrail 2 forbids without the author's yes.
- `generate_critical_insertion` picks a random template and returns a sentence to insert. A critical sentence chosen at random is content the author did not write and the evidence may not support. Our guardrail "never add a claim, number or citation" rules this out.
- The limitation templates in `references/ai_humanization_tech.md` section 2.5 are fill-in sentences with placeholders such as {N}. A limitation pasted from a template is boilerplate, and our `discussion.md` asks for limitations that could change the conclusion.
- The passive-voice target of at least 60 percent for engineering theses (`SKILL.md`, "工科用被动语态(≥60%)") is a numeric style quota with no source. The `_calculate_passive_ratio` function measures the same thing. Our engine measures style against the author's own profile, not a quota.
- The `_adjust_rhythm` function splits any sentence longer than 50 characters at Chinese commas, with no check on the clause structure. Mechanical, and it can break a clause the sentence needs.
- `_enhance_discipline_style` is a stub. It returns the input unchanged, so the discipline-specific rewriting it claims to do does not run.

## Red flags

None seen. I searched the docs for language about getting past AIGC detectors and found none. A grep of `scripts/*.py` finds no network, subprocess, or socket calls. No hidden instructions or injection text seen in the files read.

## Read

- `SKILL.md` (lines 1 to 80, plus grep for the discipline table and the humanizing rules)
- `references/ai_humanization_tech.md` (lines 1 to 20, 222 to 232, and the section headings)
- `scripts/ai_humanizer.py` (lines 1 to 60, 257 to 338, and the function list)
- `scripts/quality_checker.py` (lines 246 to 286, and the function list)
- `scripts/format_references.py` (grep for the function list only)
- `references/management_guide.md`, `references/psychology_guide.md` (headings and grep for reliability and bias terms only)
- `LICENSE` (first 5 lines)

Not read: `README.md` (548 lines), `references/writing_standards.md`, `references/guides/`, `scripts/generate_stat_table.py`, `assets/templates/`.

Verdict: low
