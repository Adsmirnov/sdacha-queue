# Model provider for the CI AI steps

The AI steps (`ai-review`, `release`, `docs-drift`, `issue-triage`) call a model through
`tools/ai/llm_step.py`. Any provider with an OpenAI-compatible API (`POST …/chat/completions`) will
do. Without a provider the step honestly says «пропущен: нет ключа», and the deterministic checks
still run.

Settings live in your own fork: **Settings → Secrets and variables → Actions**.

Secrets hold `OPENAI_API_KEY` — the provider key. Variables hold `OPENAI_BASE_URL` (the API address,
e.g. `https://openrouter.ai/api/v1`), `AI_MODEL` (the model name at that provider), `AI_STRUCTURED=1`
(ask for an answer strictly matching the JSON schema, if the provider can) and `AI_LOCAL=1` (no key —
run a free model right inside the runner, option A). The model name for option A is set by
`AI_LOCAL_MODEL`, default `qwen2.5:7b-instruct`.

## Option A. No key and no money: the model in the runner

One variable is enough: `AI_LOCAL=1`. The workflow downloads [Ollama](https://ollama.com) (a server
for open models with an OpenAI-compatible API) and the `qwen2.5:7b-instruct` model right into the
GitHub Actions runner. No key needed; Actions minutes in a public repository are free.

The price is time and quality: on the runner's CPU the download takes about a minute and the answer
1–2 minutes. A 7-billion-parameter model is noticeably weaker than cloud ones: it breaks the format
more often and misses semantic problems. That is why option A turns on `AI_STRUCTURED=1`: Ollama
constrains generation with the answer's JSON schema, so the answer at least has the right shape.
Whether the model found something real is for you to check.

The same locally: `sh tools/ai/local_model.sh` prints the variables; export them and run
`llm_step.py` by hand.

## Option B. A cloud provider with a key

Any provider with an OpenAI-compatible API. Example values:

- OpenAI — `https://api.openai.com/v1` (can be left unset), model `gpt-5.4-mini`.
- OpenRouter (many models, some free with a `:free` suffix) — `https://openrouter.ai/api/v1`, model
  `qwen/qwen-2.5-72b-instruct:free`.
- DeepSeek — `https://api.deepseek.com/v1`, model `deepseek-chat`.
- Your own server (Ollama, vLLM, LM Studio) behind a tunnel — `https://<address>/v1` and the model
  name on that server.

Providers change model names and free limits; check the provider's site before submitting. If the
provider returns an error (say, `429` — out of credits), CI will not fail: the comment will say why.

## Why not GitHub Models

GitHub Models (`https://models.github.ai/inference`, a `GITHUB_TOKEN` with the `models: read` right)
in November 2026 answered this repository with `HTTP 200` and a body of `OK` instead of a model
reply — both from Actions and with a personal token (run
<https://github.com/EgorkaKulikov/sdacha-queue/actions/runs/46327539238>: `HTTP/2 200`,
`content-type: text/plain`, body `OK`; the temporary check branch was deleted). If it works for you,
it is option B as well: `OPENAI_BASE_URL=https://models.github.ai/inference`, key — `GITHUB_TOKEN`
or a personal token.

## Security

- The key lives in Secrets only, never in code, logs or prompts.
- A PR from a fork into someone else's repository gets no secrets: the AI step there will be
  «пропущен». Open PRs inside your own fork.
- A model answer is data, not commands: `llm_step.py` rejects an answer that fails the schema and
  drops review points without a verbatim quote from the input.
