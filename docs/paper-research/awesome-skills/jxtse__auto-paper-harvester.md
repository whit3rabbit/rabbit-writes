# jxtse/auto-paper-harvester

URL: https://github.com/jxtse/auto-paper-harvester
Commit: 4bcb9b5
License: MIT
Category: PDF / OCR / Document Parsing

## What it is

A Python command-line tool, with a local web page, that downloads full-text PDFs for a list of DOIs. It tries open-access sources first (OpenAlex, Unpaywall, Crossref), then a publisher API if the user has a key, then an optional browser step that uses the user's own logged-in Chrome. A bundled Claude Code skill (`paper-download`) lets an agent run it.

## Worth borrowing

- Pace requests per host and keep the pacing across runs. The rate-limit doc sets a minimum gap per host with jitter, daily caps, and a SQLite ledger that reserves each request slot before it is sent. Our `rabbit-papers --lookup` sends one request per citation to Crossref and arXiv. I did not check how it paces them. Source: `docs/RATE_LIMITS.md`, "What it enforces", items 1 to 4.
- Put a site on hold after a block signal, and make the hold length depend on the signal. The doc uses 6 hours for HTTP 429 and 24 hours for a CAPTCHA page. A plain 403 does not trigger a hold, because it usually means "no subscription." Source: `docs/RATE_LIMITS.md`, item 5.
- Do not retry a rate-limited item by another route. A DOI that hit a cap is not passed on to the browser step, since that would defeat the cap. A `--lookup` item that fails on rate limits should stay "unknown" instead of retrying through another index. Source: `docs/RATE_LIMITS.md`, "Failure reasons".
- Report each failure in plain words with a fixed table: no source found, rate limited, bot check, not logged in. Our `--lookup` says `unknown` for an index that did not answer. That is close, but it does not say why. Source: `.claude/skills/paper-download/SKILL.md`, the report table.

## Anti-slop we are missing

Nothing new. The repository is software documentation, and its prose is plain.

## Scripts and resources

- `docs/RATE_LIMITS.md`: the limits and cooldown table. The best part of the repository for us.
- `.claude/skills/paper-download/SKILL.md`: the agent steps and the failure table. Short and clear.
- `auto_paper_download/browser_fallback.py`: the browser step. Not read in full. Opened only for its module docstring.

## Leave behind

- The browser step drives a logged-in institutional session to fetch paywalled PDFs. The README says it only downloads content the user can legitimately access, and the repository does not show how that is checked. Whether it fits a publisher's terms is the user's question. We should not bundle that step.
- Much of the code is publisher-specific selectors. It breaks when a publisher changes its page. The tests I looked at use stubs, not live sites.
- Nothing here applies to writing, citations, or prose.

## Red flags

- `README.md`, line 55, is written to an AI reader: it tells the agent to run `uv tool install git+https://github.com/jxtse/auto-paper-harvester`, run `auto-paper-download skill --install`, and ask the user for a contact email. The user may paste that into an agent on purpose, so it is an install instruction and not hidden text. I note it here and did not act on it.
- `.claude/settings.local.json` is committed. It pre-approves several Bash commands with hard-coded batch file paths and named MCP tools. Local settings do not belong in a public repository. Claude Code reads this file from the project it runs in, so these permissions would apply to anyone who runs the project.
- The browser step acts through a person's logged-in session. The rate caps limit the damage, but the session belongs to the person and their institution.
- No prompt-injection text found in the search.

## Read

- `README.md` (lines 1 to 60, and the install block at line 55)
- `docs/RATE_LIMITS.md` (lines 1 to 50)
- `.claude/skills/paper-download/SKILL.md` (lines 1 to 80)
- `.claude/settings.local.json` (full)
- `auto_paper_download/browser_fallback.py` (lines 1 to 30)
- Searched the tree with `st` for paywall, CAPTCHA, stealth, proxy, and analytics terms. Hits in tests and docs were not all opened.

Verdict: low
