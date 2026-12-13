# litllm/litllm

URL: https://github.com/litllm/litllm
Commit: cda7af7
License: Apache-2.0
Category: Academic Writing & Drafting

## What it is

A Claude Code skill and pip CLI that finds related work for a paper. It extracts search queries, pulls candidates from Semantic Scholar, arXiv, or OpenAlex, has an LLM score each candidate from 0 to 100, and summarizes the survivors. It does not write the prose. Its own SKILL.md says so.

## Worth borrowing

- Make every score cite the text that supports it. The debate-ranking prompt asks for arguments for and against, each with quoted sentences from the candidate abstract, before the 0 to 100 score. Our `rabbit-papers` guardrail 1 is about never inventing a citation. A quoted-evidence step would give the reviewer something to check for each candidate in `lookup.py` results. Source: `skill/litllm/prompts.py`, `debate_ranking`.
- Cache each pipeline phase to a numbered file so a re-run skips finished work. The SKILL.md output tree (1_ through 4_) is a clean way to resume a long citation search. Source: `skill/SKILL.md`, "Output".
- Require a fixed structured reply and retry on parse failure. `Agent.execute` retries up to three times on a JSON error and returns an error field rather than raising. Source: `skill/litllm/components.py`.

## Anti-slop we are missing

Nothing new. The repository has no prose to check, and its prompts are about search and ranking, not style.

## Scripts and resources

- `skill/litllm/prompts.py`: all prompts in one place, with the debate-ranking and full-text-selection prompts worth reading for a grounding pattern.
- `skill/litllm/components.py`: a small retry wrapper, 100 lines, no dependencies beyond the client.

## Leave behind

- The score is a model's guess at "probability the paper would cite it." Nothing calibrates it against real reference lists, so the 70 cutoff is a default, not a measured threshold.
- The README claims "fewer hallucinations" from plan-based generation. The repository does not measure hallucinations. The claim rests on the linked paper, which I did not read.
- The `title_validator` asks an LLM whether two titles match. Crossref or arXiv string matching is cheaper and easier to test. Our `lookup.py` already queries those services.
- The pipeline writes BibTeX into a file named `.md`. Minor, but it breaks syntax highlighting and any tool that keys on extension.
- Its own SKILL.md says it is not the related-work writer, which is correct. Do not pull its prompts into prose work.

## Red flags

- The README and SKILL.md install with `curl -sSL ... | bash`. The script fetches SKILL.md into `~/.claude/skills/litllm/`, then installs a Python package from the `main` branch of a git repo with no pinned commit. Installs run as the user with no review step.
- The header comment in `install.sh` names `litllm.dev` as the install host, while the README uses a raw GitHub URL. The repository does not show what serves `litllm.dev`. Check before anyone runs the one-liner.
- No telemetry seen in the files I read. Network calls go to the configured LLM endpoint and to Semantic Scholar, OpenAlex, and arXiv, which the tool needs.

## Read

- README.md
- skill/SKILL.md
- skill/install.sh
- skill/litllm/prompts.py
- skill/litllm/components.py
- skill/litllm/llm_client.py

I did not read `cli.py`, `deep_research.py`, `fetcher.py`, or the tests.

Verdict: low
