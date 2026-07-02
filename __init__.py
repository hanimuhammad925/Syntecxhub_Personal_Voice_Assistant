"""
Personal Voice Assistant package.

Modules:
    config          - central settings for the assistant
    text_to_speech  - speech output (pyttsx3 offline / gTTS online)
    speech_to_text  - speech/text input (SpeechRecognition + typed fallback)
    commands        - rule-based command mapping and actions
"""

__version__ = "1.0.0"
__all__ = ["config", "text_to_speech", "speech_to_text", "commands"]
