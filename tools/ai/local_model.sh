#!/bin/sh
# A free provider without a key: Ollama right inside the GitHub Actions runner (or on your laptop).
# Installs Ollama, starts the server, pulls the model and prints the variables for llm_step.py:
#   OPENAI_BASE_URL=http://localhost:11434/v1  OPENAI_API_KEY=ollama  AI_MODEL=<model>  AI_STRUCTURED=1
# In a workflow the output is appended to $GITHUB_ENV. The model is the repository variable
# AI_LOCAL_MODEL (default qwen2.5:7b-instruct: ~4.7 GB, ~1–2 minutes per answer on a runner CPU).
set -eu
MODEL="${1:-${AI_LOCAL_MODEL:-qwen2.5:7b-instruct}}"
if ! command -v ollama >/dev/null 2>&1; then
  # Install from the official release archive instead of running a script from the network (curl | sh):
  # an installer is code that runs before any check; an archive is unpacked by tar.
  # Everything diagnostic goes to stderr: this script's stdout is appended to $GITHUB_ENV.
  command -v zstd >/dev/null 2>&1 || (sudo apt-get update -qq && sudo apt-get install -y -qq zstd) >&2
  curl -fsSL -o /tmp/ollama.tar.zst \
    "https://github.com/ollama/ollama/releases/latest/download/ollama-linux-amd64.tar.zst"
  mkdir -p "$HOME/.local/ollama"
  tar --zstd -xf /tmp/ollama.tar.zst -C "$HOME/.local/ollama"
  rm -f /tmp/ollama.tar.zst
  export PATH="$HOME/.local/ollama/bin:$PATH"
fi
if ! curl -sf http://localhost:11434/api/version >/dev/null 2>&1; then
  (OLLAMA_CONTEXT_LENGTH="${OLLAMA_CONTEXT_LENGTH:-16384}" nohup ollama serve >/tmp/ollama.log 2>&1 &)
  for _ in $(seq 1 30); do curl -sf http://localhost:11434/api/version >/dev/null 2>&1 && break; sleep 1; done
fi
ollama pull "$MODEL" >/dev/null
echo "OPENAI_BASE_URL=http://localhost:11434/v1"
echo "OPENAI_API_KEY=ollama"
echo "AI_MODEL=$MODEL"
echo "AI_STRUCTURED=1"
echo "AI_TIMEOUT=600"
echo "AI_MAX_CONTEXT_CHARS=${AI_MAX_CONTEXT_CHARS:-40000}"
