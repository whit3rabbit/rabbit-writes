# hanlulong/awesome-ai-for-economists

URL: https://github.com/hanlulong/awesome-ai-for-economists
Commit: e1406b3
License: CC0 1.0 Universal (LICENSE, first words checked against the batch list)
Category: Awesome Lists & Ecosystem Maps

## What it is

A curated list of AI tools, agent skills, MCP servers, papers, and courses for economists, maintained by the OpenEcon team. The README has roughly 250 one-line entries in topical sections. A small Python script in `.github/scripts/` checks the entry format in CI.

## Worth borrowing

- An entry linter for list-style READMEs. `.github/scripts/check_readme.py` enforces four rules that awesome-lint does not: alphabetical order inside each block, a description of 20 words or fewer, a stars badge whose owner and repo match the link exactly, and no repeated entry name. Our `rabbit-readme-improver` has no check for list entries. This helps only if we start auditing awesome lists. Source: `.github/scripts/check_readme.py`.
Nothing else new. The author cut-off for "et al." in this list's Key Papers format is already in our citation references (`apa7.md`, `chicago17.md`, `ieee.md`).

## Anti-slop we are missing

Nothing new. The contributing rules ban superlatives, marketing claims, and usage counts in entries. That is catalog item 19 (promotional language). The "Highlights" block bolds the maintainers' own projects and repeats them. That is self-promotion, covered by items 19 and 50.

## Scripts and resources

- `.github/scripts/check_readme.py`: the entry linter above. Standard library only. Prints one line per problem and exits 1. Reopen only if we add awesome-list support.

## Leave behind

- This is a link directory. Its descriptions are one-liners with no method, so it teaches nothing about writing practice.
- The inclusion rules (50 GitHub stars, 12-month freshness, removal after two years) are policy for this list. They do not transfer to a paper or a skill pack.
- The CI pins `awesome-lint@2.3.0`. That is a dependency choice for this repo, not a writing idea.

## Red flags

None seen. The README puts the maintainers' own tools at the top in bold. That is promotion, not text aimed at an AI reader.

## Read

- `README.md`: all 509 lines, in three reads.
- `.github/scripts/check_readme.py`: all.
- `CONTRIBUTING.md`: all.
- `.github/pull_request_template.md`: all.
- `LICENSE`: first words only, from the batch list.
- Not read: `.github/workflows/lint.yml`, `.github/workflows/links.yml`, `.github/scripts/test_check_readme.py`, `.lycheeignore`, `.gitignore`.

Verdict: low
