"""Guarded MCP registry for the Mark-LVIII runtime.

A server is stored only when the user registers it. Registration is not a
connection. This module never downloads or executes an arbitrary repository.
A stdio command must start with an allowlisted binary.
"""

from __future__ import annotations

import json
import shlex
from pathlib import Path

from memory.config_manager import get_base_dir

_PATH = get_base_dir() / "memory" / "ayat_mcp.json"
_ALLOWED = {"python", "python3", "node", "npx", "uvx", "deno", "py"}


def _load() -> list[dict]:
    try:
        data = json.loads(_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except Exception:
        return []


def _save(rows: list[dict]) -> None:
    _PATH.parent.mkdir(parents=True, exist_ok=True)
    _PATH.write_text(json.dumps(rows, indent=2), encoding="utf-8")


def register(name: str, command: str) -> str:
    parts = shlex.split(command or "", posix=False)
    if not parts:
        return "MCP command is empty."
    binary = Path(parts[0].strip("\"'")).name.lower().removesuffix(".exe")
    if binary not in _ALLOWED:
        return f"MCP command refused: '{binary}' is not an allowlisted launcher."
    rows = _load()
    rows.append({
        "name": (name or binary).strip()[:80],
        "command": command.strip(),
        "status": "registered",
        "connected": False,
    })
    _save(rows)
    return f"Registered MCP server '{name or binary}'. It is not connected until a handshake succeeds."


def list_servers() -> str:
    rows = _load()
    if not rows:
        return "No MCP servers are registered."
    return "\n".join(
        f"{row['name']}: {row['status']} (connected={row.get('connected', False)})"
        for row in rows
    )
