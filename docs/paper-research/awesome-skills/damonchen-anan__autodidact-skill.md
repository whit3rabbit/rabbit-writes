# damonchen-anan/autodidact-skill

URL: https://github.com/damonchen-anan/autodidact-skill
Commit: 360b2f6
License: MIT
Category: Autonomous Research Systems

## What it is

Four Claude Code skills (autodidact, questioner, researcher, wiki) that run a research loop on a topic. Each round generates questions, searches the web, saves raw pages, compiles a wiki, and audits gaps. The audit feeds the next round's questions. The skill files are written in Chinese. The README is bilingual.

## Worth borrowing

- A stop rule based on marginal decline, not an absolute count. Audit issues must fall to 60 percent or less of the previous round, or stay under 3 for two rounds in a row. The skill says an absolute threshold never stops, because a search always finds three more gaps. This applies to our own review loop: stop when a review pass stops finding new sinking issues, not when it finds zero. Source: `skills/autodidact/SKILL.md`, Step 6.
- A resumable progress record. Each step writes a done flag to the state file, so an interrupted round restarts at the first unfinished step. We have no equivalent for a multi-step paper revision. Source: `skills/autodidact/SKILL.md`, the `current_round_progress` field.
- An audit that names the file and the sentence for each gap, so the next step can act on it. Our checker reports file and line, but not what the reader still needs to know. Source: `skills/wiki/SKILL.md`, the audit section.
- An explicit contradiction marker inside the text (`待核实`, roughly "to verify"), placed where two sources disagree, and a rule that the next audit must find it. Our `[MISSING: ...]` covers absence. This covers disagreement between two passages. Source: `skills/wiki/SKILL.md`, the compile step. English carries over. The marker is Chinese.
- A user-editable pending list read at the start of each round, moved to a done list once used. Relevant to our revise mode, where the author states what to change. Source: `skills/autodidact/SKILL.md`, the external input step.

## Anti-slop we are missing

Nothing new. The repository has no prose-level checks. Its rules are about research workflow, not sentences.

## Scripts and resources

- `skills/wiki/SKILL.md`: the audit report template with five sections (coverage, gaps, contradictions, unsourced claims, structure). The section split is a usable checklist for a literature review audit. The file is short enough to reread.

## Leave behind

- The research loop itself. It runs unattended for about an hour and writes a wiki no author has read. That is the opposite of our guardrail that a human sees each section.
- Question generation as the driver. Questions drawn from the gaps of an earlier audit tend to drift toward whatever the tool can find on the web.
- Source lists of Chinese government, finance, and court sites as search targets. Specific to one language and market.
- The overlap-ratio stop rule. It measures whether the questions repeat, not whether the answers improved.
- Quality scores of high, medium, and low for fetched pages, decided by the model in one sentence.

## Red flags

- The researcher skill is built to get past anti-bot defenses. It sets a spoofed desktop user agent because the search engines return CAPTCHAs otherwise. It also tells the operator to set `--no-sandbox` when Chrome fails to start. The skill says the user agent setting is what gets past anti-scraping checks. We would not adopt that.
- It sends agents to scrape a court judgment database and several finance sites at scale.
- No network calls to a host other than the sites the researcher visits. No telemetry seen in the files I read.
- No injection text seen.

## Read

- `README.md`
- `skills/autodidact/SKILL.md`
- `skills/wiki/SKILL.md`
- `skills/questioner/SKILL.md`
- `skills/researcher/SKILL.md`

Not read: `README_CN.md`, `LICENSE`.

Verdict: low
