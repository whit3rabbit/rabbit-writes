# fuhaoda/stats-paper-writing-agent-skills

URL: https://github.com/fuhaoda/stats-paper-writing-agent-skills
Commit: 15a82d0
License: CC0 1.0 Universal (public domain dedication)
Category: Academic Writing & Drafting

## What it is

One Codex and Claude-style skill, `stat-writing`, for LaTeX statistics manuscripts. It drafts front matter, audits a manuscript, and writes reviewer reports, response letters, and book scaffolds. Three Python scripts run regex heuristics over a `.tex` and `.bib` file. The guidance is generic and aims at a journal of data science profile.

## Worth borrowing

- A hard-coded figure or table number in prose is flagged, and the fix is a `\ref`. Our `paper_check.py` reports undefined and unused labels but does not catch a typed "Figure 2" or "Table 3." A regex on `(?<!\\)(Figure|Table|Section|Equation)\s+\d+` in prose finds it, and the rule is in the repo at `scripts/check_tex.py` (`MANUAL_REF_RE`). Our `figures-tables.md` says to reference every figure in the text but has no check for the typed number. This one is worth adding.
- A raster figure warning. The repo flags `\includegraphics` of a bitmap file in a review draft, and the style guide asks for vector formats for line art. We say "export vector formats" in `figures-tables.md` but nothing checks the file extension. Source: `skills/stat-writing/scripts/check_tex.py`, the raster image warning, and `references/31-general-style.md`.
- Keyword checks: a count range, alphabetical order, and no repeated title terms. This is a small form check for a front-matter form, and it sits beside our abstract checks. Source: `scripts/check_tex.py`, `analyze_keywords`.
- An abstract checklist returned with the draft: sentence range, no citations, no math, and the list of slots it must cover. Our `forms/abstract.md` uses word bands and slots, so the checklist format is the only new idea here. Source: `references/11-abstract.md`, "Compliance checklist."

## Anti-slop we are missing

- "data is" and "data was" as singular. The repo flags it with a regex and the note says plural "data are" is the norm in many statistics styles. This is a usage check, not a pattern from slop writing, and it depends on the register. Example: "The data is clean and complete." Script detectable. Source: `references/32-english.md`, the script check list.
- A bare "significant" with no "statistically" nearby. The repo's rule is that "significant" must mean statistical significance, and otherwise it should be replaced. Our `tier3` list scores "significant" at density, but nothing checks for the missing "statistically" qualifier. A proximity regex would do it, which makes this a small gap rather than a new pattern.

## Scripts and resources

- `skills/stat-writing/scripts/check_tex.py`: manual figure references, raster images, abstract sentence count, keyword rules, and "data is" flags. Worth opening again for the two checks above.
- `skills/stat-writing/scripts/check_bib.py`: not opened. The README lists its checks (cited-but-missing keys, unused entries, page ranges, duplicate DOIs, literal "et al." in authors). Our `paper_check.py` already covers missing and unused keys, so this only matters for the DOI and "et al." checks.

## Leave behind

- The heuristics say they "do not compile LaTeX" and they are regex-only. The README is candid about this, but the abstract sentence count is a crude proxy, and it fires on "Dr." and "e.g." in the middle of a sentence.
- The JDS (Journal of Data Science) profile is one venue's rules, hardcoded into the skill. Our rule is that venue rules outrank the skill and come from the call for papers, which this skill does not follow.
- The bundled templates and the book-manuscript scaffold are out of scope for us.
- The "copy/paste prompt patterns" and the Codex install path add nothing we do not already have.
- The advice "Never invent results or citations" is right, and it is also the first line of our guardrails, so there is nothing to borrow there.

## Red flags

None seen. The skill has no text addressed to an AI reader that asks for an action outside its workflow, and the scripts use only the standard library (no network calls in the parts I read). I did not open `install.sh`, which writes files into the agent's skills directory when run, so I did not run it or describe it.

## Read

- README.md (full)
- skills/stat-writing/SKILL.md (full)
- skills/stat-writing/references/31-general-style.md (full)
- skills/stat-writing/references/32-english.md (full)
- skills/stat-writing/references/11-abstract.md (full)
- skills/stat-writing/references/40-bibtex-natbib.md (full)
- skills/stat-writing/scripts/audit_paper.py (full)
- skills/stat-writing/scripts/check_tex.py (first 200 of 492 lines)

Verdict: low
