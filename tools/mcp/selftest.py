#!/usr/bin/env python3
"""Один прогон MCP-сервера без MCP-клиента.

    python3 tools/mcp/selftest.py

Запускает server.py отдельным процессом и проходит тот же путь, что клиент:
initialize → resources/list → resources/read → tools/list → tools/call.
Печатает короткий отчёт и возвращает 1, если сервер ответил не так, как ожидается.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

SERVER = Path(__file__).with_name("server.py")


def call(proc: subprocess.Popen, msg: dict) -> dict | None:
    proc.stdin.write(json.dumps(msg, ensure_ascii=False) + "\n")
    proc.stdin.flush()
    line = proc.stdout.readline()
    return json.loads(line) if line else None


def main() -> int:
    proc = subprocess.Popen([sys.executable, str(SERVER)], stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, text=True, encoding="utf-8")
    bad = 0

    init = call(proc, {"jsonrpc": "2.0", "id": 1, "method": "initialize",
                       "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                                  "clientInfo": {"name": "selftest", "version": "1"}}})
    info = init["result"]["serverInfo"]
    print(f"initialize: server={info['name']} version={info['version']} "
          f"protocol={init['result']['protocolVersion']}")

    res = call(proc, {"jsonrpc": "2.0", "id": 2, "method": "resources/list"})["result"]["resources"]
    print(f"resources/list: {len(res)}")
    for r in res:
        print(f"  - {r['uri']:<22} {r['name']}")

    uri = "contract://openapi"
    read = call(proc, {"jsonrpc": "2.0", "id": 3, "method": "resources/read",
                       "params": {"uri": uri}})
    text = read["result"]["contents"][0]["text"]
    print(f"resources/read {uri}: {len(text)} символов")
    bad += 0 if len(text) > 1000 else 1

    tools = call(proc, {"jsonrpc": "2.0", "id": 4, "method": "tools/list"})["result"]["tools"]
    print(f"tools/list: {', '.join(t['name'] for t in tools)}")

    for i, (name, args) in enumerate([
        ("search_reglament", {"query": "сколько часов до начала самостоятельной записи"}),
        ("task_context", {"issue_text": "Право записи — §3.3–3.5, как во флаге Slot.bookable."}),
        ("check_refs", {}),
    ], start=5):
        ans = call(proc, {"jsonrpc": "2.0", "id": i, "method": "tools/call",
                          "params": {"name": name, "arguments": args}})
        if "result" not in ans:
            print(f"tools/call {name}: ОШИБКА {ans.get('error')}")
            bad += 1
            continue
        out = ans["result"]["content"][0]["text"]
        bad += 1 if ans["result"].get("isError") else 0
        print(f"tools/call {name}: {len(out)} символов")
        print("  " + out.strip().splitlines()[0][:110])

    unknown = call(proc, {"jsonrpc": "2.0", "id": 9, "method": "resources/read",
                          "params": {"uri": "reglament://REG-QUEUE-3"}})
    print(f"resources/read reglament://REG-QUEUE-3: ошибка {unknown['error']['code']} — "
          f"{unknown['error']['message']}")
    bad += 0 if "error" in unknown else 1

    proc.stdin.close()
    proc.wait(timeout=5)
    print("итог:", "OK" if bad == 0 else f"проблем: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
