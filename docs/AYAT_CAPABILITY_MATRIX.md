# Capability matrix

| Capability | Mark-LVIII | AYAT source | Decision | Notes |
|---|---|---|---|---|
| Desktop HUD | PyQt6 living HUD, Arc Core, avatar | Studio web companion | PRESERVE + ADAPT | Native HUD kept. Palette moved to emerald and gold. |
| Voice session | Gemini Live and local pipeline | Faster-Whisper + Piper | MERGE | One Mark voice runtime. Local pipeline is the no-key default. |
| Windows voices | SAPI desktop voices | OneCore Heera | MERGE | OneCore voices are listed and can synthesize. |
| Hindi / Urdu speech | Depends on installed voice | Refuse English substitution | IMPROVE | Missing Hindi or Urdu voice is reported. |
| Wake word | `hey_jarvis` | Not a trained AYAT phrase | PRESERVE | Phrase stays Hey Jarvis until a reviewed model exists. |
| Memory | JSON facts, recall, sessions | Provenance, export, delete, episodes | MERGE | Mark store remains canonical. |
| Tasks | Durable task engine | Planner and recovery | PRESERVE | Mark task engine remains the orchestrator. |
| Tools / plugins | Action and plugin loaders | Registry and MCP | MERGE | New AYAT actions use the existing loader. |
| MCP | Not a built-in host | Guarded MCP client | ADAPT | Registration only. No arbitrary repository execution. |
| Application factory | Coding agent | Proposal, review, isolated build | ADAPT | Host execution stays forbidden. |
| Approvals | `core/confirm.py` | Permission tiers | PRESERVE | Existing confirmation gate remains. |
| Emergency stop | Not a global gate | Required | IMPROVE | New guard refuses consequential tools. |
| Computer control | Window, browser, files, screen | Computer use | PRESERVE | Mark actions remain. |
| Dashboard | Phone dashboard | Studio remote UI | PRESERVE | Mark dashboard remains the remote surface. |
| Hindsight / Agent Zero / Hermes / LangGraph / Letta | Not installed | Evaluated candidates | OPTIONAL | Not installed. Overlap with Mark memory and tasks. |
| Academy plugins | Not in the public repo | Not authorized here | BLOCKED | Not copied. |
| Gemini fallback | Local failure fell back to Live | Local-only, no silent paid fallback | REPLACE | Local failure is reported. Live runs only when chosen. |
