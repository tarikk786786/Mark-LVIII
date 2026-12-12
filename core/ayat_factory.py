"""AYAT application and capability factory on the Mark-LVIII runtime.

Proposals are stored locally. Approval never executes generated code on the
host. An isolated build is reported as blocked unless Docker or Podman is
present, and even then this module only records the request. It does not run
the generated program.
"""

from __future__ import annotations

import json
import shutil
import uuid
from datetime import datetime
from pathlib import Path

from memory.config_manager import get_base_dir

_PATH = get_base_dir() / "memory" / "ayat_factory.json"


def _load() -> dict:
    try:
        data = json.loads(_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {"proposals": []}
    except Exception:
        return {"proposals": []}


def _save(data: dict) -> None:
    _PATH.parent.mkdir(parents=True, exist_ok=True)
    _PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def sandbox_available() -> bool:
    return bool(shutil.which("docker") or shutil.which("podman"))


def propose(title: str, kind: str = "capability", summary: str = "") -> str:
    data = _load()
    item = {
        "id": f"fab-{uuid.uuid4().hex[:12]}",
        "title": (title or "Untitled proposal").strip()[:120],
        "kind": kind if kind in {"application", "capability"} else "capability",
        "summary": (summary or "").strip()[:800],
        "status": "proposed",
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "host_execution": False,
    }
    data.setdefault("proposals", []).append(item)
    _save(data)
    return f"Proposal {item['id']} stored as proposed. Generated code will not run on this computer."


def review(proposal_id: str, decision: str) -> str:
    data = _load()
    for item in data.get("proposals", []):
        if item.get("id") == proposal_id:
            choice = (decision or "").strip().lower()
            if choice not in {"reviewed", "approved", "rejected"}:
                return "Decision must be reviewed, approved or rejected."
            item["status"] = choice
            item["reviewed_at"] = datetime.now().isoformat(timespec="seconds")
            _save(data)
            return f"Proposal {proposal_id} is now {choice}. Host execution remains forbidden."
    return f"Proposal {proposal_id} was not found."


def isolated_build(proposal_id: str) -> str:
    data = _load()
    for item in data.get("proposals", []):
        if item.get("id") != proposal_id:
            continue
        if item.get("status") != "approved":
            return "Only an approved proposal can enter isolated build."
        if not sandbox_available():
            item["status"] = "blocked"
            item["block_reason"] = "sandbox_unavailable"
            _save(data)
            return "Isolated build blocked: Docker and Podman are not available. Nothing was executed on the host."
        item["status"] = "isolated_build_prepared"
        item["host_execution"] = False
        _save(data)
        return "Isolated build prepared. Generated code was not executed on the host."
    return f"Proposal {proposal_id} was not found."


def list_proposals() -> str:
    rows = _load().get("proposals") or []
    if not rows:
        return "No factory proposals are stored."
    return "\n".join(f"{row['id']} [{row['status']}] {row['title']}" for row in rows[-20:])
