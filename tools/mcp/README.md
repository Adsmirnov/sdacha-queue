# MCP-сервер проекта

Один адрес для вопроса: агент спрашивает у проекта, а не отвечает себе сам.

Сервер отдаёт **ресурсы** (документы с идентификатором и версией) и **инструменты** (действия).
Только стандартная библиотека Python, без сети и ключей.

## Ресурсы — `resources/read`

Действующий регламент — `reglament://REG-QUEUE-2` (редакция выбирается по `status: active`, а не по
номеру). Спеки OpenSpec — `spec://windows`, `spec://booking`, `spec://attendance`. Контракт —
`contract://openapi`, с версией из `info.version`. Правила репозитория для агентов —
`agents://AGENTS.md`, навык проекта «как менять правило записи» — `skill://rule-change`.

## Инструменты — `tools/call`

`search_reglament` ищет пункт регламента или статью справки по вопросу; считает
`tools/support/retrieve.py` — BM25 с фильтром применимости редакций. `task_context` находит пункты
регламента, процитированные в тексте issue; считает `tools/ai/context.py` (`cited_points` и
`reg_excerpt`). `check_refs` запускает трассировку регламент → спеки → контракт из
`tools/check_refs.py`.

Своего сервер не считает ничего: правила не дублируются, он выставляет наружу то, что уже
есть в репозитории. Поэтому ответ через MCP совпадает с ответом поддержки и с тем, что
проверяет CI.

## Запуск

```sh
python3 tools/mcp/selftest.py     # один прогон без MCP-клиента: initialize → resources → tools
python3 tools/mcp/server.py       # сам сервер: JSON-RPC 2.0 по stdio, по сообщению в строке
```

Подключение — файлом `.mcp.json` в корне репозитория: любой MCP-клиент (Claude Code, IDE, чат)
берёт оттуда одну запись `python3 tools/mcp/server.py`.

## Что попробовать руками

- `resources/read {"uri": "spec://windows"}` — что сервер отдаёт агенту про окна и слоты.
- `tools/call {"name": "search_reglament", "arguments": {"query": "сколько часов до начала записи"}}`
  — поиск возвращает пункт `REG-QUEUE-2 §3.4`, а не пересказ своими словами.
- `tools/call {"name": "task_context", "arguments": {"issue_text": "Право записи — §3.3–3.5"}}`
  — в контекст попадают только процитированные пункты.
- `resources/read {"uri": "reglament://REG-QUEUE-3"}` — черновик не отдаётся: это ошибка
  «неизвестная редакция (действующая — REG-QUEUE-2)».
