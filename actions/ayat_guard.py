"""Emergency stop control for AYAT on Mark-LVIII."""

from actions.ayat_controls import ayat_guard

TOOL = {
    "name": "ayat_guard",
    "description": "Report, engage or release the emergency stop. Use action=status, stop or release.",
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "action": {"type": "STRING", "description": "status, stop or release"},
        },
    },
    "handler": ayat_guard,
    "tier": "core",
}
