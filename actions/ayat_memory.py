"""AYAT memory controls for the Mark-LVIII runtime."""

from actions.ayat_controls import ayat_memory

TOOL = {
    "name": "ayat_memory",
    "description": "Inspect, export, remember, forget or store an episode in AYAT memory. Existing Mark memory is preserved.",
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "action": {"type": "STRING", "description": "inspect, export, remember, forget or episode"},
            "category": {"type": "STRING"},
            "key": {"type": "STRING"},
            "value": {"type": "STRING"},
            "summary": {"type": "STRING"},
            "path": {"type": "STRING"},
        },
    },
    "handler": ayat_memory,
    "tier": "extra",
}
