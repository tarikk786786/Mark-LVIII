"""AYAT control actions on the Mark-LVIII runtime."""

from __future__ import annotations


def ayat_memory(parameters: dict, player=None, session_memory=None) -> str:
    from core import ayat_memory as mem
    action = str((parameters or {}).get("action") or "inspect").strip().lower()
    if action == "export":
        text = mem.export_memory(str((parameters or {}).get("path") or ""))
    elif action == "remember":
        text = mem.remember_fact(
            str((parameters or {}).get("category") or "notes"),
            str((parameters or {}).get("key") or ""),
            str((parameters or {}).get("value") or ""),
        )
    elif action == "forget":
        text = mem.forget_fact(
            str((parameters or {}).get("category") or "notes"),
            str((parameters or {}).get("key") or ""),
        )
    elif action == "episode":
        text = mem.add_episode(str((parameters or {}).get("summary") or ""))
    else:
        text = mem.inspect_memory()
    if player is not None:
        try:
            player.write_log(text.splitlines()[0])
        except Exception:
            pass
    return text


def ayat_factory(parameters: dict, player=None, session_memory=None) -> str:
    from core import ayat_factory as factory
    action = str((parameters or {}).get("action") or "list").strip().lower()
    if action == "propose":
        text = factory.propose(
            str((parameters or {}).get("title") or ""),
            str((parameters or {}).get("kind") or "capability"),
            str((parameters or {}).get("summary") or ""),
        )
    elif action == "review":
        text = factory.review(
            str((parameters or {}).get("id") or ""),
            str((parameters or {}).get("decision") or ""),
        )
    elif action == "build":
        text = factory.isolated_build(str((parameters or {}).get("id") or ""))
    else:
        text = factory.list_proposals()
    return text


def ayat_mcp(parameters: dict, player=None, session_memory=None) -> str:
    from core import ayat_mcp as mcp
    action = str((parameters or {}).get("action") or "list").strip().lower()
    if action == "register":
        return mcp.register(
            str((parameters or {}).get("name") or ""),
            str((parameters or {}).get("command") or ""),
        )
    return mcp.list_servers()


def ayat_guard(parameters: dict, player=None, session_memory=None) -> str:
    from core import ayat_guard as guard
    action = str((parameters or {}).get("action") or "status").strip().lower()
    if action == "stop":
        return guard.set_engaged(True)
    if action == "release":
        return guard.set_engaged(False)
    return "Emergency stop is on." if guard.engaged() else "Emergency stop is off."


def ayat_capabilities(parameters: dict, player=None, session_memory=None) -> str:
    from core.action_loader import discover_actions
    from core.plugin_loader import discover_plugins
    actions = discover_actions(lambda *_: None)
    plugins = discover_plugins(lambda *_: None)
    action_names = sorted(actions.names()) if hasattr(actions, "names") else []
    plugin_names = sorted(getattr(plugins, "names", lambda: [])())
    return (
        f"Actions: {', '.join(action_names) or 'none'}\n"
        f"Plugins: {', '.join(plugin_names) or 'none'}\n"
        "Discovery reports what this install actually loaded."
    )


TOOLS_MEMORY = {
    "name": "ayat_memory",
    "description": "Inspect, export, remember, forget or store an episode in AYAT memory.",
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
}
