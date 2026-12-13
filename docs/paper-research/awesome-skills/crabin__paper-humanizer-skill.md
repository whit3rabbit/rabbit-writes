# crabin/paper-humanizer-skill

URL: https://github.com/crabin/paper-humanizer-skill
Commit: 63f8397
License: none (no license file)
Category: Writing Quality & De-AI

## What it is

A Claude Code skill that polishes Chinese and English academic text to remove AI-like phrasing. Its rules say not to change numbers, invent facts, or drop citations. Its output is a fixed four-part report: pattern analysis, strategies, highlights, and the revised text. A small Python script builds a prompt from a template and a system file.

## Worth borrowing

- Flag, do not edit, on contradictions. When the source is ambiguous or inconsistent, keep the sentence and put a neutral question in the strategy section. Source: references/system_prompt.md, constraint 3. Our guardrails 1 and 2 (rabbit-papers SKILL.md) already stop silent changes to numbers and claim strength, so this is mostly covered. The only small addition is a separate "questions for the author" block in the output.

## Anti-slop we are missing

- English phrases a regex can catch and our lists lack: "It can be seen that", "Therefore, it can be concluded that", and "To some extent". Example I made up: "It can be seen that the cache hit rate rose." Scriptable. Source: references/phrase_blacklist.md. Check #41 (hedge stacks) before adding "To some extent", since it may already cover it.
- Chinese-only phrases (值得注意的是, 不难发现, 基于以上分析) belong to a Chinese lexicon, which we do not have. Only works in Chinese. Source: phrase_blacklist.md.

## Scripts and resources

- scripts/paper_humanizer.py: reads the template and fills placeholders. Not worth opening again as code. Its one useful idea is that the prompt can be composed and written to a file for another tool to run, but the file paths are broken (see below).

## Leave behind

- The default paths are broken. scripts/paper_humanizer.py lines 23 and 24 default to prompts/system.md and prompts/user_template.md. The tree has no prompts/ directory. The files live under references/. So the command in README and SKILL.md, `python3 scripts/paper_humanizer.py --text-file input.txt`, should fail with a missing file. I read the code and the tree and did not run it.
- The parameters do nothing on their own. --strict-factuality, --blacklist-level, --tone, and --field are substituted into the template as text. Nothing checks the output. The README presents them as enforced behavior.
- The blacklist is about 20 phrases. Nothing measures them, and nothing checks that numbers survived the rewrite. Our verify.py and scan.py do both.
- The "expected output" examples are written as if the rewrite were done, with placeholder numbers such as "X%". Read them as illustrations, not tests.
- No license. Default copyright applies, so do not copy text from it.

## Red flags

None seen. No injection text, no network calls in the code read, no telemetry. The README's install uses /tmp for a clone, which is harmless.

## Read

- SKILL.md (full)
- README.md (full)
- references/system_prompt.md (full)
- references/phrase_blacklist.md (full)
- scripts/paper_humanizer.py (full)

Not opened: references/user_template.md, examples/, scripts/paper_humanizer.sh.

Verdict: low
