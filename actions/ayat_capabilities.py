"""Report the actions and plugins this Mark-LVIII install actually loaded."""

from __future__ import annotations

from pathlib import Path


def ayat_capabilities(parameters: dict, player=None, session_memory=None) -> str:
    root = Path(__file__).resolve().parent.parent
    actions = sorted(
        p.stem for p in (root / "actions").glob("*.py")
        if not p.name.startswith("_")
    )
    plugins = sorted(
        p.stem for p in (root / "plugins").glob("*.py")
        if not p.name.startswith("_")
    )
    text = (
        f"Action files: {', '.join(actions) or 'none'}\n"
        f"Plugin files: {', '.join(plugins) or 'none'}\n"
        "This list is the files present on disk, not a claim that every tool succeeded."
    )
    if player is not None:
        try:
            player.write_log("SYS: capability files listed.")
        except Exception:
            pass
    return text


TOOL = {
    "name": "ayat_capabilities",
    "description": "List the action and plugin files present in this AYAT Mark-LVIII install.",
    "parameters": {"type": "OBJECT", "properties": {}},
    "handler": ayat_capabilities,
    "tier": "extra",
}
