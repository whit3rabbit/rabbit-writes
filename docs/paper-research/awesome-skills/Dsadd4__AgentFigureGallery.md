# Dsadd4/AgentFigureGallery

URL: https://github.com/Dsadd4/AgentFigureGallery
Commit: 0b55f26
License: MIT (Copyright 2026 AgentFigureGallery contributors)
Category: Figures & Visualization

## What it is
A local knowledge base of about 300 scientific figure images, plus a CLI and a skill wrapper. An agent queries it for references by plot type, shows the user a candidate gallery, records like, reject, and select choices, then exports a bundle of chosen examples and their source code for the agent to plot from.

## Worth borrowing
- **Human picks before the agent writes.** The agent does not draw from its own memory of a plot type. It shows candidates, the user marks them, and the agent works from the marked examples. For a paper figure, the user could pick two reference figures from the venue before `rabbit-papers` drafts a figure plan. (`docs/HUMAN_PREFERENCE_LOOP.md`, Loop)
- **Stable IDs for references.** Candidates get IDs that do not depend on a session, such as `BAR-...`, and the doc says short session IDs must not become permanent. Our bib keys already work this way, but figure references do not have an equivalent. (`docs/HUMAN_PREFERENCE_LOOP.md`, Stable IDs)
- **Preference scope.** A rejection for one plot type does not hide the item for another. Global rejects apply everywhere. This matches how a voice profile should scope a rule to a register. (`docs/HUMAN_PREFERENCE_LOOP.md`, Preference Scope)
- **Do not work from screenshots alone.** The bundle carries source paths and the agent must read the source before acting. For a figure, this means reading the plotting script of a reference, not only its PNG. (`docs/HUMAN_PREFERENCE_LOOP.md`, Bundle Contract)
- **Per-type smoke set.** One small synthetic example per plot type, rendered as PNG, PDF, and SVG, with the source data as CSV. A regression check that a figure skill still covers each type. (`examples/plot_type_examples/README.md`)

## Anti-slop we are missing
Nothing new. The repository has no prose-level patterns to report. The docs are mostly installation notes and release process.

Figure-side pattern worth a check: a figure labeled with a journal's name as a style ("Nature-style") and nothing else to show it fits that journal. A script can flag the label, but deciding whether the style is met needs a reader. Source: `examples/plot_type_examples/README.md`. Example I made up: a caption saying "Journal-style figure" over a default matplotlib plot.

## Scripts and resources
- `skills/agent-figure-gallery/SKILL.md`: the controller workflow in six steps and the preference semantics. Short and readable, a good model for a skill that routes to a local store.
- `docs/HUMAN_PREFERENCE_LOOP.md`: the loop and the bundle contract. The clearest part of the repo.
- `docs/TRUST_AND_INSTALL.md`: what the installer does and does not do, and how to uninstall. The model for how we should document a local install.

## Leave behind
- The primary install is `curl ... | bash` from `raw.githubusercontent.com`. For us, that is an unsafe install pattern. Our own installer should be reviewed and run by the user, not piped.
- A 300-image corpus in the repo, with images and screenshots. I did not check `THIRD_PARTY_ATTRIBUTION.md` for per-image licenses. Do not copy any of it.
- Python 3.10 or newer, matplotlib, numpy, and Pillow. Our test runner works on a checkout with nothing installed, so these would be new dependencies, which needs your approval.
- Quality claims ("publication-quality," "Nature-style") with no measurement behind them. The smoke test shows that a figure renders, not that it meets a venue.
- Model-agnostic claims for Codex, Claude Code, and Cursor. The skill wrapper only installs for Codex in the install path I read.

## Red flags
- **Pipe-to-shell install.** `README.md` (line 18), `docs/AGENT_QUICKSTART.md`, and `docs/TRUST_AND_INSTALL.md` all lead with `curl -fsSL .../install.sh | bash`. The installer clones the repo, creates a venv, and writes a skill into `$CODEX_HOME/skills`. The trust doc describes this honestly, but the pattern itself is the risk. I did not run it.
- **Installer fetches a manifest** from a Hugging Face dataset URL (`scripts/install.sh`, `MANIFEST_URL`), and `scripts/download_assets.py` pulls assets over `urlopen`. These are data downloads, not code, but the user should know they happen.
- **Upload script takes `HF_TOKEN`** and uploads a public pack (`scripts/upload_full_public_to_hf.py`). It is a maintainer tool, not run on install.
- No AI-directed text found in the markdown I scanned for injection phrases. No telemetry code found. `docs/P0_ONBOARDING_RETRO.md` mentions adding analytics as a future idea, not as shipped code.

## Read
- skills/agent-figure-gallery/SKILL.md (full)
- docs/HUMAN_PREFERENCE_LOOP.md (full)
- docs/TRUST_AND_INSTALL.md (full)
- examples/agent_prompt.md (full)
- examples/plot_type_examples/README.md (full)
- scripts/install.sh (first 40 lines only)
- Grep of all text files for network calls, subprocess use, and tokens (not read in full): `agentfiguregallery/cli.py`, `scripts/download_assets.py`, `scripts/upload_full_public_to_hf.py`

Verdict: low
