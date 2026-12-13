# yezery/aigc-down-skill

URL: https://github.com/yezery/aigc-down-skill
Commit: dc47917
License: MIT (LICENSE.txt, 2026 cangtianhuang)
Category: Writing Quality & De-AI

Chinese-language repository. Ideas that carry over to English come first, and Chinese-only ideas follow separately.

## What it is

A Chinese-language skill for lowering the AI-content detection score of Chinese bachelor and college theses. It defines about 16 patterns, a hard-constraint table checked per document or paragraph, a three-step workflow (extract flagged paragraphs from a CNKI or VIP report, output a risk report, rewrite after the user confirms), and a self-scored rubric out of 60. The README credits a Chinese academic humanizer fork.

## Worth borrowing (carries over to English)

- Hard caps per document or paragraph, checked before output. Examples from the repo: at most two AI-favourite words per paragraph, one summary sentence per document, five bold spans per document. Our catalog reports counts but has no cap table. File: SKILL.md, "强制硬约束" table.
- Cap on paragraphs opening with a theory name (20 percent of paragraphs). An English analogue, "Based on X theory," is a countable opener. File: SKILL.md, pattern 1 and hard constraint 4.
- Named rubric dimensions for a rewrite (directness, rhythm, authenticity, information density, scholarly norms, detection resistance). Scores are self-assigned and unvalidated, so use only the dimension names. File: SKILL.md, "质量评分".
- Contrary idea to weigh: keep 2 to 3 mild AI traces per thousand words on purpose, so the text does not look uniformly clean. Our target is zero, so this needs a measurement before we accept it. File: SKILL.md, "噪声保留原则".

## Chinese-only (does not carry over)

- The 理论起笔 pattern (opening a paragraph with 依据 or 基于 plus a theory name). The English phrasing differs.
- Four-character parallel phrases and 对仗 checks. No English counterpart.
- The word list (深刻揭示了, 具有重要意义, 综合运用, 不可或缺) and closers (此案例印证了, 综上所述, 由此可见).
- Punctuation rules for Chinese typography.

## Anti-slop we are missing

- Per-document caps on named phrases, as above. Deterministic count. Made up, English: "In conclusion," once in each section. File: SKILL.md, hard-constraint table.
- Most English equivalents (vague attribution, filler, generic closers) are already in our catalog. Nothing new there.

## Scripts and resources

None. The repo is one SKILL.md and one README.

## Leave behind

- The stated goal is lowering a detector score on one platform. Using a writing-pattern list to pass a detector inverts what a writing tool is for.
- The 11 percent figure in the README (down from over 50 percent) comes from one author's experiment with no method and no sample size.
- Rewrite examples add specific citations and numbers the author never gave (a 38-study meta-analysis in one example). That is the invented-specifics failure our rewrite rules forbid. Do not copy the style into prompts.
- The 60-point rubric and its thresholds (54 and up is ready to submit) are unvalidated.

## Red flags

None seen. No network calls, install steps, or text aimed at an AI reader beyond the workflow. The detection-passing goal is noted under Leave behind, not as an injection.

## Read

- SKILL.md (full, 537 lines)
- README.md (full)
- LICENSE.txt (first lines)

Verdict: low
