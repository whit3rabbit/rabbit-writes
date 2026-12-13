# mohamedabdallah-14/unslop

URL: https://github.com/MohamedAbdallah-14/unslop
Commit: 0cf9e9e
License: MIT (from the batch list)
Category: Writing Quality & De-AI

## What it is

A plugin for six assistant hosts that rewrites LLM prose to drop stock phrases, sycophancy openers, and tidy essay shapes. It has a regex rewriter, a validator that checks code, URLs, headings, and tables survive, a session hook that loads the rules, an opt-in detector loop, and an "anti-detector" mode. The repo is large (483 files, about 26 MB), and most of that is research memos under docs/research.

## Anti-slop we are missing

- Abstract-noun pileup: flag a sentence with three or more of insights, solutions, strategies, opportunities, capabilities, experiences, perspectives, considerations, implications. A count, so a script can do it. Not in our tiers. Source: .cursor/skills/unslop/anti-aiisms.md, "Abstract-noun pileups". Our best single idea here.
- Vague-intensifier density: very, really, quite, rather, truly, incredibly, flagged only above a rate. Example I made up: "This is really quite important." Density, not single hits, is the right shape. Source: anti-aiisms.md, LOW. Not in our lists.
- Mixed quote and apostrophe styles in one document, straight and curly. A stitched-text signal a script can count. Ours (#58) only treats curly quotes. Source: anti-aiisms.md, "Punctuation tells".
- Phrase openers not in our lists: "When it comes to", "The rise of", "Whether you're X, Y, or Z, ..." Check #21 and #24 first, since some may be covered. Regex-able.

## Worth borrowing

- Voice-profile storage: numeric-only profile, mode 0600, symlinks refused (O_NOFOLLOW), size-capped reads before anything enters model context. Check voice-setup's profile writes against this. Source: CLAUDE.md "hooks" section (safeWriteFlag, readFlag), README "Persistent voice-match".
- Single-job passes: a subtraction pass (remove banned phrases only), then a rhythm pass, then a voice pass, each a separate call. Narrow briefs may suit a small local model. Test it in rabbit-rewrites before adopting. Source: .cursor/skills/unslop/prompt-templates.md, Template 3.
- Non-native guard: keep an author's real quirks rather than smoothing them to neutral. A principle, not a pattern, and we have nothing like it. The repo leans on Liang et al. (2023) for it, and that result is contested. Source: anti-aiisms.md, "Non-native English writer note".

## Scripts and resources

- .cursor/skills/unslop/scripts/scan.py: stdlib single-file scanner (484 lines). Read it for the density and opener rules, and as a cautionary example of thresholds. skills/unslop-file/scripts and unslop/scripts list the same file sizes, so they look like mirrors.
- hooks/install.sh: copies hooks and patches settings.json with a backup. Read before writing any installer that edits user config.

## Leave behind

- Single-hit HIGH for common words. scan.py marks crucial, underscore, harness, pivotal, and others on one occurrence. Our cluster rule for tier2 is the better design. Keep ours.
- Em-dash count bug. scan.py counts en dashes (U+2013) and "--" as em dashes (lines 284 and 285). Numeric ranges and CLI flags in prose trip the HIGH check. Check whether our em-dash rule does the same.
- Opener repeats are too sensitive. Any paragraph opener word used twice, such as "The", raises a STRUCT finding and fails the verdict (lines 365 to 378, exit 1).
- Thresholds disagree. SKILL.md targets sentence-length sigma of at least 6. scan.py and prompt-templates Pass 2 use 8. The SKILL quotes a human figure of 8.2, so an 8 gate would fail about half of human text if that figure is right. I did not check the 8.2.
- Circular metric. The 92.1 percent "AI-ism reduction" is counted with the same rule list the rewriter edits. The 21/21 judge result is seven fixtures rerun three times, so seven independent texts, judged by a Claude model on Claude-style output.
- Detector orientation. The anti-detector section says to use it "when the reader might pipe the text into GPTZero or Turnitin." docs/research has evasion and watermark-removal notes (titles such as SYNTH-85-EVASION-PROMPT and AGENT-71-SIRA-WATERMARK-REMOVAL). Do not add a detector-facing mode.
- In-place rewrites of instruction files. The file rewriter treats CLAUDE.md and AGENTS.md as prose. Its validator checks that code, URLs, headings, and tables survive, not that each rule keeps its meaning. Our rabbit-agents-md audits those files. Do not adopt in-place rewriting for them.
- Rewriting reasoning traces (skills/unslop-reasoning) to read like human thought misstates how the answer was produced. Refuse that.
- A probability word ladder (unlikely, plausible, probable, very probable, almost certain) as a hedge replacement. Our argument.md maps verbs to evidence, which is the stronger version. Do not use the ladder for academic text.
- Unverified citations: Wharton GAIL (June 2025), arXiv 2505.23854, Turnitin and EU AI Act dates. The repo's CLAUDE.md lists attributions it had to fix.

## Red flags

- hooks/unslop-activate.js (SessionStart) tells the model to "proactively offer" a statusline change to settings.json when none is set. The text comes from the plugin itself, not third parties, but it nudges the model toward a user config edit nobody asked for.
- hooks/install.sh falls back to curl of unpinned `main` files when run outside the clone (lines 100 to 105). The documented clone path copies local files, so this affects piped installs only.
- Network: fetch_detectors.py and the surprisal path download model weights on demand (about 500 MB and about 330 MB, documented, opt-in). Evals call the Anthropic API. My search of hooks/, unslop/scripts, and skills/unslop-file/scripts found no network calls in the hooks.
- No injection text aimed at an AI reader in CLAUDE.md, AGENTS.md, or the SKILL files I read.

## Read

- README.md (full), CLAUDE.md (full), AGENTS.md (full)
- skills/unslop/SKILL.md (full), skills/unslop-file/SKILL.md (full), skills/unslop-review/SKILL.md, skills/unslop-reasoning/SKILL.md, rules/unslop-activate.md (all full)
- .cursor/skills/unslop/anti-aiisms.md (full), .cursor/skills/unslop/prompt-templates.md (full), .cursor/skills/unslop/scripts/scan.py (full)
- skills/unslop-file/scripts/fetch_detectors.py (full), hooks/unslop-activate.js (full), hooks/install.sh (lines 30 to 110)
- docs/research/2026-08-detector-research/DEEP-RESEARCH-EXEC-SUMMARY.md (full)
- Scripted search for network and subprocess calls in hooks/, unslop/scripts, and skills/unslop-file/scripts

Not opened: mode-tracker and config hooks, structural.py, soul.py, validate.py, humanize.py, detector.py, tests, evals, benchmarks, research bodies (titles only), CHANGELOG, CI.

Verdict: medium
