"""Windows voice discovery for AYAT on the Mark-LVIII runtime.

System.Speech sees only desktop SAPI voices. OneCore voices such as Microsoft
Heera live in a separate category and are listed here through SAPI COM, without
adding a Python dependency. Selection never substitutes a male or unrelated
language voice.
"""

from __future__ import annotations

import platform
import shutil
import subprocess
from pathlib import Path
from typing import Optional

_NO_WINDOW = 0x08000000 if platform.system() == "Windows" else 0
ONECORE = r"HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech_OneCore\Voices"
SAPI = r"HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices"


def _powershell() -> Optional[str]:
    return shutil.which("pwsh") or shutil.which("powershell")


def _run_ps(script: str, timeout: float = 25.0) -> subprocess.CompletedProcess | None:
    ps = _powershell()
    if not ps:
        return None
    return subprocess.run(
        [ps, "-NoProfile", "-NonInteractive", "-Command", script],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
        creationflags=_NO_WINDOW,
    )


def list_windows_voices() -> list[dict]:
    if platform.system() != "Windows" or not _powershell():
        return []
    script = r"""
$ErrorActionPreference = 'SilentlyContinue'
function Read-Category($id, $source) {
  $cat = New-Object -ComObject SAPI.SpObjectTokenCategory
  $cat.SetId($id, $false)
  $tokens = $cat.EnumerateTokens()
  for ($i = 0; $i -lt $tokens.Count; $i++) {
    $token = $tokens.Item($i)
    $name = $token.GetDescription()
    $gender = ''
    $lang = ''
    try { $gender = $token.GetAttribute('Gender') } catch {}
    try { $lang = $token.GetAttribute('Language') } catch {}
    Write-Output ($source + "`t" + $token.Id + "`t" + $name + "`t" + $gender + "`t" + $lang)
  }
}
Read-Category 'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech_OneCore\Voices' 'onecore'
Read-Category 'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices' 'sapi'
"""
    rows = []
    seen = set()
    result = _run_ps(script)
    if result is None or result.returncode != 0:
        return []
    for line in result.stdout.decode("utf-8", "replace").splitlines():
        parts = line.split("\t")
        if len(parts) < 5:
            continue
        source, token_id, name, gender, language = parts[:5]
        key = name.strip().lower()
        if not key or key in seen:
            continue
        seen.add(key)
        rows.append({
            "name": name.strip(),
            "id": token_id.strip(),
            "gender": gender.strip(),
            "language": language.strip().lower(),
            "source": source.strip(),
        })
    return rows


def voice_names() -> list[str]:
    return [row["name"] for row in list_windows_voices()]


def _female(row: dict) -> bool:
    gender = (row.get("gender") or "").lower()
    name = (row.get("name") or "").lower()
    if "male" in gender and "female" not in gender:
        return False
    if gender == "female":
        return True
    return any(token in name for token in ("heera", "zira", "kalpana", "swara"))


def select_voice(spoken_language: str, voices: Optional[list[dict]] = None) -> Optional[dict]:
    lang = (spoken_language or "").strip().lower()
    catalog = voices if voices is not None else list_windows_voices()
    females = [row for row in catalog if _female(row)]

    def named(*needles: str) -> Optional[dict]:
        for needle in needles:
            for row in females:
                if needle in row["name"].lower():
                    return row
        return None

    if lang == "english":
        return named("heera", "neerja")
    if lang in {"hindi", "hinglish"}:
        hindi = []
        for row in females:
            blob = f"{row['name']} {row.get('language', '')}".lower()
            if "hindi" in blob or row.get("language") in {"439", "0439", "hi-in"}:
                hindi.append(row)
        for preferred in ("kalpana", "swara"):
            for row in hindi:
                if preferred in row["name"].lower():
                    return row
        return hindi[0] if hindi else None
    if lang in {"urdu", "roman urdu", "roman_urdu"}:
        urdu = []
        for row in females:
            blob = f"{row['name']} {row.get('language', '')}".lower()
            if "urdu" in blob or "ur-" in blob:
                urdu.append(row)
        return urdu[0] if urdu else None
    return None


def token_id_for(name: str, voices: Optional[list[dict]] = None) -> str:
    wanted = (name or "").strip().lower()
    for row in voices if voices is not None else list_windows_voices():
        if row["name"].lower() == wanted or wanted in row["name"].lower():
            return row["id"]
    return ""


def synthesize_onecore(text_file: str, wav_file: str, voice_name: str, rate: int = 0) -> None:
    token_id = token_id_for(voice_name)
    if not token_id:
        raise RuntimeError(f"Windows voice not found: {voice_name}")
    safe_id = token_id.replace("'", "''")
    safe_txt = text_file.replace("'", "''")
    safe_wav = wav_file.replace("'", "''")
    script = (
        "$token = New-Object -ComObject SAPI.SpObjectToken;"
        f"$token.SetId('{safe_id}', '', $false);"
        "$voice = New-Object -ComObject SAPI.SpVoice;"
        "$voice.Voice = $token;"
        f"$voice.Rate = {max(-10, min(10, int(rate)))};"
        "$stream = New-Object -ComObject SAPI.SpFileStream;"
        f"$stream.Open('{safe_wav}', 3);"
        "$voice.AudioOutputStream = $stream;"
        f"$text = [System.IO.File]::ReadAllText('{safe_txt}', [System.Text.Encoding]::UTF8);"
        "$voice.Speak($text) | Out-Null;"
        "$stream.Close();"
    )
    result = _run_ps(script, timeout=60)
    if result is None or result.returncode != 0:
        detail = ""
        if result is not None:
            detail = result.stderr.decode("utf-8", "replace")[:200]
        raise RuntimeError(detail or "OneCore synthesis failed")
    wav = Path(wav_file)
    if not wav.exists() or wav.stat().st_size < 44:
        raise RuntimeError("OneCore synthesis produced no audio")
