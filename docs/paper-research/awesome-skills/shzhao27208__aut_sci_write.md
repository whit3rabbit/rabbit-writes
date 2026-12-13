# shzhao27208/aut_sci_write

URL: https://github.com/shzhao27208/aut_sci_write
Commit: 23c4c4b
License: AGPL-3.0-or-later. Ideas only, no copying.
Category: Skill Suites

## What it is

Aut_Sci_Write (v1.9.0 in its README) is a nine-skill suite for Chinese and English academic work: search (arXiv, PubMed, Web of Science, Elsevier, Springer, Semantic Scholar, OpenAlex), download, PDF extraction, figure extraction, Zotero, review writing, polishing, slides, and HTML. The writing-relevant part is `sci-polish` and `sci-review`. The stated goal of `sci-polish` Stage A is to reduce AI-detector scores, and the rest of the suite is tooling around search and download.

## Worth borrowing

- Replacement direction next to each flagged word. The word table in `sci-polish/references/word-choice-anti-ai.md` pairs each word with what to write instead, such as "significant" with the p-value or the percentage, "several" with the count, and "effective" with a metric. Source: that file, Tier 2 and Tier 3 tables. Our lexicon flags words, and it does not always say what the author should put in their place. Adding a "replace with" column for the academic register is a cheap change.
- Per-document frequency cap for a word that has honest uses. The Tier 2 table gives each word a maximum count per document, such as five for "significant" and one for "obviously." Source: the same file. Our tier-2 and tier-3 scoring uses density, which is close to this. Nothing new in the idea, but the per-word caps are a concrete parameter set to compare against ours.
- Protection zones for a polish pass. Stage A and B never touch LaTeX commands, math, citation and label commands, algorithm blocks, or figure and table environments, and only caption text is editable. Source: `skills/sci-polish/SKILL.md` (Hard Rules 1 and Step 0). Our `--against` guard already counts lost citations, labels, equations, and numbers after an edit, so this is a coverage check rather than a new idea. Confirm that caption text is handled the same way.
- Mark unverified claims inline. A claim the editor cannot verify from the text gets `[PENDING VERIFICATION]` and stays in the output. Source: `sci-polish/SKILL.md` (Hard Rule 5). Our `[MISSING: ...]` marker does the same job, so this confirms the design rather than adding one.

## Anti-slop we are missing

- Replacement-free word flags. Made-up example: "The effect is clearly visible." The fix is a number or a figure reference, not a synonym. Source: `word-choice-anti-ai.md`, Tier 2 "clearly." Our lexicon lacks "clearly," "obviously," "numerous," "various," "groundbreaking," "revolutionary," and "highlight" (checked against `skills/rabbit-writes/scripts/lexicon.json`). Script-detectable, and the honest uses are few. Keep them at P2.
- Count words that should be numbers. Made-up example: "several participants reported fatigue" with no count in the paper. Script-detectable only if the paper has a count to compare against. Source: `word-choice-anti-ai.md`, Tier 2 "several" and "numerous." Model-read otherwise.

## Scripts and resources

- `skills/sci-polish/references/word-choice-anti-ai.md`: three-tier replacement table with per-document caps, one line.
- `skills/sci-polish/references/ai-detection-patterns.md`: pattern library for the scan step. Named in `SKILL.md`, not opened.
- `skills/sci-polish/references/journal-style-db.json`: journal style data. Not opened.
- `skills/sci-review/SKILL.md`: literature-review structure (introduction, method taxonomy, challenges, conclusion) and a rule to replace "significantly better" with measured comparisons, one line.

## Leave behind

- Detector evasion as the goal. `sci-polish` Stage A names GPTZero, Turnitin, and Originality.ai as targets and sets numeric burstiness targets (standard deviation above 8, range of at least 20). That is detector gaming, and our design boundary rejects it. Do not adopt the targets.
- "Perplexity elevation": "unconventional openers" and "introduce unpredictability." This asks the editor to make prose less predictable on purpose. It produces the odd-sounding prose that a reviewer would notice first.
- "Argumentation enrichment": "add depth to claims" and "insert alternative interpretations." Stage A asks the editor to add reasoning the author did not write. That breaks our rule against adding claims or content.
- Fixed per-language tables pulled from another project's detector list. The word table credits a third-party detector's word list, which has its own license and provenance. Check before reuse.

## Red flags

- Institutional access routing. `skills/sci-download/webvpn_crypto.py` rewrites URLs into a university WebVPN proxy using AES-CFB and a default key that is a fixed string (the code names `wrdvpnisthebest!` as the default). `sci-download/SKILL.md` says to export the user's university login cookies for CNKI into `~/.aut_sci_write/webvpn_cookies.json`. This routes downloads through campus access with the user's credentials stored in a local file. It is not an injection, but it touches account credentials and publisher terms, and we should not copy or run it.
- Overstated tool coverage. The README lists nine skills and a Web of Science search route. I did not check whether those routes work or what they send.
- No injection text seen in the files read.

## Read

- README.md (first 40 lines)
- skills/sci-polish/SKILL.md (front matter, Hard Rules, Execution Modes, Step 0, Step 1 Phase A through 1.3)
- skills/sci-polish/references/word-choice-anti-ai.md (first 6,000 characters)
- skills/sci-review/SKILL.md (first 30 lines)
- skills/sci-download/webvpn_crypto.py (header, first 15 lines)
- skills/sci-download/SKILL.md (search hits for WebVPN, login, and cookies)

Not read: sci-search, sci-extract, sci-figure, the rest of sci-polish's Phase B, `polish-dimensions.md`, the remaining download scripts, and the Chinese-language material. Ideas that carry over to English are the replacement table and the protection zones. The Chinese-only parts are the journal style data and the CNKI route.

Verdict: low
