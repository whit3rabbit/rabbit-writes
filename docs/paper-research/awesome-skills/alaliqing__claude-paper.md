# alaliqing/claude-paper

URL: https://github.com/alaliqing/claude-paper
Commit: 0af55d0
License: MIT License, Copyright (c) 2026 alaliqing
Category: Reading, Summarization & Q&A

## What it is

A research-paper study plugin for Claude Code, Codex, OpenCode, and a DeepSeek harness. It parses a PDF into metadata and full text, writes study materials (summary, insights, Q&A, code demos), and serves a Nuxt web viewer for the library. The study workflow appears twice: `plugin/skills/study/` and `skills/claude-paper-study/SKILL.md`, a cross-agent copy that says it was generated from the first.

## Worth borrowing

- Explicit truncation flag on parsed text. The parser keeps the complete text in `paper.txt`, keeps only a 50k preview in `meta.json`, and sets `contentTruncated`. The workflow tells the agent not to treat the preview as the whole paper when that flag is set. Our `rabbit-reads` reads full text from its own extractor, so this matters only if an extractor ever returns a preview. Source: `skills/claude-paper-study/SKILL.md`, "Step 1b", and `README.md`, "Features".
- A quick screen before the deep study. The plugin writes a 300 to 500 word overview first, so the reader can decide whether the full study is worth it. Our `rabbit-papers` plan mode asks for a claim, but it has no short screening pass for an unfamiliar paper. Source: `README.md`, "Features".

## Anti-slop we are missing

Nothing new. The plugin text is plain, and the study workflow's prose rules are not in the part I read.

## Scripts and resources

- `plugin/skills/study/scripts/parse-pdf.js`: the parser that writes `meta.json` and `paper.txt`. Not opened. Worth opening only if we need a PDF parser that reports truncation.
- `plugin/hooks/check-install.sh`: first-run hook. It creates `~/claude-papers/` and an index file, and nothing else. Read in full (13 lines).

## Leave behind

- Install path: `npx --yes @zlzliqing/claude-paper@latest install`. It runs the latest published version with no pin, with `--yes` skipping the prompt. Our plugin should not recommend an unpinned `@latest` installer.
- First-run behavior in the study skill: runs `npm install` in the plugin directory and `pip install pymupdf --user`, both unpinned, and writes a `.installed` marker. Dependencies change under the user without a visible step.
- The package tree holds about 3,000 files, most of them vendored `node_modules` inside `plugin/src/web/`. A review of this kind needs the real source separated from the build output, and this repo does not separate them.
- The workflow downloads any PDF URL to `/tmp/claude-paper-downloads/`. Fine for a reader, but it runs on whatever a user pastes.

## Red flags

Not injection, but install-time risk. The unpinned `npx ...@latest` install, the unpinned first-run `npm install` and `pip install`, and the vendored dependency tree all run code from a registry at install or first use. None of this is hidden, and the README states it. I did not run any of it.

## Read

- `README.md` (first 100 lines)
- `skills/claude-paper-study/SKILL.md` (first 120 lines)
- `plugin/hooks/check-install.sh` (whole file)

Not opened: the rest of the study skill, the parser, the viewer, the installer script, the tests, `package.json`.

Verdict: low

Best single idea: a truncation flag on any extracted text, so the workflow reads the full text before it summarizes.
