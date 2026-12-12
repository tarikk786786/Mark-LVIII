# License and dependency notes

## Mark-LVIII

- License: Creative Commons Attribution-NonCommercial 4.0
- Copyright: FatihMakes, 2026
- Commercial use is not permitted.
- Upstream notices were kept.

## AYAT source

The AYAT-by-google repository in this workspace has no top-level license file. This merge does not copy AYAT Studio, the daemon, private memory, API keys, OAuth sessions or Academy plugins into Mark-LVIII. Compatible behaviour was reimplemented against Mark's existing contracts.

## Dependencies

No new Python package was added. Windows OneCore speech uses the SAPI COM objects already present on Windows, through PowerShell.

Optional existing extras remain optional:

- `faster-whisper` for local recognition
- `piper-tts` for local neural speech
- `openwakeword` for the pretrained Hey Jarvis wake word

## Voice assets

Microsoft Heera is an operating-system voice, not a redistributed model file. Piper voices stay user-installed. No voice file was committed.
