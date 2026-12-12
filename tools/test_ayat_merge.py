"""Checks for the AYAT layer on Mark-LVIII. No microphone or speaker is used."""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

_ok = _fail = 0


def check(name: str, cond, detail: str = "") -> None:
    global _ok, _fail
    if cond:
        _ok += 1
        print(f"  PASS  {name}")
    else:
        _fail += 1
        print(f"  FAIL  {name}  {detail}")


def main() -> int:
    from core.ayat_companion import assistant_name, detect_spoken_language, greeting, voice_covers_text
    from core.action_loader import discover_actions
    from memory.config_manager import get_assistant_name, get_provider_mode

    print("AYAT merge checks")
    check("empty name becomes AYAT", assistant_name("") == "AYAT")
    check("a saved JARVIS name is kept", assistant_name("JARVIS") == "JARVIS")
    check("Hinglish is detected", detect_spoken_language("kya haal hai") == "hinglish")
    check("Hindi script is detected", detect_spoken_language("नमस्ते") == "hindi")
    check("Urdu script is detected", detect_spoken_language("السلام علیکم") == "urdu")
    check("Heera cannot cover Hindi", voice_covers_text("Microsoft Heera - English (India)", "नमस्ते") is False)
    check("a Hindi voice can cover Hindi", voice_covers_text("Microsoft Kalpana Hindi", "नमस्ते") is True)
    check("morning greeting stays transparent", "AI" in greeting(language="english", now=__import__("datetime").datetime(2026, 12, 12, 8, 0)))

    prompt = (ROOT / "core" / "prompt.txt").read_text(encoding="utf-8")
    check("prompt names AYAT", "AYAT" in prompt)
    check("prompt allows Hinglish", "Hinglish" in prompt)
    check("license attribution remains", "FatihMakes" in (ROOT / "LICENSE").read_text(encoding="utf-8"))

    registry = discover_actions(ROOT / "actions", reserved_names=set(), logger=lambda *_: None)
    for name in ("ayat_companion", "ayat_memory", "ayat_factory", "ayat_mcp", "ayat_guard", "ayat_capabilities"):
        check(f"action loaded: {name}", registry.has(name), str(sorted(registry.names())))

    from core.ayat_factory import isolated_build, propose, review
    from core.ayat_mcp import register
    proposed = propose("Local note helper", "capability", "A note helper")
    check("factory stores a proposal", "fab-" in proposed, proposed)
    proposal_id = proposed.split()[1]
    check("factory review approves", "approved" in review(proposal_id, "approved"))
    built = isolated_build(proposal_id)
    check("factory never claims host execution", "host" in built.lower() or "prepared" in built.lower(), built)
    check("unknown MCP binary is refused", "refused" in register("bad", "powershell -File evil.ps1"))
    check("allowlisted MCP stays unconnected", "not connected" in register("local", "python server.py"))

    from core import ayat_guard
    ayat_guard.set_engaged(True)
    check("emergency stop blocks computer control", "refused" in ayat_guard.blocked_reason("computer_control"))
    check("emergency stop keeps status tools", ayat_guard.blocked_reason("ayat_guard") == "")
    ayat_guard.set_engaged(False)

    print(f"\n{_ok} passed, {_fail} failed")
    return 1 if _fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
