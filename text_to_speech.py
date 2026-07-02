"""
Text-to-Speech (TTS) module.

Provides a single `speak(text)` function that converts text into spoken
audio. It uses pyttsx3 (offline) by default and can fall back to gTTS
(online) if configured. If both fail, it degrades gracefully to printing
the text so the assistant never crashes.
"""

from __future__ import annotations

from . import config

# ---- Try to initialise the offline pyttsx3 engine once at import time ----
_pyttsx3_engine = None
try:
    import pyttsx3

    _pyttsx3_engine = pyttsx3.init()
    _pyttsx3_engine.setProperty("rate", config.TTS_RATE)
    _pyttsx3_engine.setProperty("volume", config.TTS_VOLUME)

    voices = _pyttsx3_engine.getProperty("voices")
    if voices and 0 <= config.TTS_VOICE_INDEX < len(voices):
        _pyttsx3_engine.setProperty("voice", voices[config.TTS_VOICE_INDEX].id)
except Exception as exc:  # pragma: no cover - depends on system audio
    print(f"[TTS] Could not initialise pyttsx3: {exc}")
    _pyttsx3_engine = None


def _speak_pyttsx3(text: str) -> bool:
    """Speak using the offline pyttsx3 engine. Returns True on success."""
    if _pyttsx3_engine is None:
        return False
    try:
        _pyttsx3_engine.say(text)
        _pyttsx3_engine.runAndWait()
        return True
    except Exception as exc:  # pragma: no cover
        print(f"[TTS] pyttsx3 playback failed: {exc}")
        return False


def _speak_gtts(text: str) -> bool:
    """Speak using online Google TTS. Returns True on success."""
    try:
        import os
        import tempfile

        from gtts import gTTS
        from playsound import playsound

        tts = gTTS(text=text, lang="en")
        tmp_path = os.path.join(tempfile.gettempdir(), "assistant_tts.mp3")
        tts.save(tmp_path)
        playsound(tmp_path)
        try:
            os.remove(tmp_path)
        except OSError:
            pass
        return True
    except Exception as exc:  # pragma: no cover - needs network
        print(f"[TTS] gTTS playback failed: {exc}")
        return False


def speak(text: str) -> None:
    """
    Speak the given text aloud.

    The text is always printed so the interaction is visible even when
    audio output is unavailable.
    """
    if not text:
        return

    print(f"{config.ASSISTANT_NAME}: {text}")

    engine = config.TTS_ENGINE.lower()
    spoken = False

    if engine == "gtts":
        spoken = _speak_gtts(text)
        if not spoken:  # fall back to offline engine
            spoken = _speak_pyttsx3(text)
    else:  # default -> pyttsx3
        spoken = _speak_pyttsx3(text)
        if not spoken:  # last resort try online
            spoken = _speak_gtts(text)

    # If nothing worked, the printed line above is the graceful fallback.
