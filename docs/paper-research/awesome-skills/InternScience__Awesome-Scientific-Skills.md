# InternScience/Awesome-Scientific-Skills

URL: https://github.com/InternScience/Awesome-Scientific-Skills
Commit: e67760e
License: MIT (`LICENSE` and `MIT License.md`)
Category: Awesome Lists & Ecosystem Maps

## What it is

A curated link list of agent skills for scientific research, grouped by field, with a stated plan to copy selected skills into the repo later. It also has `skills-metric/`, a write-up and CSV that scores 3,864 public SKILL.md files on a 24-point rubric. `.gitmodules` adds 30 upstream skill repos as submodules under `skills/`.

## Worth borrowing

- SKILL.md checks from the rubric in `skills-metric/README.md`: the description is present and under 1,024 characters, the description has no XML tags, and `name` matches the directory. Our `scripts/validate.py` checks description length against "too short to trigger reliably." I did not check whether it covers tags or the name-to-directory match. Search before calling these new.
- A body-size warning for progressive disclosure. The rubric credits a SKILL.md body of 5,000 characters or less. `validate.py` has no body-size check, which I confirmed by searching it. A script can measure this. It is a heuristic, so it should warn and not fail. Measure our own SKILL.md files before choosing a limit.
- The CSV as a fixture of real failures. Each row has PASS or FAIL text per check. Useful for testing a validator against bad frontmatter. Do not copy skill text out of it.

## Anti-slop we are missing

Nothing new. The README uses a "The Problem" and "The Goal" header pair (item 39, template phrases), a closing star request (item 48), emoji in headings (item 50), and a "not marketing demos" line (item 16, negation runways).

## Scripts and resources

- `skills-metric/results_all_skills.csv`: 3,864 rows with per-check results. Reopen only as a fixture.
- `skills-metric/README.md`: the rubric and summary tables. Read once for the rubric. Do not reuse the numbers without the recount below.

## Leave behind

- The band table in `skills-metric/README.md` is wrong. Recounting the CSV gives 3,426 skills at 13 to 16 points, which is 88.7%. The README says 3,020 (78.2%). Its band rows sum to 3,458 of 3,864. The 96.1% figure for the 13 to 18 range does match the CSV, so the table row looks like a typo.
- The per-repo leaderboard cannot be checked from the CSV. Every `skill_dir` starts with one folder, `skills0308`, so there is no repo column. I did not recompute the per-repo averages.
- The scorer, `skill_quality_eval.py`, is not in this repo. The README links to another repository, so the scores cannot be reproduced from this clone.
- A single 24-point total hides which check failed. Our audit reports use findings, not a score.
- `.gitmodules` lists 30 third-party skill repos. That conflicts with the README, which calls Phase 1 a link collection and marks the clone step "coming soon." A recursive clone would pull all 30. The Security Notice does not mention submodules. I could not test whether the README's `cp -r skills/` path works, because this shallow clone has no submodule contents.
- The star counts in the source tables and the "CI-validated" claims are unverified.

## Red flags

- Unsupported claim about the team's own tool. The Related Projects table says Skiller "improves by 57 percentage points over the no-skill baseline." The repo gives no method, data, or link to one. Treat it as a marketing claim until shown.
- Submodules that a casual clone would fetch, described above.
- No text aimed at an AI reader in `readme.md` or `skills-metric/README.md`.

## Read

- `readme.md`: all 276 lines.
- `skills-metric/README.md`: all 155 lines.
- `skills-metric/results_all_skills.csv`: header, row count, and a read-only score-band count run with `python3 -I` over the data file. No repo code ran.
- `.gitmodules`: all 90 lines.
- Not read: `readme_CN.md` (a Chinese mirror of `readme.md`), `skills-metric/assets/*.png`, `fig.jpg`, `.gitignore`.

Verdict: low
