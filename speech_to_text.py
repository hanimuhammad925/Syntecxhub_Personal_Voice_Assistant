"""
Speech-to-Text (STT) module.

Provides `listen()` which returns the user's command as lowercase text.
It prefers live microphone input via the SpeechRecognition library and
Google's free recogniser. If the microphone or the speech libraries are
unavailable, it automatically falls back to typed keyboard input so the
assistant still works everywhere.
"""

from __future__ import annotations

from typing import Optional

from . import config

# ---- Detect availability of speech recognition + microphone ----
_sr = None
_mic_available = False
try:
    import speech_recognition as sr

    _sr = sr
    try:
        # Probe for a usable microphone (needs PyAudio installed).
        sr.Microphone.list_microphone_names()
        _mic_available = True
    except Exception:
        _mic_available = False
except Exception:
    _sr = None
    _mic_available = False


def _typed_input() -> str:
    """Read a command typed on the keyboard (used as a fallback)."""
    try:
        return input("You (type): ").strip().lower()
    except (EOFError, KeyboardInterrupt):
        return "exit"


def _listen_microphone() -> Optional[str]:
    """
    Capture and transcribe one spoken phrase from the microphone.

    Returns the recognised text, an empty string when nothing usable was
    heard, or None if the microphone path failed and we should fall back
    to typed input.
    """
    recognizer = _sr.Recognizer()
    try:
        with _sr.Microphone() as source:
            print("Listening... (speak now)")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(
                source,
                timeout=config.LISTEN_TIMEOUT,
                phrase_time_limit=config.PHRASE_TIME_LIMIT,
            )
    except _sr.WaitTimeoutError:
        print("[STT] No speech detected (timeout).")
        return ""
    except Exception as exc:
        # Microphone genuinely unavailable -> signal fallback to typing.
        print(f"[STT] Microphone error: {exc}")
        return None

    try:
        text = recognizer.recognize_google(audio, language=config.STT_LANGUAGE)
        print(f"You (said): {text}")
        return text.strip().lower()
    except _sr.UnknownValueError:
        print("[STT] Could not understand the audio.")
        return ""
    except _sr.RequestError as exc:
        print(f"[STT] Speech service unavailable (no internet?): {exc}")
        return None  # fall back to typing


def listen() -> str:
    """
    Return the next user command as lowercase text.

    Automatically chooses microphone or typed input based on config and
    hardware availability, with a safe fallback in every failure case.
    """
    use_mic = config.USE_MICROPHONE and _mic_available and _sr is not None

    if use_mic:
        result = _listen_microphone()
        if result is None:
            # Microphone/network failed this round -> switch to typing.
            return _typed_input()
        return result

    # No microphone available (or disabled) -> typed input.
    return _typed_input()


def input_mode() -> str:
    """Return a human-readable description of the active input mode."""
    if config.USE_MICROPHONE and _mic_available and _sr is not None:
        return "microphone"
    return "keyboard (typed)"
