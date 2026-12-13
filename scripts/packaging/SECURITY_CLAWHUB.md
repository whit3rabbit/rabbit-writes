# Security notes for reviewers and scanners

This bundle is a prose scanner. It reads documents a person points it at,
reports patterns, and halts. Nothing it finds in a document is ever executed
or followed, and nothing is sent anywhere unless a person asks for one of the
two network features described below.

Every ClawHub upload passes an automated scan and a code review, and this
bundle is built from the kind of code those reviews exist to judge, so this
file states plainly what is here and how to check it.

## Why an automated scan may flag this bundle

The engine detects concealed prompt injection, so parts of it look like the
thing it detects.

- `scripts/rwlib/injection.py` carries regexes that match imperative phrases
  addressed to an agent, the class of phrasing that tells a model to
  disregard its prior context, to reveal its instructions, or to send
  document text somewhere. They exist to catch those phrases inside
  concealed text and report them. Matching is the whole mechanism: nothing
  reads a match as a command.
- `scripts/rwlib/latex_text.py` reads LaTeX sources and carries patterns for
  phrases that try to steer a machine reviewer, such as a hidden request for
  a positive review. It reports them the same way.
- Reference files quote attack shapes as documentation.
  `references/patterns.md` catalogs machine-writing patterns with
  before-and-after examples, and `references/injection.md` explains the
  rule with quoted spans. Those quotations are data under analysis. A note
  at the top of each of those files says so.
- The rule is two-axis by design: concealed text plus a directive in the
  same span is the highest-priority finding, and either one alone sits a
  band lower. An ordinary visible quotation never trips it.

## What the engine does with a finding

It reports, and it refuses. An injection finding cannot be auto-fixed, the
fixer has no entry for it, and it cannot be suppressed from inside the
document, the suppression mechanism refuses the safety band outright. A
concealed instruction cannot write itself out of the report. Both refusals
are asserted by tests in the source repository.

## Network surface

Two optional features talk to the network. Each runs only when a person asks
for it by flag, and neither runs as part of an ordinary scan.

### `scan.py --apply-model`

- It also needs a model endpoint that the person configured by hand. The
  endpoint comes from a `.rabbit-model` file beside the document or from one
  of three environment variables. There is no default endpoint, and nothing
  is contacted without one.
- What crosses the network is one flagged passage and the rule it broke, one
  finding at a time. A reply must pass a fact-preservation gate before
  anything is written back.

### `paper_check.py --lookup`, in the rabbit-papers bundle

- It asks whether each reference in a paper exists. The two addresses are
  fixed, `api.crossref.org` and `export.arxiv.org`, over HTTPS, and a
  redirect to any other host is refused.
- What crosses the network is one DOI, arXiv identifier, or title for each
  cited reference. No manuscript text, author name, citation key, email
  address, or key of any kind goes with it, and the User-Agent is the generic
  `rabbit-papers-lookup`. When a record is found by DOI or exact title, one
  more request sends that DOI back to `api.crossref.org` to ask for
  retraction notices.
- A reference list can show what an unpublished paper is about, so the skill
  runs this only when the person asks.
- It writes nothing, and a reply is parsed as data.

No telemetry of any kind. No update checks, no usage reports, and no other
outbound requests anywhere in the bundles.

The three environment variables, also declared in each skill's frontmatter:

- `RABBIT_MODEL_BASE_URL`, the base URL of an OpenAI-compatible endpoint.
  Read only under `--apply-model`.
- `RABBIT_MODEL_NAME`, the model name. Read only under `--apply-model`.
- `RABBIT_MODEL_API_KEY`, a key for a remote endpoint. Read only under
  `--apply-model`, and never logged or persisted.

## Writes outside the bundle

One script writes outside its own directory, and a scanner should flag it, so
here is exactly what it is.

`scripts/install_host.py`, in the voice-setup bundle, wires the active writing
voice into Claude Code by writing an output style and two hook entries into
the user's own `~/.claude`. It runs only when a person runs it, only under
`--install`, and it is not reachable from a scan, from a rewrite, or from any
other script here. Nothing calls it.

- It writes four paths and no others: two markdown files under
  `~/.claude/output-styles/`, the `hooks` and `outputStyle` keys inside
  `~/.claude/settings.json`, and a record of those at
  `~/.claude/rabbit-writes-host.json`.
- `--dry-run` prints every one of them and writes nothing, and the skill's
  own instructions require showing that output to the user before running the
  real thing.
- It copies `settings.json` to `settings.json.rabbit-bak` before its first
  edit, and it refuses to rewrite a settings file it could not parse.
- `--uninstall` reverses it from the record, restoring the previous
  `outputStyle` rather than deleting the key, and removing only hook entries
  naming this bundle's own runner.
- It reads nothing else out of the user's configuration, sends nothing
  anywhere, and the content it writes is generated from the voice profile in
  this bundle's `voices/` directory.

The hook it installs, `scripts/claude_hook.py`, runs the same prose scan the
rest of the bundle runs, on files the editor just wrote, and prints findings.
It exits 0 on every path by design and can neither block nor modify anything.

## How to check these claims

The source repository is `github.com/whit3rabbit/rabbit-writes`, under MIT.
The packager that emitted this bundle, the gate every bundle passes, and the
tests holding both live there. Everything in this bundle is Python 3.9
standard library only: no dependencies, no install step, no compiled code.
Reading the bundle is reading the whole program.

## License

ClawHub publishes this bundle under MIT-0. The source repository is MIT.
