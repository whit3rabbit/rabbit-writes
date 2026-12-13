# lovstudio/any2pdf

URL: https://github.com/lovstudio/any2pdf
Commit: a92111d
License: MIT (LICENSE file, Copyright 2026 skill-publisher)
Category: Submission, Formatting & Conversion

## What it is
A skill that converts Markdown to a styled PDF with reportlab. It handles CJK and Latin mixed text, code blocks, tables, callouts, and cover pages, with about ten colour themes. Its SKILL.md is written in Chinese with an English description.

## Worth borrowing
- CJK line-break rules: body text needs a break rule at CJK character boundaries, or a Latin word such as "Claude Code" splits badly. Source: SKILL.md, "CJK/Latin Word Wrapping". Only relevant if `rabbit-papers` ever renders a Chinese manuscript. Chinese-only idea, not for the English register.

## Anti-slop we are missing
Nothing new. The repository has no writing rules, only layout code.

## Scripts and resources
- `lov-any2pdf/scripts/md2pdf.py` (not opened, named only). Not worth reopening for our purposes.

## Leave behind
- The skill forces an `AskUserQuestion` multiple-choice prompt with emoji headers before every run ("MANDATORY"). That is a UI habit we do not want.
- It relies on Palatino, Songti SC, and Menlo, and says so. Portability is macOS and Linux only.
- Themes are named after other products and styles (Tufte, Nord, GitHub Light). That is fine for a PDF tool, but it adds nothing to the prose engine.

## Red flags
None seen. The SKILL.md has no network calls, no injection text, and no telemetry in what I read. The `depends_on` entry names another skill, `lov-branding-consistency`, which is not in this repo, so the skill depends on a branding profile we cannot see.

## Read
- lov-any2pdf/SKILL.md (all 233 lines)

Verdict: none

Note: this repository was read for layout and CJK handling only. Nothing in it touches prose.
