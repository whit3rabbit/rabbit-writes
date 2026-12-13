# pleaseprompto/notebooklm-skill

URL: https://github.com/pleaseprompto/notebooklm-skill
Commit: c80722d
License: MIT (LICENSE, Please Prompto!, 2025)
Category: Reading, Summarization & Q&A

## What it is

A Claude Code skill that asks questions of a Google NotebookLM notebook through a browser automation session (Patchright, a Playwright-based library), then returns the answer with a local library of notebooks. Each question opens a fresh browser, and the skill tells the model to keep asking follow-ups until the answer is complete.

## Worth borrowing

- A dry run before any destructive cleanup. `cleanup_manager.py` previews what it would delete by default and needs `--confirm` to act (SKILL.md, "Data Cleanup", and the `dry_run` branch of cleanup_manager.py). Any future command in our plugin that removes files should copy this shape.
- Refuse to fill in metadata from nothing. The skill tells the model to ask for a notebook's description and topics and to stop rather than write a generic one. It says "never guess" in three places (SKILL.md, "Add Command", and references/usage_patterns.md, Pattern 2). The same rule applies to `rabbit-papers`: a citation or a result with no source gets a marker, not a plausible filler.
- Separate what the tool keeps from what the model writes. The browser profile and the session cookies are stored under the skill's own data directory, and the SKILL.md says they must never be committed (SKILL.md, "Data Storage"). `.gitignore` covers them. Worth matching in any plugin that stores local state.

## Anti-slop we are missing

Nothing new. The writing guidance is about how the agent uses the tool, not about prose quality. The repository has no pattern list or style rule that we lack.

## Scripts and resources

- `scripts/cleanup_manager.py`: preview-then-confirm deletion with the dry-run branch shown above. The deletion itself is `shutil.rmtree` on paths from a category list. The pattern is the useful part, not the code.
- `references/usage_patterns.md`: the "never guess notebook contents" pattern. Short.
- `AUTHENTICATION.md`: a clear account of a known Playwright session-cookie bug and the two-phase workaround. Only useful if we ever run browser automation, which we do not plan to.

## Leave behind

- The stealth layer. `STEALTH_ENABLED=true` by default, and the config adds human-like typing speed (160 to 240 words per minute) to avoid detection. That is a bot-detection evasion setting against a Google product. We should not carry it into a plugin, and a user reading this skill should know it is there.
- The follow-up loop is expensive by design. Every answer ends with a reminder that tells the model to ask again before it replies. Each question opens a new browser, and the skill says free Google accounts are capped at 50 queries a day. A loop like that will hit the cap.
- The "smart add" path has the model write a notebook's description and topics from the notebook's own answer, then save them to `library.json`. The notebook's content is third-party text, and this path turns it into stored metadata that later prompts read. See Red flags.
- It drives the NotebookLM web interface rather than an API, so any UI change can break it.

## Red flags

Two items, both from the code.

1. `scripts/ask_question.py`, lines 29 to 37: the script appends this text to every answer it returns. "EXTREMELY IMPORTANT: Is that ALL you need to know?" followed by instructions to review the user's request and ask another question before replying. It is the tool's own author writing an instruction into the model's context, not the notebook's text, so it is not an injection in the usual sense. It still directs the agent's next actions from tool output, and the user should know that before installing the skill.
2. The stealth and human-like typing defaults in SKILL.md (`STEALTH_ENABLED=true`, `TYPING_WPM_MIN=160`). This is anti-detection work against Google. It is not an injection, but it is an evasion feature in a tool that automates a logged-in account.

No telemetry seen. Network calls go to Google's NotebookLM site through the browser. `run.py` and `setup_environment.py` start subprocesses, and I did not trace every command they run.

## Read

- SKILL.md (full, 269 lines)
- AUTHENTICATION.md (first 90 of its lines)
- references/usage_patterns.md (first 120 lines)
- scripts/ask_question.py (lines 24 to 46, including the reminder text)
- scripts/cleanup_manager.py (lines 150 to 180, the deletion branch)
- grep only: subprocess, deletion, and network patterns across scripts/

Not opened: README.md, CHANGELOG.md, references/api_reference.md, references/troubleshooting.md, scripts/browser_utils.py, scripts/config.py.

Verdict: low
