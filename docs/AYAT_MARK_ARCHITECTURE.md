# AYAT on Mark-LVIII

## Authority

Mark-LVIII remains the only desktop runtime.

- One `QApplication`, created by `ui.py`.
- Qt widgets stay on the Qt main thread.
- The voice session stays on the asyncio loop in `main.py`.
- Actions and plugins stay on worker threads.
- UI updates continue through `JarvisUI` signals.

AYAT is the companion identity and capability layer on that runtime. It does not start a second brain, a second GUI loop, or a second memory authority.

## Canonical stores

| Concern | Authority |
|---|---|
| Facts | `memory/long_term.json` through `memory/memory_manager.py` |
| Episodes | `memory/ayat_episodes.json` |
| Factory proposals | `memory/ayat_factory.json` |
| MCP registrations | `memory/ayat_mcp.json` |
| Emergency stop | `memory/ayat_guard.json` |
| Settings | `config/api_keys.json` through `memory/config_manager.py` |
| Conversation | `JarvisLive` in `main.py` |
| Background work | `core/tasks/engine.py` |

## Voice

Pipeline remains Mark-LVIII:

microphone → capture → VAD / turn end → STT → model → TTS → playback → listening.

Local pipeline mode uses the existing Whisper and Piper providers when the user configures them. Windows system speech now also lists OneCore voices. English prefers Microsoft Heera when that female Indian voice is installed. Hindi and Urdu are not spoken with Heera, Zira or a male voice. Gemini Live stays available when the user chose it. A local engine failure does not start Gemini.

The pretrained wake model is still `hey_jarvis`. This build does not claim a "Hey AYAT" model.

## License

Mark-LVIII is CC BY-NC 4.0, copyright FatihMakes 2026. This adaptation is non-commercial. Upstream notices stay in `LICENSE` and `README.md`.
