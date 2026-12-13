# cookjohn/cnki-skills

URL: https://github.com/cookjohn/cnki-skills
Commit: 20d65f6
License: none (no license file, so default copyright applies and we copy nothing)
Category: Literature Search & Discovery

## What it is

Ten Claude Code skills and one agent that drive a logged-in Chrome session through Chrome DevTools MCP to search CNKI (China National Knowledge Infrastructure), read journal indexing data, download PDFs, and push citations to Zotero. Chinese-language UI and data, so most of it does not carry over to English writing.

## Worth borrowing

Nothing new.

## Anti-slop we are missing

Nothing new. It is a retrieval tool and has no prose rules.

## Scripts and resources

None worth reopening. `skills/cnki-export/scripts/push_to_zotero.py` is a Zotero Connector client that I did not open.

## Leave behind

- Browser automation against a live commercial site. CNKI's terms and the captcha handling are the user's problem, and the README says so only implicitly.
- No license. We cannot reuse any text from it.
- Chinese-only search syntax (CSSCI, 北大核心 and similar source tags) has no English counterpart.

## Red flags

None seen in what I read. The agent instructs the model to stop at a captcha and ask the user, which is the right behavior. It also says to pace requests, which is a sensible rule for a scraper.

## Read

- `README.md` (first 120 lines, the rest is the Chinese mirror)
- `agents/cnki-researcher.md` (full)

Not read: the individual `skills/*/SKILL.md` files, `skills/cnki-export/scripts/push_to_zotero.py`.

Verdict: none
