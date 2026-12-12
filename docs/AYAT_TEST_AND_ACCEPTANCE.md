# Test and acceptance

## Automated

```text
python tools/test_ayat_merge.py
python -m providers._tests
python tools/test_window_control.py
```

These checks cover identity, language detection, voice refusal, action loading, factory host-execution refusal, MCP allowlisting and the emergency stop.

## Hardware

Microphone, speaker, wake word, barge-in and avatar mouth movement must be tested on the Windows machine with the real devices. A passing unit test is not hardware proof.

## Remaining limits

- Hey AYAT is not a trained wake phrase.
- Hindi and Urdu speech need a matching local female voice.
- Gemini Live remains optional and key-gated.
- AYAT Studio was not copied in as a second runtime.
- Generated factory code is not executed on the host.
