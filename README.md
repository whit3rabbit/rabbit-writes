<div align="center">

<img src="assets/rabbit_writes.png" alt="rabbit-writes logo" width="600">

# rabbit-writes

Write and edit in **your** voice, not a chatbot's.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![CI](https://github.com/whit3rabbit/rabbit-writes/actions/workflows/ci.yml/badge.svg)](https://github.com/whit3rabbit/rabbit-writes/actions/workflows/ci.yml)

</div>

Agent skills that strip machine-writing patterns from prose and hold it to a voice profile built from how you write.

## Install

```bash
npx skills add whit3rabbit/rabbit-writes --skill '*'
```

Install all seven. They call each other and share the engine and voice profiles inside `rabbit-writes`. The scripts need Python 3.9 or later and nothing else.

Claude Code users can install it as a plugin instead, which also adds its hooks and output style:

```bash
claude plugin marketplace add whit3rabbit/rabbit-writes
claude plugin install rabbit-writes
```

## Skills

- **rabbit-writes**: drafts, converts, de-slops, or audits prose against your voice profile.
- **voice-setup**: builds, measures, edits, blends, or switches voice profiles. Run this first.
- **rabbit-readme-improver**: drafts or audits a README against patterns measured from 100 trending GitHub repos.
- **rabbit-rewrites**: applies the flagged fixes through a small local model, so the document never leaves the machine.
- **rabbit-reads**: distills a book, paper, or thesis into per-concept cheatsheets.
- **rabbit-agents-md**: audits and restructures AGENTS.md and CLAUDE.md memory files.
- **rabbit-papers**: plans, drafts, audits, and reviews a research paper in LaTeX or Markdown.

## Credits

The engine merges ideas from seven open-source humanizer skills, and `rabbit-papers` borrows ideas from five paper-writing skills. [docs/COMPARISON.md](docs/COMPARISON.md) and [docs/paper-research/SOURCES.md](docs/paper-research/SOURCES.md) name each one and what came from it.

## License

MIT. See [LICENSE](LICENSE).
