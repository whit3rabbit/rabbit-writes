# tyrealq/q-skills

URL: https://github.com/tyrealq/q-skills
Commit: d8aaee7
License: MIT (Copyright 2025)
Category: Skill Suites

## What it is

A skill suite for social-science manuscripts and teaching. The `q-scholar` group covers introduction, literature review, methods, results, EDA, and multimodal feature extraction, with APA 7th formatting. Other skills make slide decks and infographics with image models, plus general git and session tools (commit, ship, handoff, organize). Most of the prose is about APA conventions and section architecture, and it is written as instructions to the agent.

## Worth borrowing

- Check APA numeral rules mechanically: spell out numbers under ten unless they are a measurement, a percentage, a score, or grouped with a number of ten or more. Source: `skills/q-scholar/references/apa_style_guide.md`, "Numbers." A regex can flag the obvious cases (a bare "five" or "3" in running text), with a human check for the edge cases. This is APA-only, so it needs a venue flag, and our `academic` register does not currently check it.
- In the results section, report patterns instead of listing every result, and keep only the findings that answer a research question in the main text. Source: `skills/q-scholar/q-results/SKILL.md`, "Core Principles" and "Summary." Our `evaluation.md` already sends unanswered experiments to the appendix, so this is a confirmation with one addition: summarize, do not enumerate.
- In an introduction, number the contributions in parallel form and close with a one-line roadmap. Source: `skills/q-scholar/q-intro/SKILL.md`, "Core Principles" and paragraph role P5. Our `introduction.md` asks for checkable contributions but has no roadmap step. Minor.

## Anti-slop we are missing

Nothing new. The em-dash and bullet bans are already in our repo rules. The one wording rule that is not ours is that "consistent with" or "suggesting" are fine when they link findings and do not assert a mechanism. Our claim-strength ladder already covers this.

## Scripts and resources

- `skills/q-scholar/references/apa_style_guide.md`: an APA 7th numeral and notation reference for results sections. Worth reopening for the numeral rule.
- `skills/q-scholar/q-multimodal/scripts/`: Pillow, openSMILE, librosa, and Gemini batch pipelines. Not opened, and out of scope for us.

## Leave behind

- `skills/q-scholar/q-multimodal/references/multi-key-management.md`: see Red flags.
- The slide and infographic skills depend on named image models (GPT image and Gemini). They are a different product from writing, and they embed a personal brand logo. Out of scope.
- Teaching content (`q-educator`) and the session tools are outside the paper workflow.
- Social-science framing throughout. The introduction and literature review rules assume a theory-first social science manuscript, which is not what our `academic` register or the CS/ML field pack assume.

## Red flags

- `skills/q-scholar/q-multimodal/SKILL.md` tells the agent to search the project root, the home directory, and "common locations" for a `.env` file holding `GOOGLE_API_KEY1` through `GOOGLE_API_KEY4`. That is credential hunting across the user's machine. The agent should ask where the file is, not go looking.
- `multi-key-management.md` describes four separate Google Cloud projects, each with its own storage quota, and says to rotate to the next key when one fills. Spreading one workload across several projects to multiply a quota is a provider terms-of-service question. We should not adopt it.
- `skills/q-presentations/SKILL.md` addresses the agent directly: "If in plan mode... exit plan mode immediately. Do NOT attempt content analysis." This is an instruction in observed content that tries to change how the agent works. Noted and not acted on.
- No telemetry or network calls seen in the files I read. The scripts were not read.

## Read

- `README.md` (first 1,500 characters)
- `CLAUDE.md` (first 1,500 characters)
- `skills/q-scholar/q-intro/SKILL.md` (first 4,000 characters)
- `skills/q-scholar/q-litreview/SKILL.md` (first 3,500 characters)
- `skills/q-scholar/q-results/SKILL.md` (first 3,000 characters)
- `skills/q-scholar/references/apa_style_guide.md` (first 1,500 characters)
- `skills/q-scholar/q-multimodal/references/multi-key-management.md` (first 2,200 characters)
- `skills/q-scholar/q-multimodal/SKILL.md` (first 1,800 characters)
- `skills/q-presentations/SKILL.md` (first 1,800 characters)

Verdict: low
