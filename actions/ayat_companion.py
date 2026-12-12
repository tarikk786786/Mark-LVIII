"""AYAT companion status action for the Mark-LVIII runtime.

Returns the live companion contract. It does not invent voice readiness or
claim that speech hardware has been verified.
"""

from __future__ import annotations

from core.ayat_companion import ALLOWED_SPOKEN, companion_directive, greeting


def ayat_companion(parameters: dict, player=None, session_memory=None) -> str:
    action = str((parameters or {}).get("action") or "status").strip().lower()
    language = str((parameters or {}).get("language") or "hinglish").strip().lower()
    if language not in ALLOWED_SPOKEN:
        language = "hinglish"
    if action == "greeting":
        text = greeting(language=language)
    else:
        text = (
            "AYAT companion is active on the Mark-LVIII runtime. "
            f"Spoken languages: {', '.join(ALLOWED_SPOKEN)}. "
            "Voice hardware has not been claimed as verified by this status check."
        )
    if player is not None:
        try:
            player.write_log(text)
        except Exception:
            pass
    return text


TOOL = {
    "name": "ayat_companion",
    "description": (
        "Report AYAT companion identity, spoken-language contract, or a natural greeting. "
        "Use action=status or action=greeting."
    ),
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "action": {"type": "STRING", "description": "status or greeting"},
            "language": {"type": "STRING", "description": "hinglish, hindi, english or urdu"},
        },
    },
    "handler": ayat_companion,
}
