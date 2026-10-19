# Shipped presets

Ready-to-use `.rabbit-model` JSON files for the recommended models. Copy one to the project root (or beside the document you want rewritten), rename it to `.rabbit-model`, and the engine picks it up on the next scan.

```bash
cp skills/rabbit-rewrites/references/presets/deslop-qwen3-4b.json .rabbit-model
```

The engine does not read these files directly. It reads `.rabbit-model`. The presets directory is a catalog, not a config location.

## What's in a preset

| Field | Meaning |
|---|---|
| `base_url` | An OpenAI-compatible chat-completions endpoint. `http://127.0.0.1` is loopback and sent without `allow_insecure`. Any other host requires `allow_insecure: true` for plain `http`. |
| `model` | The model name the server expects. For Ollama, this is the tag, which may include a quant like `:Q4_K_M`. |
| `temperature` | Default sampling temperature. Per-call retries climb by 0.15 (rewrite.py). |
| `disable_thinking` | `true` by default. Sends `reasoning_effort: none` and `chat_template_kwargs: {enable_thinking: false}` so reasoning models do not spend their output budget on a scratchpad. |
| `system_prompt` | Optional override for the rewriter's system prompt. The default lives in `rwlib/rewrite.py`; a preset for a narrowly-tuned model can ship a shorter one and the engine uses it. |

See `references/models.md` for the underlying reasoning behind each preset, the download commands, and the caveat boxes.

## Catalog

| Preset | Best for | Caveats |
|---|---|---|
| `deslop-qwen3-4b.json` | `deslop` and `draft` modes on prose without specific facts to preserve | Invents names/places in ~1 in 30 answers; runs long on length caps; not for `voice` mode (training deleted exactly the variation voice profiles ask for) |

## Adding a preset

A preset is a JSON file with the keys listed above plus any of the standard `.rabbit-model` keys (`api_key_env`, `context_tokens`, `max_output_tokens`, `timeout`, `allow_insecure`). Validation is in `skills/rabbit-writes/scripts/rwlib/endpoint.py` (`problems()` and `CONFIG_KEYS`), and an unknown key fails closed.

A preset that adds a new model should also get a row in `references/models.md` and, if it changes the rewrite flow, a note in `SKILL.md`.