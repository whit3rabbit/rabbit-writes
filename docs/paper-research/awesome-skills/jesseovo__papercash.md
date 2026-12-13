# jesseovo/papercash

URL: https://github.com/jesseovo/papercash
Commit: a783226
License: MIT (LICENSE file, copyright 2026 Jesse)
Category: Skill Suites

## What it is
A Python CLI skill for Chinese-language thesis work. It searches four bibliographic sources (Semantic Scholar, arXiv, Crossref, Baidu Xueshu), formats DOI citations in GB/T 7714 and APA, checks Word formatting, runs a similarity "pre-check" against retrieved abstracts, and offers a phrase-level "humanize" rewrite. It also builds a static discovery page of new papers from arXiv and Crossref.

## Worth borrowing
- Dated precision for metadata (docs/discovery.md, "date only to year or month, never invent the day"). When a record has only a year or a month, the output keeps only that much. Why it helps us: our `paper_check.py --lookup` and any bib entry we write can fill a month or day that the source never gave. Add a rule that a bib field is copied from the record or left out, and a partial date stays partial.
- Preprints labeled as preprints in the bib type (same doc, "BibTeX uses @misc and the arXiv identifier"). Crossref records are journal articles only. Our checker does not say which entries are preprints. This is small and fits `--lookup`.
- Check wording when no candidate exists (SKILL.md, the `check` bullet). With no retrieved candidates, the tool says "cannot judge" and never implies the text is original. Our `--lookup` already says `unknown` is not a pass, so this confirms the rule rather than adding one.

## Anti-slop we are missing
Nothing new. The "humanize" feature is a set of phrase swaps plus sentence splitting (scripts/lib/features/ai_humanize.py, `_SAFE_REPLACEMENTS`), which our `scan.py --apply-safe` already covers at the same ceiling. The one thing it adds, random first-person asides inserted into a paragraph, is the wrong direction (see Leave behind).

## Scripts and resources
- `scripts/lib/safety.py`, `identify_high_risk_segments` (lines 64 to 102). A regex list for numbers with units, legal clause numbers, statistics, citations, and formulas, used to lock whole sentences from rewriting. Our `verify.py` guard is wider and already checks numbers, links, and facts. Compare, but no port needed.
- `docs/discovery.md`. The feed status states (`stale` when a refresh fails but old data exists, `unavailable` when there is no old data). Only useful if we ever cache search results.

## Leave behind
- The humanize feature is built to lower an AI detector score. SKILL.md says its output does not predict detection results, but the command exists for that purpose (the skill's own description says "降AI率"). Our engine targets matching a voice and removing measurable slop, and it does not aim at a detector. Do not port the detector framing into the docs.
- `_inject_perspective` (ai_humanize.py, lines 266 to 290) inserts a random personal phrase into a paragraph. This adds false first-person claims to academic prose, which is the opposite of guardrail 1.
- The `--allow-modify-protected` flag disables sentence locks behind a typed confirmation. It warns that dosage and statute text can be corrupted. Our guard fails the build on a lost number instead of letting a user turn it off.
- The source list is hard-coded in `scripts/papercash.py` (lines 30 to 60). Cookie-based sources (CNKI, Wanfang) and a Google Scholar proxy turn on when an environment variable holds a cookie or proxy URL. Scraping with a user's cookie is a credential path we should not copy.
- The "AI-use" and "降AI率" framing in the README and SKILL.md is aimed at Chinese thesis submission rules that the venue, not this tool, decides.

## Red flags
- No injection text in SKILL.md, AGENTS.md, or the discovery doc.
- Network use is by design: the search modules call four bibliographic APIs and the discovery build pulls arXiv and Crossref daily through a GitHub Actions cron.
- Local writes: `check` and `humanize` append a log line to `~/.papercash/audit/` with the command, a digest of the input, and its length. The file says it stores no original text. I read the logging function signature and the call sites, not the file contents at runtime.
- The `--allow-modify-protected` flag is an opt-out of the tool's own safeguard. Not malicious, but it is the kind of flag we would not ship.

## Read
- SKILL.md (full)
- docs/discovery.md (full)
- scripts/papercash.py (cmd_humanize, lines 242 to 302, argument and module imports, search source list lines 30 to 60)
- scripts/lib/safety.py (lines 64 to 104, and the audit logging, lines 121 to 203 by grep)
- scripts/lib/features/ai_humanize.py (rewrite_text lines 159 to 180, _inject_perspective lines 266 to 292)
- README.md (headings only)

Verdict: low
