"""Emergency stop for consequential Mark-LVIII tools.

The flag is stored locally. Engaging it refuses desktop, messaging, file and
factory execution tools until the user releases it. Status tools stay available.
"""

from __future__ import annotations

import json
from pathlib import Path

from memory.config_manager import get_base_dir

_PATH = get_base_dir() / "memory" / "ayat_guard.json"
_ALWAYS = {
    "ayat_companion",
    "ayat_memory",
    "ayat_capabilities",
    "ayat_guard",
    "recall_memory",
}


def _read() -> dict:
    try:
        data = json.loads(_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def engaged() -> bool:
    return bool(_read().get("emergency_stop"))


def set_engaged(on: bool) -> str:
    _PATH.parent.mkdir(parents=True, exist_ok=True)
    _PATH.write_text(json.dumps({"emergency_stop": bool(on)}, indent=2), encoding="utf-8")
    return "Emergency stop is on. Consequential tools are refused until you release it." if on \
        else "Emergency stop is off."


def blocked_reason(tool_name: str) -> str:
    if not engaged():
        return ""
    if tool_name in _ALWAYS:
        return ""
    return f"Emergency stop is on. '{tool_name}' was refused. Release the stop before any consequential action."
