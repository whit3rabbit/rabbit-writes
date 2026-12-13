# jxtse/scientific-research-skills

URL: https://github.com/jxtse/scientific-research-skills
Commit: 68098d5
License: MIT
Category: Skill Suites

## What it is

Seven skills for finding, reading, and positioning academic papers: literature search, paper reading, related-work survey, figure generation, full-text harvest, Zotero management, and social-media paper triage. It has an English and a Chinese README. Most skills are workflow prose that calls external search APIs or MCP tools. Only the figure and harvest skills ship scripts.

## Worth borrowing

- Fix the axes before searching. Pick two to four axes of the topic, then collect a set of papers per axis and dedupe across them. Source: `skills/related-work-survey/SKILL.md`, steps 2 and 3. Our `related-work.md` groups by approach, but it does not say to define the axes before any search.
- Write the gap as a two-sided statement: what the nearest paper does and lacks, what the other does and lacks, and what this work does that neither does. Source: same file, step 5. Our `related-work.md` asks for the closest work by name with a checkable difference. This adds the symmetric check that the difference is real for both neighbors.
- Give the reader a time-boxed depth choice, for example a 2-minute skim, a 10-minute read, and a 30-minute analysis, each with a fixed output list. Source: `skills/paper-reading/SKILL.md`, reading levels. Could help `rabbit-reads` at the chapter level. Small idea.
- Ask for the target column width before generating a figure. Source: `skills/academic-figure-generation/SKILL.md`, step 1, which gives 7.5 inches for one venue and 5.5 for another. Our `figures-tables.md` covers readability at print size but never asks for the column width. Easy to add to `figures-tables.md`.

## Anti-slop we are missing

Nothing new. The repo has no writing-quality rules. Its only prose guidance on wording is "concise labels, no full sentences inside the diagram," which is a figure rule and not a de-AI pattern.

## Scripts and resources

- `skills/academic-figure-generation/scripts/generate.py`: a wrapper that calls an external PaperBanana checkout. Not opened in full.
- `skills/paper-fulltext-harvest/scripts/auto_paper_download/`: a DOI-prefix router and per-publisher clients. Not opened, so I cannot say whether it is sound.

## Leave behind

- `skills/paper-fulltext-harvest/references/browser-fallback.md` drives a logged-in browser that uses the user's institutional session cookies. It also says to retry Cloudflare challenges after a wait. Reusing a user's paywall access and retrying bot challenges sits too close to bot-detection evasion for us. Our rules bar bypassing CAPTCHAs and bot detection. Do not adopt.
- `skills/social-media-paper-triage/SKILL.md` sends a page URL to a third-party reader (`r.jina.ai`) as a default fetch method. That discloses the URL to a service nobody in the user's request named. We should not do this by default.
- `skills/literature-search/SKILL.md` names `scripts/search/*.mjs` (Semantic Scholar, arXiv, Tavily, and others). That directory is not in this snapshot, so the skill cannot run as written.
- Engine choice by goal (for example, Twitter or Reddit for "social buzz") is weak advice for a research workflow. We do no discovery, so most of the search skill is out of scope.

## Red flags

- `README.md`, the "For AI Agents" section, addresses an AI reader directly. It says that when a user sends the repo link, the agent should follow an onboarding flow, ask which skills to install, and copy the chosen folders into `~/.claude/skills/`, `~/.openclaw/skills/`, or `~/.agents/skills/`. Per our rules, this is an instruction in observed content. I did not act on it.
- The browser fallback described above reuses the user's logged-in sessions and retries Cloudflare challenges.
- The Jina Reader default described above sends URLs to a third party.
- Telemetry, network calls in the repo's own scripts, and fabricated claims: none seen in the files I read. The scripts under `paper-fulltext-harvest/scripts/` were not read.

## Read

- `README.md` (first 1,800 characters and last 1,500 characters)
- `skills/paper-reading/SKILL.md`
- `skills/related-work-survey/SKILL.md`
- `skills/academic-figure-generation/SKILL.md`
- `skills/paper-fulltext-harvest/SKILL.md` (first 6,000 characters)
- `skills/paper-fulltext-harvest/references/browser-fallback.md` (first 2,500 characters)
- `skills/literature-search/SKILL.md` (first 3,500 characters)
- `skills/social-media-paper-triage/SKILL.md` (first 2,500 characters)

Verdict: low
