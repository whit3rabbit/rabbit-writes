# voxel51/fiftyone-skills

URL: https://github.com/voxel51/fiftyone-skills
Commit: 438510a
License: Apache License 2.0 (LICENSE)
Category: Data Analysis & Statistics

## What it is

About 19 agent skills for the FiftyOne computer-vision dataset tool: import and export, curation, duplicate finding, model evaluation, plugin development, and App automation. Each skill folder may hold an `EVALS.md` with test prompts and a planted dataset. Nothing in the repo is about writing or papers.

## Worth borrowing

- **Near-miss trigger prompts with the better fit named.** `EVALS.md` requires at least three prompts that should load the skill and at least two near misses that share keywords but belong to another skill. Each near miss names the skill that should take it. Our plugin has six skills, and some have close descriptions (`rabbit-writes` and `rabbit-rewrites`, for one). I did not find a trigger test in the checks `CLAUDE.md` lists, so confirm that before relying on this. A near-miss set for those descriptions would be a cheap addition. (`CONTRIBUTING.md`, "EVALS.md format", and `skills/fiftyone-find-duplicates/EVALS.md`, Trigger Prompts)
- **Plant a known answer and assert it before the test.** The find-duplicates setup copies a zoo dataset, plants five exact duplicates, and asserts the duplicate count before any test runs. Every test then has a known answer. Our benches use real or synthetic corpora. A planted case with an assert at the top of the bench would show whether a score is measuring the planted defect. (`skills/fiftyone-find-duplicates/EVALS.md`, Setup)
- **Known Failure Modes as a table.** The template asks for a row per failure that actually happened: the symptom, the test that catches a regression, and the PR where it was fixed. Our changelog may record fixes without pairing each with a regression check, which I did not verify. A small table in each skill's test notes would tie each fixed bug to the check that now guards it. (`CONTRIBUTING.md`, "EVALS.md format")
- **Run evals in an empty folder outside the repo.** The format says to start a fresh session in an empty folder, with the skill installed the way a user installs it, because inside the repo the agent can read the skill files directly and skip the trigger. That matters for our trigger tests as well. (`CONTRIBUTING.md`, "EVALS.md format")

## Anti-slop we are missing

Nothing new. The repo has no prose-style checks. Its response rule for issue triage ("start with thanks, be friendly, then explain") is tone guidance for one task, not a pattern to scan for.

## Scripts and resources

- `CONTRIBUTING.md`, section "EVALS.md format": the four-section template (Setup, Trigger Prompts, Test Cases, Known Failure Modes) and the rule that success criteria are checks, not impressions. This is the one file worth reopening.
- `skills/fiftyone-find-duplicates/EVALS.md`: a complete example of the planted-answer setup and near-miss table. I read the setup, the trigger tables, and the first test case.

## Leave behind

- FiftyOne, plugin, and computer-vision content does not carry over to prose.
- The skill-feedback issue template asks the agent to gather the session's environment, MCP tools, and loaded skills, and to fill them into a public GitHub issue. That is a privacy cost for users, so our plugin should not copy it without an explicit user-approved step.
- The triage skill decides "is a fix worth the effort" from user counts and workaround difficulty. That is product judgment with no check behind it.

## Red flags

- README.md line 73 and the install line in several skill READMEs use `curl -sL skil.sh | sh -s -- voxel51/fiftyone-skills`. That is a pipe-to-shell installer on a domain other than GitHub. The README calls it the recommended path. I did not run it or open the script it fetches. Install instructions like this should not be copied into our docs, and the user should decide whether to trust it.
- `.mcp.json` starts a local `fiftyone-mcp` command with no arguments and no env. That is expected for an MCP server, and I did not check what the command does.
- A scripted scan of all markdown found about 40 matches for curl, sh, and similar. Most are FiftyOne App health checks (`curl localhost:5151`), which are local and fine. The `skil.sh` lines are the only ones I flag.
- The import skill has an explicit "STOP gate" before installing any package. That is good practice and we already have the same rule.
- No injection text aimed at an AI reader found in the files I read.

## Read

- README.md (first 80 lines)
- AGENTS.md (first 2,500 characters)
- CONTRIBUTING.md ("EVALS.md format" section)
- skills/fiftyone-find-duplicates/EVALS.md (setup, trigger tables, TC1)
- skills/fiftyone-issue-triage/SKILL.md (first 60 lines)
- skills/fiftyone-issue-triage/README.md (install section)
- .github/ISSUE_TEMPLATE/skill-feedback.yml (first 40 lines)
- .mcp.json

Not read: the other skills' SKILL.md and reference files, the scripts (`generate_agents.py`, `validate-template.mjs`), and the plugin manifests beyond `.mcp.json`.

Verdict: medium
