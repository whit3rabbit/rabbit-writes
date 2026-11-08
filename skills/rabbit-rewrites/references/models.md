# Models and Download Locations

Small local models for offline, fast, and private prose rewriting with `rabbit-rewrites`.

## Contents

- [Suggested Models and Download Locations](#suggested-models-and-download-locations)
- [Suggested Local Storage Paths](#suggested-local-storage-paths)
- [De-slop models (recommended default)](#de-slop-models-recommended-default)
- [Serving Endpoints](#serving-endpoints)
- [Saved Settings (`.rabbit-model`)](#saved-settings-rabbit-model)

## Suggested Models and Download Locations

### 1. Qwen 2.5 / 3 (Recommended)
Excellent instruction-following for constrained JSON and strict rewriting tasks.

- **Qwen2.5-1.5B-Instruct (GGUF)**: Ultra-lightweight, runs on Raspberry Pi 4/5 or low-power hardware.
  - Hugging Face: `Qwen/Qwen2.5-1.5B-Instruct-GGUF`
  - Ollama: `ollama pull qwen2.5:1.5b`
  - Download file: `qwen2.5-1.5b-instruct-q4_k_m.gguf`
- **Qwen2.5-3B-Instruct (GGUF)**: Strong balance between speed and preservation.
  - Hugging Face: `Qwen/Qwen2.5-3B-Instruct-GGUF`
  - Ollama: `ollama pull qwen2.5:3b`
  - Download file: `qwen2.5-3b-instruct-q4_k_m.gguf`
- **Qwen2.5-7B-Instruct (GGUF)**: High precision, very low hallucination rate on facts.
  - Hugging Face: `Qwen/Qwen2.5-7B-Instruct-GGUF`
  - Ollama: `ollama pull qwen2.5:7b`
  - Download file: `qwen2.5-7b-instruct-q4_k_m.gguf`

### 2. Google Gemma 2 / 4
Natural phrasing, strong vocabulary variety.

- **Gemma 2 2B Instruct**: Fast local rewrite engine.
  - Hugging Face: `google/gemma-2-2b-it-GGUF`
  - Ollama: `ollama pull gemma2:2b`
  - Download file: `gemma-2-2b-it-Q4_K_M.gguf`
- **Gemma 2 9B Instruct**: Exceptional prose fluency.
  - Hugging Face: `google/gemma-2-9b-it-GGUF`
  - Ollama: `ollama pull gemma2:9b`
- **Gemma 4 (MLX / Apple Silicon)**:
  - Local MLX / Ollama: `ollama pull gemma4:26b-mlx`

### 3. Meta Llama 3.2 / 3.1
Robust general-purpose instruction following.

- **Llama-3.2-3B-Instruct (GGUF)**:
  - Hugging Face: `meta-llama/Llama-3.2-3B-Instruct-GGUF`
  - Ollama: `ollama pull llama3.2:3b`
  - Download file: `Llama-3.2-3B-Instruct-Q4_K_M.gguf`
- **Llama-3.1-8B-Instruct (GGUF)**:
  - Hugging Face: `meta-llama/Llama-3.1-8B-Instruct-GGUF`
  - Ollama: `ollama pull llama3.1:8b`

---

## Suggested Local Storage Paths

Store models in a standard directory so multiple tools (`llama-server`, LM Studio, Ollama) can share or locate them:

- **Local project path**: `./models/`
- **User cache / llama.cpp**: `~/.cache/llama.cpp/` or `~/.local/share/models/`
- **LM Studio default**: `~/.cache/lm-studio/models/`
- **Ollama default**: `~/.ollama/models/`

### Direct CLI Download Examples

```bash
# Using huggingface-cli
huggingface-cli download Qwen/Qwen2.5-3B-Instruct-GGUF qwen2.5-3b-instruct-q4_k_m.gguf --local-dir ./models

# Using curl to download a specific GGUF quant
curl -L -o ./models/qwen2.5-1.5b-instruct-q4_k_m.gguf \
  https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/main/qwen2.5-1.5b-instruct-q4_k_m.gguf
```

---

## De-slop models (recommended default)

`references/presets/deslop-qwen3-4b.json` is the shipped preset for the recommended default: a 4B model with the assistant habits trained out of its weights, not a model that has to be told at inference time. The local file is the preset. Copy it to `.rabbit-model` next to the document and the engine picks it up.

| Model | HuggingFace | Ollama tag | Size (Q4_K_M) | When to use |
|---|---|---|---|---|
| **`erikkannike/qwen3-4b-deslop-v4`** *(recommended default)* | [HF](https://huggingface.co/erikkannike/qwen3-4b-deslop-v4) | `hf.co/erikkannike/qwen3-4b-deslop-v4-GGUF:Q4_K_M` | ~2.5 GB | `deslop` and `draft` modes on prose with no facts to preserve |
| `gohumanize/gohumanize-open-humanizer-qlora` | [HF](https://huggingface.co/gohumanize/gohumanize-open-humanizer-qlora) | `hf.co/gohumanize/gohumanize-open-humanizer-qlora:Q4_K_M` | ~2.5 GB | Technical content with names/dates/paths to preserve (BERTScore 0.921, names kept 62.3%) |
| `jialinyyzz/humanizer` | [HF](https://huggingface.co/jialinyyzz/humanizer) | (llama.cpp direct, 12B) | 7.6 GB (Q4_K_M) / 12.7 GB (Q8_0) | Frontier-quality fact-fidelity rewriter (376/420 fact-clean, 12B, fixed prompt format) |

The architectural difference matters: a humanizer is a **rewriter** that takes a slop-y draft and cleans it while preserving content, and deslop-v4 is a **generative-clean** base model that does not write slop in the first place. The rabbit-writes rewrite path (one finding per request, behind `verify.py`'s fact-preservation gate) fits the humanizer shape better. Deslop-v4 fits `draft` mode, where there is no input draft to preserve.

**Caveats for the recommended default**

- *Invents specifics.* Studies, percentages, names, and street names appear in roughly one answer in thirty. The `verify.py` gate will block these. For technical content where a name or path must survive unchanged, use a fact-fidelity rewriter instead.
- *Voice is flat.* Runs of short declarative sentences, personal pieces reading like diary entries. The model card says "closer to a careful junior writer than a good one." Do not use for `voice` mode: voice profiles ask for variation the training deleted.
- *Runs long.* Length caps in prompts are routinely exceeded by 20-50%. The length band in `rewrite.py`'s gate catches it: the rewrite is rejected and the original stays.
- *Sample size is small.* The model card documents 161 training answers on a 40-prompt held-out test. Treat the headline numbers as direction, not law.
- *Temperature matters.* The engine default of 0.2 lands on the most-likely path, which for this model is also the blandness path. The shipped preset uses 0.7 to match the model's training sampling. Do not lower it without re-benching.

### Quick start with the shipped preset

```bash
# One-time: get the GGUF and start the endpoint
ollama run hf.co/erikkannike/qwen3-4b-deslop-v4-GGUF:Q4_K_M

# Or with llama.cpp:
llama-server -m ./models/qwen3-4b-deslop-v4-q4_k_m.gguf --port 8080 -c 4096

# Then drop the preset where the engine looks:
cp skills/rabbit-rewrites/references/presets/deslop-qwen3-4b.json .rabbit-model

python3 skills/rabbit-writes/scripts/scan.py draft.md --apply-model
```

The preset carries a short system prompt (~80 tokens) instead of the engine default (~250). The slop instructions are redundant for a model whose weights already exclude them, and a long prompt only buys marginal rewrite quality in exchange for tokens competing with the passage. The override is one new `.rabbit-model` key, `system_prompt`, and validation lives in `rwlib/endpoint.py`.

---

## Serving Endpoints

### 1. llama-server (llama.cpp)
```bash
llama-server -m ./models/qwen2.5-3b-instruct-q4_k_m.gguf --port 8080 -c 4096 --flash-attn
```

### 2. Ollama
```bash
ollama serve
# API is available at http://127.0.0.1:11434/v1
```

### 3. LM Studio / vLLM / OpenRouter
- LM Studio: Start Local Server on port 1234 (`http://127.0.0.1:1234/v1`)
- OpenRouter / Hosted: `https://openrouter.ai/api/v1` (requires `$OPENROUTER_API_KEY`)

---

## Saved Settings (`.rabbit-model`)

Settings are looked at and reused first before any prompt. Drop `.rabbit-model` at the project root or beside the target document:

```json
{
  "base_url": "http://127.0.0.1:8080/v1",
  "model": "qwen2.5-3b-instruct",
  "context_tokens": 4096,
  "max_output_tokens": 640,
  "temperature": 0.2,
  "disable_thinking": true
}
```
