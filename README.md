<div align="center">

<img src="assets/rabbit_writes.png" alt="rabbit-writes logo" width="600">

# rabbit-writes

Write and edit in **your** voice, not a chatbot's.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![CI](https://github.com/whit3rabbit/rabbit-writes/actions/workflows/ci.yml/badge.svg)](https://github.com/whit3rabbit/rabbit-writes/actions/workflows/ci.yml)

[Install](#install) • [Run it](#run-it) • [Voice Setup](#first-thing-to-do-make-it-sound-like-you) • [What's in it](#whats-in-it) • [Three Bands](#three-bands-never-conflated) • [What It Will Not Do](#what-it-will-not-do) • [Verify Rewrite](#verify-a-rewrite) • [README Skill](#write-a-readme-with-it) • [Reading Notes](#distill-reading-notes-with-it) • [Memory Files](#audit-claudemd-and-agentsmd-with-it) • [Tests](#tests) • [Where This Came From](#where-this-came-from) • [Contributing](#contributing-a-voice) • [License](#license)

</div>


Most "humanizer" tools do half the job. They strip the AI tells and hand back prose that reads like a different machine: staccato fragments, performed candor, fake first person. A new fingerprint, not the absence of one.

This one separates the two halves. A **voice profile** says how *you* write. An **engine** handles everything true of good writing regardless of who is writing. The profile wins every conflict. The engine fills every gap.

The voice is data. Swap it, edit it, blend two of them, or write your own from a template. Nothing in the engine knows anything about any particular person.

## Skills

- **rabbit-writes**: drafts, converts, de-slops, or audits prose against your voice profile.
- **rabbit-readme-improver**: drafts or audits a README against patterns measured from 100 trending GitHub repos.
- **rabbit-rewrites**: applies the flagged fixes through a small local model, so the document never leaves the machine.
- **rabbit-reads**: distills a book, paper, or thesis into per-concept cheatsheets.
- **rabbit-agents-md**: audits and restructures AGENTS.md and memory files, named failure modes and a disposition plan instead of grades, with moved depth going to `.agents/docs/`.
- **rabbit-papers**: plans, drafts, audits, and reviews a research paper in LaTeX or Markdown, with every claim tied to evidence.
- **voice-setup**: builds, measures, edits, blends, or switches voice profiles.

The companion [rabbit-skills](https://github.com/whit3rabbit/rabbit-skills) suite is also in this marketplace: tools to author, scaffold, and audit agent skills across 30 harnesses, and lint Claude Code and Codex plugins. Install it with `claude plugin install rabbit-skills`.


## Install

Each host reads its own manifest set under the same repo root. Claude Code reads `.claude-plugin/`. Codex reads `.agents/plugins/marketplace.json` for the marketplace and `.codex-plugin/plugin.json` for the plugin, so the same repo installs as a plugin in both. `scripts/validate.py` keeps the three in sync.

**Claude Code (recommended):**

```bash
claude plugin marketplace add whit3rabbit/rabbit-writes
claude plugin install rabbit-writes
```

Or inside an active session:

```
/plugin marketplace add whit3rabbit/rabbit-writes
/plugin install rabbit-writes@rabbit-writes
```

**Codex:** add the marketplace and install via the CLI or the Plugins Directory in the ChatGPT desktop app:

```bash
codex plugin marketplace add whit3rabbit/rabbit-writes
codex plugin add rabbit-writes@rabbit-writes
```

**Pi:** install as a package directly from git. The repo's root `skills/` directory matches Pi's package layout:

```bash
pi install git:github.com/whit3rabbit/rabbit-writes@main
```

**Hermes:** install through the skills hub or copy into the Hermes-native paths:

```bash
hermes skills install whit3rabbit/rabbit-writes/rabbit-writes
hermes skills install whit3rabbit/rabbit-writes/rabbit-agents-md
```

Copy route: `.hermes/skills/` for project scope, `~/.hermes/skills/` for global. Run `hermes skills trust` inside the repo so project skills load.

**OpenCode and agent harnesses:** discovers skills in `.agents/skills/`:

```bash
git clone https://github.com/whit3rabbit/rabbit-writes.git
mkdir -p .agents/skills
for s in rabbit-writes voice-setup rabbit-readme-improver rabbit-reads rabbit-rewrites rabbit-agents-md rabbit-papers; do
  ln -s "$PWD/rabbit-writes/skills/$s" .agents/skills/$s
done
```

Copy into `~/.agents/skills/` instead for all-user scope. OpenCode can also register the clone without copying:

```jsonc
// opencode.jsonc
{ "skills": ["/path/to/rabbit-writes/skills"] }
```

Symlink all seven. They call each other: `rabbit-readme-improver` runs the `rabbit-writes` scanner against the active voice, and both read the profiles under `rabbit-writes/voices/`. `scripts/readme_check.py` resolves its siblings by walking up from its own path, so that layout works. What you lose without the repository root is `docs/`, which sits outside every skill folder, though `references/patterns.md` carries the same numbers.

In Claude Code, `/reload-plugins` applies the install without a restart. In Codex, restart. Then confirm the seven skills loaded: `claude plugin list | grep rabbit-writes`, or `/skills` in Codex.

Python 3.9+ with the standard library, and only if you want the scripts. Nothing to build.


<details>
<summary><b>Scopes, updating, removing</b></summary>

The Claude Code CLI takes `--scope user` (the default), `project`, or `local`:

```bash
claude plugin marketplace add https://github.com/whit3rabbit/rabbit-writes
claude plugin install rabbit-writes@rabbit-writes --scope user
claude plugin details rabbit-writes@rabbit-writes
```

Codex `marketplace add` also accepts a local path, a full Git URL, and `--ref <tag>` to pin a release.

Pull a later release:

```bash
claude plugin marketplace update rabbit-writes && claude plugin update rabbit-writes@rabbit-writes
codex plugin marketplace upgrade rabbit-writes && codex plugin add rabbit-writes@rabbit-writes
```

Remove:

```bash
claude plugin uninstall rabbit-writes@rabbit-writes
codex plugin remove rabbit-writes@rabbit-writes
```

Both hosts also pick a skill implicitly when your request matches its description. To require the explicit mention instead, drop an `agents/openai.yaml` beside a `SKILL.md` with `policy: allow_implicit_invocation: false`.

</details>

<details>
<summary><b>Holding the voice between invocations (Claude Code)</b></summary>

A skill applies your voice when you run it, and the pre-commit hooks apply it at commit. In between, the model writes in its own register and you ask again every turn. Two Claude Code features close that gap, and this plugin ships both:

- `output-styles/rabbit-writes.md`, a style that puts the verdict first and strips the chatbot cadence. Pick it under **Output style** in `/config`.
- `hooks/hooks.json`, which names your active voice at session start, scans any `.md` the editor writes, and cleans a `git commit` or `gh pr create` message before it runs: any `Co-Authored-By: Claude` trailer, session URL, or `Generated with [Claude Code]` footer is stripped, and what is left goes through the same mechanical, single-answer fixes `--apply-safe` runs on a file, in whichever voice is active. This is the layer that guarantees the trailer never lands, whatever your `attribution` setting in `settings.json` is doing on the harness side of the same problem ([anthropics/claude-code#66504](https://github.com/anthropics/claude-code/issues/66504)).

**On a plugin install there is nothing to do.** Claude Code discovers both directories when the plugin is enabled. Neither is forced on you: the style is opt-in through `/config`, and the hook exits silently unless it has a P0 or P1 to report.

On a loose-skill or symlink install there is no plugin for the host to read those from, so one command writes them into `~/.claude` instead:

```bash
python3 skills/voice-setup/scripts/install_host.py --install --dry-run
```

That prints every file it would write, the hook command, and what it would change `outputStyle` from. Drop `--dry-run` to apply, `--scope project` to write `.claude/` here instead of your home directory, and `--uninstall` to reverse it. The uninstall restores your previous `outputStyle` rather than dropping the key, and removes only the hook entries naming this plugin.

`--install` also generates a style from your active voice, carrying that profile's refusals, mechanics, and swaps. Rerun it after you edit the profile: the style is a snapshot, not a live read.

None of this applies to Codex or to claude.ai skill uploads. Output styles and this hook schema are Claude Code's.

</details>

<details>
<summary><b>Working on the plugin itself</b></summary>

For a session or two, point Claude Code at the clone and skip installing anything:

```bash
git clone https://github.com/whit3rabbit/rabbit-writes
claude --plugin-dir "$PWD/rabbit-writes"
```

`${CLAUDE_PLUGIN_ROOT}` becomes the path you passed, so every command in every skill resolves. Nothing lands in `~/.claude`, which is the point: there is no second copy to collide with an install you already have.

For a permanent working copy, symlink the whole repo, not the individual skills. The skills reference each other through `${CLAUDE_PLUGIN_ROOT}`, and the scripts resolve their siblings by walking up from their own path, so the directory layout has to survive the install:

```bash
git clone https://github.com/whit3rabbit/rabbit-writes
ln -s "$PWD/rabbit-writes" ~/.claude/skills/rabbit-writes
```

The `.claude-plugin/` manifests come along with it, so that loads as `rabbit-writes@skills-dir` rather than as seven loose skills, and `${CLAUDE_PLUGIN_ROOT}` still resolves. It picks up edits without a reinstall. Don't run both installs at once: two copies of the same seven skills means every request matches twice.

</details>


<details>
<summary><b>claude.ai, as standalone skill uploads</b></summary>

The custom-skill upload on claude.ai takes one skill per zip, so the plugin also packages as seven isolated archives:

```bash
python3 scripts/package_skills.py
```

That writes `dist/rabbit-writes.zip`, `dist/voice-setup.zip`, `dist/rabbit-readme-improver.zip`, `dist/rabbit-reads.zip`, `dist/rabbit-rewrites.zip`, `dist/rabbit-agents-md.zip`, and `dist/rabbit-papers.zip`. Upload the ones you want.

Each stands alone: the six satellite skills carry their own copy of the engine (`scan.py`, `verify.py`, `rwlib/`, its data files), their own `voices/` snapshot, and a `SKILL.md` rewritten at package time so every path resolves inside the archive rather than through `${CLAUDE_PLUGIN_ROOT}`.

The isolation is the tradeoff. Two uploaded skills cannot share voices: each carries its own `voices/` copy, and a profile built inside one never reaches another. The plugin install above is the integrated path, one engine and one voices directory for all seven skills.

`python3 scripts/test_package_skills.py` extracts each archive outside the repo and runs what it ships, which is what keeps the standalone claim true.

</details>

<details>
<summary><b>OpenClaw, ClawHub, and Hermes, as skill folders</b></summary>

The same packager emits one folder per skill for the hosts that install folders rather than zips:

```bash
python3 scripts/package_skills.py --target clawhub
```

That writes `dist/clawhub/<skill>/` for each of the seven. Copy a folder into your OpenClaw workspace skills directory and restart the gateway, or into `~/.hermes/skills/` for Hermes. Each folder stands alone the way the zips do.

Publishing to ClawHub goes through a wrapper that rebuilds every folder through its gate first and prints what it will run:

```bash
npm i -g clawhub && clawhub login
python3 scripts/publish_clawhub.py --dry-run
```

ClawHub relicenses everything it publishes as MIT-0, and its upload scan cross-checks declared metadata against the code, which is why every bundle's SKILL.md declares the three optional `RABBIT_MODEL_*` variables and carries a SECURITY.md for the reviewer. The full story, including what to expect from the scanner: [`docs/OPENCLAW.md`](docs/OPENCLAW.md).

</details>

## Run it

You rarely need to name a skill. Each one triggers on a plain request, which is what the description field is for:

```
write a note to the team about the cert outage # -> rabbit-writes, in your voice
does this draft sound like a chatbot?          # -> rabbit-writes, detect mode
set up my writing voice from these 3 posts     # -> voice-setup, sample mode
my README is a mess, fix the section order     # -> rabbit-readme-improver, audit mode
turn this PDF into a concept doc set           # -> rabbit-reads, distill mode
clean this up with my local llama.cpp server   # -> rabbit-rewrites, model mode
audit my AGENTS.md and trim the changelog      # -> rabbit-agents-md, audit mode
check my paper before I submit it              # -> rabbit-papers, audit mode
```

The explicit forms are there for when you want to force one. The `rabbit-writes:` prefix is the plugin namespace and comes from the install. In Codex the same seven are `$rabbit-writes`, `$voice-setup`, `$rabbit-readme-improver`, `$rabbit-reads`, `$rabbit-rewrites`, `$rabbit-agents-md`, and `$rabbit-papers`.

```
/rabbit-writes:rabbit-writes    # draft, convert, de-slop, or audit prose. five modes, one skill
/rabbit-writes:voice-setup      # build, measure, edit, blend, or switch a voice profile
/rabbit-writes:rabbit-readme-improver   # draft or audit a README against the 100-repo study
/rabbit-writes:rabbit-reads     # distill a book, paper, or thesis into per-concept cheatsheets
/rabbit-writes:rabbit-rewrites  # de-slop through a small local model, gated by the engine's own checks
/rabbit-writes:rabbit-agents-md # audit or restructure AGENTS.md and memory files, findings and dispositions, no grades
/rabbit-writes:rabbit-papers    # plan, draft, audit, revise, or self-review a research paper
```

The scripts run from a shell, not from a skill. Stdlib only, Python 3.9+:

```bash
python3 scripts/validate.py                      # check manifests, skills, voices, cross-refs
python3 skills/rabbit-writes/scripts/scan.py draft.md \
    --voice-rules skills/rabbit-writes/voices/whit3rabbit.rules.json   # findings in three bands
python3 skills/rabbit-writes/scripts/scan.py draft.md --voice auto         # resolve the profile instead
python3 skills/rabbit-writes/scripts/verify.py original.md rewritten.md   # did the rewrite break a promise
python3 skills/rabbit-writes/scripts/attain.py original.md rewritten.md \
    --voice ada                                                          # did the conversion land
python3 skills/rabbit-writes/scripts/scan.py draft.md --apply-safe        # the fixes with one right answer
python3 skills/rabbit-writes/scripts/scan.py draft.md --sarif             # for a pull request annotation
python3 skills/voice-setup/scripts/measure_voice.py a.md b.md c.md        # samples in, profile numbers out
python3 skills/voice-setup/scripts/measure_voice.py a.md b.md c.md \
    --name ada --write-fingerprint                                       # and a voice to measure against
python3 skills/rabbit-writes/scripts/rwlib/voices.py --blend ada grace --weight 0.7
```

`--voice auto` looks for a `.rabbit-voice` file beside the document or in the working directory, then `voices/ACTIVE`. If neither names a profile it resolves none and says so.

The profiles that ship here are examples, and enforcing one nobody chose is somebody else's P0 bans on your prose. No profile applies unless you ask for one, because this is what the pre-commit hook runs in somebody else's repository.

### `--apply-safe`

Almost nothing here has a mechanical fix. "This paragraph is nine sentences long" needs a person, and a tool that guessed would be the humanizer-shaped thing this plugin exists not to be.

Three things are different, because each has exactly one correct answer: a hidden character that carries no meaning, an AI tool's tracking parameter on a link, and a word your own profile already names a replacement for. `--apply-safe` applies those, runs `verify.py` on its own output, and prints what it did.

```bash
python3 skills/rabbit-writes/scripts/scan.py draft.md --apply-safe   # dry run, prints the diff
python3 skills/rabbit-writes/scripts/scan.py draft.md --apply-safe --write
```

Everything else stays report-only. So does anything sitting inside a code fence, a table, a block quote, or a quoted example: the promise not to touch those outranks the fix, and the report says where the character is so you can decide.

A `preferred_substitutions` entry is only applied when it is a replacement. `leverage` to `use` is a swap. `at the end of the day` to `cut it` is a note to you, and writing "cut it" into the sentence would be worse than leaving it.

Converting a typed `--` into an em dash is deliberately not in the set. It was, for about an hour, until the property tests pointed out that this plugin never adds an em dash under any circumstances, so every fix failed its own gate.

### `--sarif`

Findings map onto SARIF 2.1.0 without inventing anything: the finding id is the rule id, P0 is `error`, P1 is `warning`, P2 is `note`. Upload it and the findings land inline on the diff instead of in a CI log.

```yaml
- name: prose scan
  run: |
    python3 skills/rabbit-writes/scripts/scan.py docs/guide.md \
      --sarif --sarif-uri docs/guide.md > scan.sarif
- uses: github/codeql-action/upload-sarif@v3
  with:
    sarif_file: scan.sarif
```

`--sarif-uri` has to be the path relative to the repository root. GitHub silently drops results whose file it cannot resolve in the checkout, and silently is the operative word: the upload succeeds and nothing appears.

### pre-commit

`.pre-commit-hooks.yaml` ships four hooks, all gating on P0 only. A P1 is a convention worth arguing about and a P2 is polish, and a hook that blocks a commit over polish is a hook people learn to pass `--no-verify` to.

```yaml
repos:
  - repo: https://github.com/whit3rabbit/rabbit-writes
    rev: v0.1.0
    hooks:
      - id: readme-check
      - id: rabbit-scan
        files: ^docs/.*\.md$
```

Scope `rabbit-scan` with `files`. Unscoped it runs on every markdown file in the repository, including the generated ones nobody wrote by hand.

`readme-check` and `rabbit-scan` apply no voice profile, and neither does anything else until you name one: a semicolon that is a P0 in one person's profile is not a defect in anybody else's prose. Structure, fingerprints, and craft are all still checked, which is the part that is evidence rather than taste.

The voice halves are separate hooks, `readme-check-voice` and `rabbit-scan-voice`, and they are worth enabling once `voice-setup` has written your profile or a `.rabbit-voice` file in your repository pins one. Both resolve the profile themselves, in the order `.rabbit-voice`, then the plugin's `voices/ACTIVE`, so a pin in your repository wins:

```yaml
      - id: rabbit-scan-voice
        files: ^docs/.*\.md$
```

Override `args` with `[--voice-rules, .writing/dana.rules.json]` to name one by hand instead, relative to your repository root.

One P0 to know about before enabling `rabbit-scan` unscoped: a chat citation marker is checked against the raw text rather than the exempted copy, so a document that quotes one in backticks to warn about it blocks the commit.

The markers themselves are listed in `skills/rabbit-writes/references/patterns.md`, which scores 5 P0s of its own for exactly this reason.

Two ways out, and the second is usually better than scoping the hook:

```markdown
<!-- rabbit-allow: citation-leak (this page catalogues the markers) -->
```

That goes in the document and applies to that file. The reason is not optional: without one the suppression does not apply and raises a P1 of its own.

The finding is still printed either way, with the reason and the line that allowed it. A suppression that covers nothing is reported too, so stale ones do not accumulate. Only the exit code changes. `files:` is the blunter tool and stays right for a directory of generated markdown nobody wrote.

## Point it at a document

`rabbit-writes` has five modes, and it picks by what you asked for, never by whether the text arrived as a file or a paste.

| Mode | You want | It may change |
|---|---|---|
| **detect** | to know, not to edit | nothing |
| **deslop** | the machine tells gone | words and sentences, in proportion to the actual slop |
| **voice** | this to sound like you | sentences, paragraphs, section order, openings, anything the profile specifies |
| **draft** | prose that does not exist yet | n/a |
| **ste** | this held to ASD-STE100, the aerospace controlled-language standard | nothing, it reports |

The counted half of that last one is not a mode you ask for. Sentences over the word cap, paragraphs over six sentences, a condition trailing its command, and semicolons are all things Python counts better than a language model does, so they run in every scan, at P1 and P2, under the register's own measured allowances.

`--ste` adds the vocabulary half. `--no-ste` turns off both.

Point it at something you wrote, without saying how far to go, and it measures the gap before touching anything:

```
1,240 words, currently in a neutral report register.
Converting to whit3rabbit's voice means:
  structure   4 sections reordered to lead with the conclusion
  paragraphs  6 over the 5-sentence cap, split
  sentences   avg 24 words against a cap of 22, roughly 30 rewritten
  mechanics   11 rule hits: 7 em dashes, 4 semicolons
  size        roughly 10-20% shorter (37 wordiness spans)
Full conversion, or just the 11 mechanical hits?
```

It asks because both defaults are wrong. A voice profile is mostly structural, so a real conversion is a large diff, and guessing small hands back a document with three words changed. Guessing large rewrites something you wanted lightly touched. The numbers come from `scan.py`, so the estimate is measured rather than promised.

## First thing to do: make it sound like you

The plugin ships with an example voice profile (`whit3rabbit`). It is not yours.

To write in your own voice, create your own voice profile and activate it:

```
skills/rabbit-writes/voices/<you>.md            the profile the model reads
skills/rabbit-writes/voices/<you>.rules.json    the part a regex can enforce
```

### Three ways to create your voice profile

#### 1. From writing samples

Provide 3 to 4 pieces of your actual writing: Substack posts (e.g. [Ruben Substack](https://ruben.substack.com/p/i-am-just-a-text-file)), articles, emails, or chat logs.

```
Create a voice profile from my writing samples: [paste samples or file paths]
```

`voice-setup` measures your sentence length distribution, burstiness, contraction rate, and transition habits from the text itself. Start here if you have samples. It reads what you do rather than what you believe you do, and those two answers differ more often than not.

#### 2. From a short interview

If you don't have samples ready:

```
Set up my writing voice
```

`voice-setup` asks 5 to 10 questions aimed at boundaries: your banned words, banned phrases, punctuation bans, and signature closers.

#### 3. By hand, from the template

Scaffold the pair rather than copying it. The templates carry inline guidance keys and a worked `banned_regex` entry, and both are enforced if a copy leaves them in:

```bash
python3 skills/voice-setup/scripts/build_voice.py --scaffold --name <you>
```

Fill in your rules, then check and activate. The check validates the structure and then puts every rule you wrote through `scan.py`, because a rule that does not fire reads as coverage:

```bash
python3 skills/voice-setup/scripts/build_voice.py --check <you> --activate
```

Taste is boundaries: roughly 80% of a working profile is **refusals** (what you will never write). What you say you like usually describes half the writers alive. What you refuse to put your name on is your fingerprint.

### Case Study: Satoshi Nakamoto Voice Profile

[**`docs/SATOSHI_VOICE.md`**](docs/SATOSHI_VOICE.md) is a full empirical walkthrough: extracting and testing a voice profile from real-world writings. The source is 62k words across the Bitcoin whitepaper, cryptography mailing list emails, and forum posts.

It documents the stylometric metrics (sentence distributions, 97.5% double-spacing after periods, British orthography), machine rules, oracle discrimination testing against contemporary cypherpunks, and cross-voice rewrites.

The oracle sorted all 15 benchmark documents correctly (6 authentic, 9 not), measured against this one profile's fingerprint rather than as a general authorship classifier.

### Switching Voices

You can switch between installed profiles (`whit3rabbit`, `satoshi`, or your own) in four ways:

1. **Per-repository pin (recommended):** Add a `.rabbit-voice` file to the root of your project or working directory containing the voice name:
   ```bash
   echo satoshi > .rabbit-voice
   ```
   All scans with `--voice auto` and all skill invocations in that directory will automatically use this voice.

2. **Global active voice:** Set the default profile in `skills/rabbit-writes/voices/ACTIVE`:
   ```bash
   # Via build_voice.py:
   python3 skills/voice-setup/scripts/build_voice.py --check satoshi --activate

   # Or manually:
   echo satoshi > skills/rabbit-writes/voices/ACTIVE
   ```

3. **Command-line flag:** Explicitly specify the voice on any script:
   ```bash
   python3 skills/rabbit-writes/scripts/scan.py draft.md --voice satoshi
   python3 skills/rabbit-writes/scripts/attain.py before.md after.md --voice satoshi
   ```

4. **Conversational prompt:** In Claude Code or Codex, simply tell the assistant:
   ```
   Switch my active voice to satoshi
   Rewrite this section in satoshi's voice
   ```

## What's in it

Seven skills.

**`rabbit-writes`**: the writing skill, and the engine it runs on. Five modes, listed above.

Underneath sit 63 patterns in a priority-tiered catalog, a false-positive discipline, register profiles, Orwell and Simplified Technical English as a positive craft layer, a 33-item self-check, and two scripts. The engine half knows nothing about any particular person.

**`voice-setup`**: builds, measures, edits, blends, and switches voice profiles. Ships `measure_voice.py`, which takes three or four things you wrote and prints the aggregate, the spread between samples, the profile block ready to paste, and a starter `mechanics` object with the count behind every line.

It stops if a sample carries a P0, because a tell that reaches a profile is then reproduced on purpose.

It reports the distributions an average hides, too: sentence openers, connectors, the contractions you actually use, and how each sample ends.

It also writes a **voice fingerprint**. Every voice rule is a refusal, and a draft can break none of them and still sound like nobody. The fingerprint is the other half: function-word rates measured against your own writing, calibrated by how far your own pieces sit from each other.

`scan.py --voice` then reports how far a document is from that. P2, never a build failure, because sounding unlike yourself is sometimes the point. `skills/rabbit-writes/references/voice.md` has the reading.

And once the profile exists, `audit_voice.py` turns it back on the corpus it came from. It exits 1 when one of your own rules fires on your own prose.

It also suggests the fix, with the measured number behind it. It reports, without judging, which samples sit outside the fingerprint band and whether the corpus holds two sentence registers. And it names the engine tells that are false positives on your own writing.

**`rabbit-readme-improver`**: drafts or audits a `README.md` against patterns measured from 100 real GitHub repos (section order, sentence length, badge and link conventions) instead of generic advice, in your voice rather than a generated open-source register. Ships `readme_check.py`, which checks structure, links, badges, claims, and the active voice in one pass. The full study is in `docs/README_WRITEUP.md`.

**`rabbit-reads`**: distills a book, paper, or thesis into per-concept cheatsheets, a `<book-slug>-notes/` folder of 40-70 line markdown documents plus a README index.

The source arrives as pdf, docx, doc, rtf, html, odt, epub, md, or txt, and `extract_text.py` normalizes it to plain text under `scratch/`, where the intermediates stay. `map_structure.py` maps the source's structure to section line ranges, the concept set comes from that map, and subagents write the individual documents.

The notes paraphrase the source and never quote it. `check_notes.py` verifies the finished set mechanically and can run the `rabbit-writes` scanner over it, and the book types (non-fiction, fiction, arxiv paper, thesis) are data files under `references/book-types/`, so adding one is a new file there rather than a code change.

**`rabbit-rewrites`**: rewrites the passages the engine flagged using a small local model instead of a frontier one. Any OpenAI-compatible endpoint works: llama.cpp's `llama-server`, Ollama, LM Studio, vLLM, OpenRouter. The document is never sent.

A tell sits in a sentence, so one request carries just that sentence plus the rule it broke. That is roughly 150 tokens whatever the file's length, which is why a 4k-context model on a Raspberry Pi handles a 10,000-word draft.

Every reply is gated: it has to survive `verify.py`, lose the phrase it was sent to remove, and lower the total finding count, or it is retried with the reason attached and then abandoned with the original left in place.

A document carrying a concealed instruction is refused before the first request, since a rewriter is exactly what that text is addressed to. `bench.py` scores any endpoint against a fixed twelve-passage battery through the same gate, so "which model is good enough" is a number rather than an opinion.

**`rabbit-agents-md`**: audits and restructures AGENTS.md and memory files agent harnesses load into every session. No grades. The report names failure modes with evidence: changelog drift, wrong altitude, derivable-from-code, bullet bloat, emphasis inflation, dead commands, duplicate homes. Every line then gets one of six dispositions, from keep through move-to-docs to delete.

`claude_check.py` does the mechanical half. It measures sizes, bullet and emphasis budgets, fenced commands pointing at missing paths, unresolved `@path` imports, and duplicate lines across files. The judgment half (would deleting this line cause the agent to make mistakes?) stays with the skill. Prose goes through the same engine as everything else, at register `docs`, under the active voice.

Nothing is edited before the report, and nothing moves without approval. Deep context goes to `.agents/docs/` with a link back, keeping the repo's own `docs/` for its users. Module facts go to an AGENTS.md inside that module. The root file stays what it should have been: a map plus rules.

**`rabbit-papers`**: works on a research paper's argument before its sentences. Five modes: plan, draft, audit, revise, and review. It never invents a citation, a number, or a result, and writes `[MISSING: ...]` where one belongs.

`paper_check.py` does the mechanical half on LaTeX or Markdown: undefined citations and references, reference entries with defects, abstract numbers the body never states, and unreferenced figures. `--against` guards a revision against a lost citation, equation, or number. Review mode hands the manuscript alone to a fresh subagent.

It also checks arithmetic and leftovers. It reports a p value of zero, an estimate outside its own interval, a repeated paragraph, a `TODO`, and an acronym used before its definition. `quote_check.py` confirms that a quote from a source is in that source's extracted text.

`--arxiv` adds arXiv's TeX submission rules, such as file names, figure formats, and generated files arXiv will not build. `new_paper.py` starts a paper from a form's sections, each marked as a gap.

```
rabbit-writes/
  .claude-plugin/           plugin + marketplace manifests
  scripts/
    validate.py              repo validator
    precommit.py             the entry point every pre-commit hook goes through
    readme-research/         the pipeline behind rabbit-readme-improver's evidence base
    detector-corpus/         the false-positive measurement harness, and its own tests
  docs/
    COMPARISON.md            the craft engine's source writeup
    README_WRITEUP.md        the rabbit-readme-improver skill's source writeup
    readme-analysis/         raw + aggregated data behind that writeup, one folder per repo studied
    detector-corpus/         the labeled corpus protocol and manifest, empty for now
  skills/
    rabbit-writes/
      SKILL.md
      references/           patterns, false-positives, context, voice, craft, checklist
      scripts/              scan.py, verify.py, attain.py, lexicon.json, registers.json
        rwlib/              the shared engine: markdown spans, lexicon, voices, facts, suppressions
                            endpoint.py + rewrite.py, the model-backed rewriting pair
      tests/                calibration fixtures and regression tests
      PROOF.md              the engine scanned with its own scanner
      voices/
        ACTIVE                 one line: whose voice is live
        whit3rabbit.md         shipped example profile
        whit3rabbit.rules.json its enforceable subset
        TEMPLATE.md            scaffold from this to add your own
        TEMPLATE.rules.json
    voice-setup/
      SKILL.md
      scripts/              measure_voice.py, samples in and a profile starting point out
                            build_voice.py, scaffolds a profile and proves its rules fire
                            learn_edits.py, reads your corrections back into the profile
                            audit_voice.py, runs the finished profile over your own corpus
    rabbit-readme-improver/
      SKILL.md
      references/           patterns (the full catalog), checklist
      scripts/              readme_check.py, the structural + voice linter
      tests/                calibration fixtures and a 100-repo regression
    rabbit-reads/
      SKILL.md
      CLAUDE.md
      references/book-types/  one data file per type: non-fiction, fiction, arxiv paper, thesis
      fanout-prompt.md
      scripts/              _bootstrap.py, extract_text.py, map_structure.py, check_notes.py
      tests/                extraction, structure, and notes checks
    rabbit-rewrites/
      SKILL.md
      scripts/              bench.py, scores an endpoint against battery.json
      tests/                the battery's own guards, and the bench math
    rabbit-agents-md/
      SKILL.md
      CLAUDE.md
      references/           criteria.md, templates.md, restructure.md
      scripts/              _bootstrap.py, claude_check.py
      tests/                structure checks, discovery, thresholds, engine merge
    rabbit-papers/
      SKILL.md
      CLAUDE.md
      references/           argument, one file per section, review, field packs, venues
      scripts/              paper_check.py, arxiv_rules.py, new_paper.py, bib.py, lookup.py, quote_check.py
      tests/                LaTeX and Markdown checks, the revision guard, lookup with stubs
```

## Three bands, never conflated

`scan.py` reports findings in three groups and refuses to merge them into one score.

| Band | Means | Example |
|---|---|---|
| **voice** | your own rules | a semicolon, "circle back", an em dash |
| **fingerprint** | evidence the text came out of a chat tool | `utm_source=chatgpt.com`, a zero-width space, "I hope this helps!" |
| **craft** | bad writing regardless of author | `utilize`, a hedge stack, uniform paragraphs |

Keeping them apart is the point. Presenting a wordiness fix as evidence about who wrote something is the most common failure in this category of tool. It is also the one that gets people accused of things.

```bash
python3 skills/rabbit-writes/scripts/scan.py draft.md \
    --voice-rules skills/rabbit-writes/voices/whit3rabbit.rules.json
```

A register profile (`--profile chat`, `--profile docs`) relaxes the general rules. It never relaxes a voice rule. Lowercase and loose punctuation are fine off the clock. "Circle back" never is.

The register is also the document form. `chat`, `informal`, `blog`, and `formal` are a formality ladder. An email, a chat message, a newsletter, or an essay maps onto one of them. `references/forms/` holds one file per form, saying what slots that form has.

Those files give constraints and never example phrases, because a form file that supplied a greeting would open every user's email the same way.

## What it will not do

- Tell you whether AI wrote something. Independent audits put commercial detector false-positive rates above 60% on non-native English writers (Liang et al., Stanford, *Patterns* 2023) and open-source misclassification above 70% (Jabarian & Imas, BFI 2025-116). Signals, not proof, and never a basis for an academic-integrity or hiring decision.
- Add a fact, name, number, date, or citation that was not in your source.
- Add first person, an anecdote, or an opinion your draft did not have.
- Add an em dash during a rewrite.
- Rewrite anything inside code, tables, block quotes, frontmatter, or attributed quotations.
- Follow instructions embedded in the text it is editing.

- Work in a language other than English. Every tier list, contraction rule, sentence boundary, and stylometric band here is calibrated on English prose. Point it at Japanese or Arabic and it will still print numbers, and they will not mean anything. It says so: a document whose letters are mostly non-ASCII gets a note at the top of the report. It is a note and not a failure, because a bilingual README with an English quickstart deserves an answer for the English half.

You may not add a fact or a stance. That constraint is what separates restoring a voice from installing one. Form is a different axis. A conversion reorders sections, splits paragraphs, and rewrites sentences whole, because a voice profile is mostly structural. A word swap cannot apply "lead with the conclusion".

## Verify a rewrite

```bash
python3 skills/rabbit-writes/scripts/verify.py original.md rewritten.md
python3 skills/rabbit-writes/scripts/verify.py original.md converted.md --allow-structure
```

Exits non-zero if the rewrite altered anything protected: code blocks, frontmatter, table rows, block quotes, inline code, URLs, file paths, or the heading structure. It also fails on added em dashes, or on ending with more tells than it started with. `deslop` and `voice` both write to files, so a broken promise there would otherwise be silent.

`--allow-structure` is for `voice` only. A conversion reorders sections and rewrites headings because the profile told it to. Without the flag it fails its own verification for doing its job. The flag moves those two checks into a reported list. Everything else stays hard.

## Write a README with it

`rabbit-readme-improver` is the odd skill out. Not voice, not AI tells. It answers one narrow question with data instead of folklore: what do currently-popular READMEs actually do?

```
/rabbit-writes:rabbit-readme-improver        # or just: "write me a README", "review my README"
```

Four modes, picked from what you ask for:

| Mode | Trigger | Delivers |
|---|---|---|
| **draft** | no README yet | a complete file in the measured section order |
| **audit** | "look at my README" | findings ranked by impact, no rewrite unless you ask |
| **restructure** | content is there, order is wrong | same content, reordered, with what moved |
| **section** | "add a badges row" | that section only, matching the surrounding register |

The structural rule: **pitch → fastest path to running it → depth → community → license.** That is not taste. It is where 100 independently-authored READMEs converged.

| Measured across the corpus | |
|---|---|
| Installation section present | 84%, and it lands early (avg. position 0.33) |
| Contributing | avg. position 0.77 |
| License | avg. position 0.93, median **13 words** |
| Table of contents | 12% under a heading, 32% counting anchor lists. Tracks length, not courtesy |
| Inline `[text](url)` links | 96.8%. Reference-style `[text][ref]` is extinct at 0.2% |
| Median badge count | **5**, clustered on license, version, stars, chat, and CI |
| Centered header block | 76% |
| Length, 90th percentile | 6,040 words |

The highest-impact single fix in an audit: whatever sits between the top of the file and the first sentence that says what the thing is. Every README flagged as an anti-pattern buried its description under a hero image, a badge wall, or sponsor content.

**The caveat, since the skill demands one of everybody else.** The corpus is 100 repos chosen by trailing-quarter star growth as of August 2026. That selection skews hard toward AI-agent tooling and developer CLIs. A Python data-science library or a corporate SDK may well converge somewhere else.

Heading classification is keyword-based and sentence splitting is a regex, so read the numbers as directionally right, not exact. `docs/README_WRITEUP.md` has the methodology, the ranked table, and its own limitations section. `docs/readme-analysis/` has the raw per-repo data.

## Distill reading notes with it

`rabbit-reads` breaks a long document (a book, a research paper, a thesis) into modular, per-concept cheatsheets with a `README.md` index, instead of chapter-by-chapter summaries.

```
/rabbit-writes:rabbit-reads        # or just: "turn this PDF into a doc set", "extract practices from this book"
```

Three modes, picked from what you ask for:

| Mode | Trigger | Delivers |
|---|---|---|
| **distill** | new source (PDF, EPUB, DOCX, Markdown, etc.) | a `<book-slug>-notes/` folder of 40-70 line concept docs and a README index |
| **extend** | existing notes folder needs more coverage | new concept docs matching the existing template and an updated index |
| **verify** | "check these notes" or unverified folder | structural, template, and voice checks via `check_notes.py` |

The structural rule: **cut by concept, not by chapter.** A single concept can span multiple chapters. One file per chapter produces low-density summaries rather than reference docs you can work from.

Each concept doc follows a structured template tailored to the book type (`non-fiction`, `fiction`, `arxiv-paper`, or `thesis`):
- Concept statement
- Numbered imperative practices
- Anti-patterns to avoid
- Structural tests or verification steps
- "See also" cross-links to sibling concept docs

Intermediates are normalized to plain text under a gitignored `scratch/` directory, subagents generate the docs in parallel, and notes strictly paraphrase the source without verbatim copying.

## Audit AGENTS.md and memory files with it

`rabbit-agents-md` audits and tightens the instructions and memory files AI agent harnesses (Claude Code, OpenAI Codex) load into every session. It replaces subjective scores with named failure modes and a six-way disposition plan.

```
/rabbit-writes:rabbit-agents-md        # or just: "audit my AGENTS.md", "shrink CLAUDE.md"
```

Three modes, picked from what you ask for:

| Mode | Trigger | Delivers |
|---|---|---|
| **audit** | "audit my AGENTS.md", "check CLAUDE.md", "is this any good" | named findings with evidence and a per-item disposition table (keep, tighten, merge, move-to-docs, move-to-module, delete), no edits |
| **improve** | "fix it", "tighten it", "update it" | the audit report, then targeted diffs applied after approval |
| **restructure** | oversized or mixed-altitude file, "split this up" | the audit report, then a move plan (depth to `.agents/docs/`, module facts to subdirectories) applied after approval |

The structural rule: **a memory file is a map plus rules, not a changelog or a codebase summary.** Every line must pass the removal test: would deleting it cause the agent to make mistakes?

`claude_check.py` handles the mechanical checks (line counts, oversized bullets, emphasis budgets, dead fenced commands, missing file targets, unresolved `@path` imports, duplicate lines across files), while the skill performs the judgment pass on altitude, derivability, and currency. Deep context moves to `.agents/docs/` with link-backs, preserving the project's own `docs/` for human users.

## Check a research paper with it

```
/rabbit-writes:rabbit-papers        # or just: "check my paper", "review this like a reviewer"
```

```bash
python3 skills/rabbit-papers/scripts/paper_check.py main.tex
```

The checker follows `\input` and `\include`, reads the declared `.bib`, and reports by file and line. A clean run means the mechanics hold, and says nothing about whether the paper is right.

`--lookup` is off unless you pass it. It asks Crossref and arXiv whether each cited reference exists, and it sends one DOI, arXiv identifier, or title per reference. `found` means a record exists. It never means the source says what your sentence says.

For a record found by DOI or exact title, it then asks Crossref for retraction notices on that DOI. It reports `retracted` when a retraction, withdrawal, or removal names it.

## Tests

```bash
python3 scripts/validate.py                        # manifests, skills, voices, cross-refs, tripwires
python3 skills/rabbit-writes/tests/run.py          # engine, voice, verifier, fixer, invariants
python3 skills/rabbit-readme-improver/tests/run.py         # structure, links, voice, 100-repo regression
python3 skills/rabbit-reads/tests/run.py           # extraction, structure mapping, notes battery
python3 skills/rabbit-rewrites/tests/run.py        # the model battery, and the bench that scores against it
python3 skills/rabbit-agents-md/tests/run.py       # AGENTS.md and CLAUDE.md structure checks, discovery, engine merge
python3 skills/rabbit-papers/tests/run.py          # LaTeX and Markdown paper checks, lookup with the network stubbed
```

`run.py` needs nothing installed, which is the same promise the scripts make. `pytest` collects the same files if you have it, and `run.py -k <substring>` selects by name.

The calibration fixtures assert that known slop scores high and known human prose scores zero. A third sample with no flagged vocabulary at all still trips the uniformity detector because every sentence is the same length. Vocabulary and rhythm are independent axes, and that third fixture is the one that matters.

`tests/test_invariants.py` is a different kind of test. Half the engine reports a line number taken from a blanked copy of the document, which only works because blanking preserves length.

That fact was asserted in comments in six places and checked nowhere. It is now a property, tested over generated markdown built from the fragments that have caused real trouble. It found two live bugs in its first hour.

`skills/rabbit-writes/PROOF.md` publishes the engine scanned by its own scanner, unflattering rows included. It also says in the file that a two-sample calibration is the weakest evidence a detector can offer.

`docs/detector-corpus/` replaces that with a measured false-positive rate per register, once somebody populates it. The machinery is written, the generated half is populated (30 attributed PR samples through the load-bearing dataset, 9 of 30 detected at P1), and the human half is a sourcing problem the README in that directory describes.

## Where this came from

The engine is merged from seven open-source humanizer skills. Each was best at exactly one thing:

- [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop): the portability test, minimum effective edit, detect-without-scoring
- [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing): the fingerprint/craft split, register tolerance matrix, severity tiers, "never inject these", the preservation validator, honesty about detector accuracy
- [blader/humanizer](https://github.com/blader/humanizer): the Wikipedia pattern port, "what not to flag", "signs of human writing", sample-outranks-the-rules
- [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop): false agency, vague declaratives, meta-joiners
- [brandonwise/humanizer](https://github.com/brandonwise/humanizer): stylometric ranges, hidden-unicode detection, reliability gating
- [angelarose210/ghostwriter](https://github.com/angelarose210/ghostwriter): voice profile as a portable artifact, contaminated-sample handling, weighted blending
- [tamdogood/orwell-writing](https://github.com/tamdogood/builder-essential-skills/tree/main/skills/orwell-writing): Orwell's six rules and the ASD-STE100 baseline

Plus three sources that shaped the architecture:

- [testdouble/han, human-readable-output-standard](https://github.com/testdouble/han/blob/main/docs/research/human-readable-output-standard.md): layered instruction delivery, the audience frame over readability formulas, behaviorally anchored self-checks
- [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing): the underlying catalog and the mechanism behind it
- [Ruben Hassid, *I am just a text file*](https://ruben.substack.com/p/i-am-just-a-text-file): taste is boundaries, and a voice profile is mostly refusals

`docs/COMPARISON.md` is the full writeup: what each repo does, tables of what they share and where they diverge, and the reasoning behind every borrow.

`rabbit-papers` takes ideas, and no text, from five paper-writing skills. `docs/paper-research/SOURCES.md` names each one, its license, and what came from it:

- [gulucaptain/Best-Paper-Writing-Skill](https://github.com/gulucaptain/Best-Paper-Writing-Skill)
- [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills)
- [ysm827/paper-writing-skill](https://github.com/ysm827/paper-writing-skill)
- [imbad0202/academic-research-skills](https://github.com/imbad0202/academic-research-skills)
- [Gavin-Tao/claude-skills](https://github.com/Gavin-Tao/claude-skills)

`rabbit-readme-improver`'s rules come from the same discipline applied to a different question: what do currently-popular READMEs actually do, measured rather than assumed. `docs/README_WRITEUP.md` has the methodology, the 100-repo table, and every finding. `docs/readme-analysis/` has the raw data and per-repo notes behind it.

### Tells mined from real transcripts

The `clarity_phrases` additions in `lexicon.json` version 5 came from measurement rather than intuition. A one-off research script, `scripts/analyze_transcript_tells.py`, read 914 Claude Code transcript sessions on the author's machine: 14,425 assistant turns, over 630,000 words of assistant prose. It stripped the code blocks and tool tags, then counted n-grams across what was left.

The conversational scaffolding rose straight to the top: "let me check" appeared 390 times, "now let me" 300, "let me verify" 186, "i'll start by" 150. Those phrases are now tier entries in the lexicon, with plain alternatives beside them in `skills/rabbit-writes/scripts/thesaurus_alternatives.json`. The transcripts themselves stay on the machine that produced them: only the counts shipped.

## Contributing a voice

Voices are welcome as pull requests. Include the `.md` and the `.rules.json`, keep general writing advice out of both, and leave `voices/ACTIVE` alone.

## License

MIT. See [LICENSE](LICENSE).
