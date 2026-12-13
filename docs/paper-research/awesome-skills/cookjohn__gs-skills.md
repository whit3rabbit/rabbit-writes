# cookjohn/gs-skills

URL: https://github.com/cookjohn/gs-skills
Commit: df03c99
License: MIT (Copyright 2025)
Category: Literature Search & Discovery

## What it is

Six Claude Code skills and one agent that drive Chrome DevTools MCP to scrape Google Scholar result pages. The skills cover search, advanced search, citing papers via `data-cid`, full-text link lookup, pagination, and BibTeX export to Zotero. It is the English sibling of the CNKI repository in this batch.

## Worth borrowing

Nothing new.

## Anti-slop we are missing

Nothing new.

## Scripts and resources

None worth reopening. `skills/gs-export/scripts/push_to_zotero.py` exists and I did not open it.

## Leave behind

- The README lists Sci-Hub as a full-text source for `gs-fulltext`. We should not point users at that, and nothing in `rabbit-writes` or `rabbit-papers` should adopt it. I saw this in the README only, not in the skill file.
- DOM scraping of Google Scholar breaks whenever Google changes its markup, and the skills pin selectors with no fallback that I saw in the README.

## Red flags

- Sci-Hub named as a full-text route (README, `gs-fulltext`). That is a legal and provenance concern, not an injection. Flagging it for the user.
- No prompt injection seen in the README or the agent file.

## Read

- `README.md` (first 120 lines)
- `agents/gs-researcher.md` (full)

Not read: the six `skills/*/SKILL.md` files, `skills/gs-export/scripts/push_to_zotero.py`.

Verdict: none
