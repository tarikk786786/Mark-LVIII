"""AYAT memory controls layered on Mark-LVIII's existing long-term store.

Mark's JSON memory remains the canonical fact store. This module adds inspect,
export, delete, secret rejection, and a separate episodic journal. Existing
entries are never rewritten or dropped during inspection.
"""

from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path

from memory.config_manager import get_base_dir
from memory.memory_manager import all_entries_for_ui, forget, load_memory, remember

_EPISODES = get_base_dir() / "memory" / "ayat_episodes.json"
_SECRET = re.compile(
    r"(api[_-]?key|token|password|secret|bearer\s+[a-z0-9._-]{12,}|sk-[a-z0-9_-]{12,})",
    re.I,
)


def _episodes() -> list[dict]:
    try:
        data = json.loads(_EPISODES.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except Exception:
        return []


def _save_episodes(rows: list[dict]) -> None:
    _EPISODES.parent.mkdir(parents=True, exist_ok=True)
    _EPISODES.write_text(json.dumps(rows[-200:], indent=2, ensure_ascii=False), encoding="utf-8")


def inspect_memory() -> str:
    facts = all_entries_for_ui()
    episodes = _episodes()
    lines = [f"Facts: {len(facts)}", f"Episodes: {len(episodes)}"]
    for row in facts[:12]:
        lines.append(f"{row['category']}/{row['key']}: {row['value']}")
    for row in episodes[-5:]:
        lines.append(f"episode {row.get('at')}: {row.get('summary')}")
    return "\n".join(lines)


def export_memory(path: str = "") -> str:
    target = Path(path) if path else get_base_dir() / "memory" / "ayat_export.json"
    payload = {
        "exported_at": datetime.now().isoformat(timespec="seconds"),
        "facts": load_memory(),
        "episodes": _episodes(),
    }
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return f"Exported memory to {target}"


def remember_fact(category: str, key: str, value: str, provenance: str = "user", confidence: float = 0.9) -> str:
    if _SECRET.search(f"{key} {value}"):
        return "Memory rejected: secrets and credentials are not stored."
    result = remember(key, value, category or "notes")
    rows = _episodes()
    rows.append({
        "at": datetime.now().isoformat(timespec="seconds"),
        "summary": f"Stored {category}/{key}",
        "provenance": provenance or "user",
        "confidence": max(0.0, min(1.0, float(confidence))),
    })
    _save_episodes(rows)
    return result


def forget_fact(category: str, key: str) -> str:
    return forget(key, category or "notes")


def add_episode(summary: str, provenance: str = "conversation") -> str:
    text = (summary or "").strip()
    if not text:
        return "Episode summary is empty."
    if _SECRET.search(text):
        return "Episode rejected: secrets and credentials are not stored."
    rows = _episodes()
    rows.append({
        "at": datetime.now().isoformat(timespec="seconds"),
        "summary": text[:400],
        "provenance": provenance or "conversation",
        "confidence": 0.8,
    })
    _save_episodes(rows)
    return "Episode stored."
