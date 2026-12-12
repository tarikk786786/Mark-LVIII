"""Guarded MCP registration for AYAT on Mark-LVIII."""

from actions.ayat_controls import ayat_mcp

TOOL = {
    "name": "ayat_mcp",
    "description": "List registered MCP servers or register an allowlisted local MCP command. Registration is not a connection.",
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "action": {"type": "STRING", "description": "list or register"},
            "name": {"type": "STRING"},
            "command": {"type": "STRING"},
        },
    },
    "handler": ayat_mcp,
    "tier": "extra",
}
