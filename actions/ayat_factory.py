"""AYAT factory proposals. Generated code is never executed on the host."""

from actions.ayat_controls import ayat_factory

TOOL = {
    "name": "ayat_factory",
    "description": "Propose, review, list or prepare an isolated AYAT factory build. Host execution is forbidden.",
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "action": {"type": "STRING", "description": "list, propose, review or build"},
            "title": {"type": "STRING"},
            "kind": {"type": "STRING"},
            "summary": {"type": "STRING"},
            "id": {"type": "STRING"},
            "decision": {"type": "STRING"},
        },
    },
    "handler": ayat_factory,
    "tier": "extra",
}
