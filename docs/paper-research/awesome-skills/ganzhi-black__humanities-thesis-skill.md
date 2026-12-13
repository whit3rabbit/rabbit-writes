# ganzhi-black/humanities-thesis-skill

URL: https://github.com/ganzhi-black/humanities-thesis-skill
Commit: 9f9c971
License: MIT
Category: Academic Writing & Drafting

## What it is

A Chinese-language skill for humanities and social science theses: topic choice, theory frames, chapter design, close reading, and a 21-rule text checker. It includes a multi-database literature search (OpenAlex, Semantic Scholar, CORE, Crossref, plus CNKI, Wanfang, and Google Scholar scrapers). Its main value is the rule set and the checker, not the search.

## Worth borrowing

- Deterministic checks for argument shape. The checker flags a paragraph with three or more sentences and no connective (L-01), a citation followed directly by a new topic with no analysis (L-03), and a conclusion sentence that lists concepts the body never developed (L-07). L-07 is the one we lack: a term that first appears in Conclusion and nowhere before it is a checkable defect. Our `skills/rabbit-papers/references/discussion.md` says "no new claim, result, or citation appears here" as prose advice only. Source: `scripts/lib/review_rules.py`, `check_argumentation_logic`, and `references/text-review.md`.
- Rule that a model cannot check its own text. The README and `review_rules.py` docstring say rules must be deterministic because a model checking its own draft "checks nothing." We already hold this view (`skills/rabbit-papers/references/review.md` runs in a fresh subagent), so this confirms our design.
- Citation year sanity check (R1-03). A year in parentheses later than the current year is an error. Cheap, and it catches invented dates. Our `paper_check.py` does not check years. Small addition to the `.bib` read path.
- Terminology map (T-01). A concept rendered by two translations is flagged against a glossary file. Our `argument.md` asks for "one name per concept" but nothing enforces it. The glossary approach fits a per-paper glossary file.
- Hard rule that a quoted or paraphrased source needs the author to have read it (R1 to R3). Our `related-work.md` says the same. Their R3 adds one point we lack: do not infer a paper's content from its title.

## Anti-slop we are missing

- Concept-introduced-only-in-conclusion. Example I made up: a Conclusion that names "relational precarity" when no earlier section uses the phrase. A vocabulary-set check can flag it. Source: `review_rules.py`, L-07.
- Strong-claim words with no evidence nearby. "Clearly", "undoubtedly", "self-evident" in a sentence with one argument and no support. Our `patterns.md` has "Confidence calibration" (#27) and "Persuasive authority" but not this specific check. Regex candidates only. The judgment about support needs a model. Source: `review_rules.py`, L-08.
- Quote dumping. A block quotation followed by a new topic. Regex plus paragraph structure can find it. A model is needed to say whether the analysis is missing or merely implicit. Source: `review_rules.py`, L-03.
- Parallel-conjunction paragraph openers across consecutive paragraphs ("Similarly", "Likewise", "Moreover" repeated). We catch single transitions in `patterns.md` #56 but not runs of them across paragraphs. Source: `review_rules.py`, L-02, and `text-review.md`.

## Scripts and resources

- `scripts/review.py` plus `scripts/lib/review_rules.py`: the 21-rule checker. Rule IDs and severities are a usable model for `paper_check.py`. The rules are Chinese-specific (full-width punctuation, Chinese translations of terms), so only the structural ones carry over.
- `references/text-review.md`: the table of rule IDs, dimensions, and boundaries. Its last section lists what regex cannot do (judge argument quality, check citation accuracy against the source). Good boundary text to copy in spirit, not in wording.
- `scripts/lib/review_rules.py` `check_fabricated_references`: the vague-attribution and placeholder rules. Our engine already covers the English form of the vague-attribution phrase.

## Leave behind

- The 21-rule set is partly Chinese-specific, and the Chinese-only rules (full-width punctuation, self-reference terms) do not port.
- The literature search pipeline. OpenAlex, Semantic Scholar, and Crossref are public APIs and our `--lookup` already uses two of them. The rest is a search tool rather than a writing tool, which is outside this plugin.
- Relevance scoring by character bigrams in `scripts/lib/score.py`. Tuned for Chinese titles, and it ranks search results, not claims.
- The stated method "a theory serves the material, the material never serves the theory." It is sound advice for humanities readers, and it is not something a checker can enforce.

## Red flags

These are real and should be read before anyone installs the search tools.

- `scripts/search.py` asks the user to paste a CNKI cookie copied from their browser (`CNKI_COOKIE=...`). That is a live login credential handed to a script.
- `scripts/sources/autocli_fetch.py` reuses the user's logged-in Chrome session to read academic sites. It installs a third-party CLI with `curl ... | sh` from a different repository (`nashsu/AutoCLI`), and its own docstring says it avoids anti-bot blocking. Both are outside this plugin's safety stance.
- `SKILL.md` says CNKI and Google Scholar block automated fetching, so the scrapers work around that. It does not discuss whether site terms allow it. Not verified.
- No hidden instructions or injection text seen in the files read.

## Read

- `SKILL.md` (first 200 lines)
- `references/text-review.md` (full)
- `scripts/lib/review_rules.py` (lines 1 to 100 and 429 to 445, plus grep excerpts around L-03, L-07, and L-08)
- `scripts/search.py` (grep for cookie and autocli calls)
- `scripts/sources/autocli_fetch.py` (first 20 lines)
- `scripts/lib/score.py` (grep only)

Not read: `README.md`, `references/theory-frameworks.md`, `references/terminology-bilingual.md`, `references/formatting-guide.md`, `references/writing-templates.md`, the rest of `SKILL.md`, and the rest of `review_rules.py`.

Verdict: medium
