# Zechang-Xiong/chinese-reference-formatter-skill

URL: https://github.com/zechang-xiong/chinese-reference-formatter-skill
Commit: 85ff8fb
License: MIT (LICENSE file)
Category: Reference & Citation Management

## What it is

A skill that verifies a Chinese or English paper title against public metadata, then formats it as a GB/T 7714-style numbered reference plus BibTeX. The formatter is an offline Python script (`scripts/format_reference.py`, stdlib only). Verification is left to the agent's web search.

## Worth borrowing

- **Refuse to format from a title alone.** The workflow says to compare title, authors, year, venue, and DOI across sources before output, and to write a "not found" line when no clear match exists. We already say never to invent a citation. The part worth taking is the explicit fallback: when search is unavailable, the output says verification did not happen rather than calling unverified input confirmed. Source: `SKILL.md`, Workflow and Overview.
- **Conflict rule for arXiv DOIs.** An arXiv-issued DOI identifies the preprint record and must not be attached to the journal or conference version. Our `rabbit-papers` `--lookup` does not check this, and it is the kind of mismatch that gets a citation flagged. Source: `SKILL.md`, Conflict Rules.
- **Stable citation keys.** `bib_key` builds the key from the first author, year, and title slug, then adds a hash of the full title, authors, year, and DOI (`scripts/format_reference.py`, `bib_key`). Two papers with the same first author and year never collide, and re-running the formatter does not rename keys. We do not generate keys today (we read the ones the author wrote), so this matters only if we add an export step.
- **Escape TeX in BibTeX fields, but not in URLs.** `bibtex_escape` escapes the special characters, and URL and DOI fields are written raw (`scripts/format_reference.py`, around the URL handling). A small, correct split.

## Anti-slop we are missing

Nothing new. The repository is a reference formatter. Its prose has no machine-writing patterns to catch.

## Scripts and resources

- `scripts/format_reference.py`: the offline formatter. Read `bib_key`, `bibtex_escape`, and the type tables. Worth reopening for the key scheme only.
- `references/chinese-reference-rules.md`: the GB/T 7714 template list with carrier codes (`[J/OL]`, `[EB/OL]`). Worth reopening if we ever add a Chinese style to `rabbit-writes/references/citations/` (we have `ieee`, `apa7`, `chicago17`, `mla9`).

## Leave behind

- The skill states plainly that it does not fully implement GB/T 7714-2015 or 2025, and it says so in its own SKILL.md. Good honesty, but a template set that is "common numeric templates" is not a standard to cite.
- The script has no network code. The verification step depends entirely on the agent's search tool, so its output quality depends on whatever search the host gives it.
- Chinese-only. The formatting rules, the `等` author convention, and the `[J/OL]` codes do not carry to an English manuscript. This is the Chinese-only part you asked me to separate: the conflict and key ideas above carry over to English. The GB/T template details do not.

## Red flags

None seen. The script imports only stdlib modules and makes no network calls. The README and SKILL.md contain no injection text. It asks the agent to run the formatter via an absolute path, which is normal.

## Read

- `SKILL.md` (full)
- `references/chinese-reference-rules.md` (full)
- `scripts/format_reference.py` (lines 1-140 and 400-440, the name, key, and escape code)
- `README.md` (first 60 lines)

Verdict: low
