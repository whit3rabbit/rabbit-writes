# onireimu/ageaf

URL: https://github.com/onireimu/ageaf
Commit: 2c8ab76
License: MIT (`LICENSE`)
Category: Academic Writing & Drafting

## What it is

A Chrome extension that adds an agent panel to Overleaf and sends requests to a local Node host, which runs Claude Code, Codex CLI, or a bring-your-own-key model. Features: inline LaTeX edits as reviewable change cards, a rewrite-selection action, a compile-error fixer, a citation audit, and a notation checker. Most of the code is UI and runtime plumbing. The writing-relevant part is the notation checker and the compile fixer.

## Worth borrowing

- Deterministic notation checker across a multi-file LaTeX project. It reads `.tex`, `.sty`, `.cls`, and `.md` files and reports an acronym with two expansions (high), an acronym used before its first definition (high), a full expansion repeated after the acronym exists (medium), a symbol defined with two meanings (high), and term drift, meaning variant formatting of one canonical term (medium). Source: `host/src/workflows/notationConsistency.ts`, `buildAcronymFindings`, `buildSymbolFindings`, and `buildTermDriftFindings`. Our `skills/rabbit-papers/references/argument.md` asks for "one name per concept, the same in the abstract, the figures, and the tables," and nothing checks it. This is the check to build. It fits in `paper_check.py` because `paper_check` already follows `\input`.
- Symbol definitions taken from prose. The extractor matches sentences of the form "Let $x$ denote ..." or "where $x$ is ...", then flags one symbol given two meanings anywhere in the project. Simple and it catches the common bug. Its regex only covers those two phrasings, so it misses definitions in tables and captions. Source: `extractSymbolOccurrences` in the same file.
- Compile log as input. The fixer takes the LaTeX compile log and the selection. Our `paper_check.py` reads source only. Parsing the `.log` for undefined references and citations is a deterministic cross-check against our own resolver, with no model needed.

## Anti-slop we are missing

Nothing new. The only prose-level idea is the humanizer step in `SYSTEM_PROMPT_FULL.md` (a "Humanizer Integration" section that calls an external `/humanizer` skill), and that skill's 24 patterns are already in our `patterns.md`.

## Scripts and resources

- `host/src/workflows/notationConsistency.ts`: the checker. Its finding builders (lines 432 to 660) were only sampled, see Read.
- `host/test/notation-consistency.test.ts` and `host/test/notation-consistency-excludes-bib.test.ts`: tests for the checker. The second one name says `.bib` content is excluded from the scan, which our checker should also do, since bibliography keys and titles would produce false acronyms.
- `host/src/workflows/fixCompileError.ts`: builds the fix prompt from the selection, the surrounding text, and the log. Only the prompt shape is worth a look.

## Leave behind

- The compile fixer returns a model-written replacement of the selection, with no check that labels, citations, and math survived. Our `--against` guard in `rabbit-papers` does that check, and this workflow lacks it. A fix should always run through a guard.
- The command gating in `host/src/runtimes/claude/safety.ts` is a user-editable regex or substring blocklist. It stops listed strings, not actions, and the runtime runs with `permissionMode: 'default'`. Do not rely on it as a sandbox.
- Vendored third-party skill trees under `public/skills/` (for example, a citation-management set and an ML paper-writing set). Their licenses were not checked, so they cannot be copied without a check.
- Model count marketing ("1,000+ models"). Not a feature we need.

## Red flags

- Unsigned native host. `docs/native-messaging.md` tells macOS users to allow a blocked "Ageaf Host" item in Privacy & Security. The installer writes to `/usr/local/bin/ageaf-host` with `sudo` and registers a Chrome native messaging manifest (`host/scripts/macos/build-release-bundle.sh`, `host/scripts/pkg/postinstall.sh`). That is a privileged install of a local agent host. The doc is honest about the Gatekeeper step.
- Manuscript text leaves the machine. Overleaf content goes to whichever provider the user picked (Claude, Codex, or BYOK). Expected for the product, but it means unpublished manuscripts go to third parties.
- API keys go in `host/.env` and the README asks for them in plain text. Normal for BYOK, and worth saying in our docs if we ever add a provider.
- No hidden instructions or injection text seen in the files read.

## Read

- `README.md` (full)
- `SYSTEM_PROMPT_FULL.md` (headings, and lines 63 to 92)
- `docs/native-messaging.md` (full)
- `host/src/workflows/notationConsistency.ts` (lines 1 to 120, plus the function list and the severity lines)
- `host/src/workflows/fixCompileError.ts` (lines 1 to 40)
- `host/src/runtimes/claude/safety.ts` (full)
- `host/scripts/pkg/postinstall.sh` (first 30 lines)
- `host/scripts/macos/build-release-bundle.sh` (grep for `sudo`)
- File list and grep for citation and notation paths

Not read: the finding builders in full (lines 432 to 660), the citation analyzer in `src/main/citations/`, the panel UI, `CLAUDE.md` files, the tests in full, and the vendored `public/skills/` trees.

Verdict: medium
