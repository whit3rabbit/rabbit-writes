# freemty/paper-style

URL: https://github.com/freemty/paper-style
Commit: 6e4c75d
License: MIT License, Copyright (c) 2025 freemty (the bundled `mystyle.cls` is CC BY-SA 4.0 per `SKILL.md`)
Category: Figures & Visualization

## What it is

A skill that gives a paper five low-saturation color themes, applied to LaTeX (`colors.tex`, a class file) and to matplotlib (`paper_palette.py`, an `.mplstyle`). It has an init mode that scaffolds a personal report or injects a palette into an existing venue class, and a guard mode that keeps figures and tables in the active theme.

## Worth borrowing

- Scope rule for an edit: a prose change does not authorize a new palette or template, and a palette change does not authorize a rewrite of the venue class. `rabbit-papers` already says "edit only what was agreed" in revise mode, so this is a repeat, not a new rule. Source: `SKILL.md`, "Choose the scope".
- Name what was done versus what was checked. The skill says a copied file is not layout validation, and that palette setup is not venue certification or visual QA. Our `paper_check.py` section says the same thing about claims. Source: `SKILL.md` closing paragraph and `README.md`, "Usage with Claude Code".

## Anti-slop we are missing

Nothing new. The repository has no prose rules.

## Scripts and resources

- `scripts/init_paper_style.py`: preflights every destination before a write, treats identical files as no-ops, and refuses to follow destination symlinks on `--force`. Only worth opening if we ever scaffold files into a user's paper directory. Our `install_host.py` already has a hash record, so compare before copying anything.
- `tests/test_init.py`: not opened.

## Leave behind

- The themes are a visual identity, not a research need. The engine has no use for five accent colors.
- The `mystyle.cls` file is CC BY-SA 4.0. Bundling it into an MIT plugin would need a license note, and we should not do that.
- The venue advice ("preserve class, fonts, margins, anonymity") is right but thin. Our `packs/cs-ml.md` covers the same ground with more detail.

## Red flags

None seen in the files I opened.

## Read

- `README.md` (first 100 lines)
- `SKILL.md` (whole file)
- `guides/guard.md` (whole file)

Not opened: `guides/init.md`, `guides/inject.md`, the templates, the scripts, the tests.

Verdict: low

Best single idea: none that we lack. The scope rule is already in `rabbit-papers`.
