# heyu-233/engineering-figure-agent

URL: https://github.com/heyu-233/engineering-figure-agent
Commit: a33a553
License: MIT (Copyright 2026 heyu-233)
Category: Figures & Visualization

## What it is
A skill for research-paper figures. It routes a figure request to one of three modes: image generation for conceptual diagrams, local plotting for exact charts from numeric data, or a mix of both. Its input is a "figure brief," a structured file that holds the claim, the panels, the labels that must match the paper, and a verification checklist. Built around Codex, with adapters for other hosts.

## Worth borrowing
- **Labels that must match the paper.** The brief has a `must_keep_labels` list, which are terms that must stay faithful to the manuscript. A check can compare figure label text with the defined terms in the paper. This fits `argument.md`'s consistency rule ("one name per concept") and extends it to figures, which we do not check today. (`references/figure-brief-spec.md`, Required Fields)
- **Exact values never come from an image model.** Conceptual figures go to image generation. Anything with axes, error bars, or benchmark values goes to local code. Mixed figures render the quantitative panels first and generate only the conceptual ones. Our `figures-tables.md` says placeholders hold no numbers, but does not say which tool draws which kind of figure. (`SKILL.md`, Core Decision, and `figure-brief-spec.md`, Mode Rules)
- **Do not invent numbers.** A figure with no data either asks for the data or stays conceptual. Same rule as our placeholder rule, stated as a routing decision. (`figure-brief-spec.md`, Mode Rules, last bullet)
- **Brief as a platform-neutral contract.** One structured file that works in any host, with a verification checklist written into it. Our `rabbit-papers` plan mode produces an outline, not a figure spec. A figure plan with a checklist could sit in the same place. (`references/figure-brief-spec.md`)
- **Semantic color meaning.** One meaning per color across panels: a primary method color, an improvement color, a baseline color, and a neutral for scaffolding. We say one color per method. This goes further by fixing the role of each color. (`references/publication-figure-design.md`, Semantic Palette)
- **Fail closed on the high-resolution path.** If the high-quality model is unavailable, stop and ask. Do not quietly fall back to a cheaper model. Would apply to any fallback path in `rabbit-rewrites`, if it has one. (`references/highres-policy.md`, Fail-Closed Behavior)

## Anti-slop we are missing
- **Decorative image-prompt terms.** A figure prompt that asks for "cinematic lighting," "dramatic shadows," or "poster gradients." The repo has a list of terms to avoid when prompting an image model. Not prose, and no script needed to judge it. Source: `references/publication-figure-design.md`, Prompting Implications.
- **Journal-style claims in a caption with no marks to match.** Example I made up: a caption saying "Nature-style layout" over a figure with no panel labels and default fonts. A script can check for panel labels and font choice in the source. Source: `references/publication-figure-design.md` (the "Nature-style or journal-style composition" prompt phrase).

Prose anti-slop: Nothing new.

## Scripts and resources
- `references/figure-brief-spec.md`: the brief fields, mode rules, and a plot-request example. Best file in the repo. Read it before any other.
- `references/highres-policy.md`: the fail-closed rule and the hint words that trigger it.
- `scripts/build_plot_spec.py` and `scripts/plot_publication_figure.py`: the exact-plot path from a request to a spec and a PNG, PDF, or SVG. I did not open these, so I cannot say how good they are.
- `scripts/validate_prompt_templates.py` and `scripts/validate_text_encoding.py`: structure and encoding checks for template files. Pattern worth a look if we add templates.

## Leave behind
- Image generation for figures in general. A generated diagram can look right and still be wrong in its arrows and labels. We have no such pipeline, and we should not add one for a paper without a human check.
- Gemini, Nano Banana, and OpenAI image endpoints. Provider lock-in, and we have no need for them.
- Chinese label rules (`references/chinese-labels.md`, bilingual README). Only useful in Chinese. Nothing here carries over except the general point that labels need a readable size.
- A 39-file repository with four adapters. More surface than the idea needs.
- The style defaults (Helvetica or Arial, a specific palette) are a house style, not a finding.

## Red flags
- **API keys sent to a configurable base URL.** `references/provider-selection.md` lists `NANOBANANA_BASE_URL` and shows a third-party "relay" example. An operator who sets this sends the key to that host. The skill says third-party providers need explicit opt-in (`SKILL.md`, Quality Rules). I did not read `scripts/generate_image.py` in full to confirm the opt-in is enforced in code.
- The `secrets/` folder holds only `.example` files. Nothing live that I found.
- No AI-directed text found in the markdown I scanned for injection phrases.

## Read
- SKILL.md (full)
- references/figure-brief-spec.md (full)
- references/publication-figure-design.md (full)
- references/highres-policy.md (first 45 lines, which is the whole file)
- references/provider-selection.md (grep for URLs only)
- scripts/generate_image.py, scripts/generate_image.js, scripts/efa.py (grep for network and subprocess calls, not read in full)

Verdict: low
