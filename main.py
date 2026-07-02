"""
Personal Voice Assistant  -  Syntecxhub Internship (Project 1)
==============================================================

A hands-free (or typed) AI assistant that:
    1. Listens to a user command  (Speech-to-Text)
    2. Maps it to an action        (rule-based command mapping)
    3. Responds by speaking         (Text-to-Speech)

Run it with:
    python main.py

If a microphone / speech libraries are not available, the assistant
automatically switches to keyboard input so it still works everywhere.
"""

from __future__ import annotations

from assistant import commands, config
from assistant.speech_to_text import input_mode, listen
from assistant.text_to_speech import speak


def print_banner() -> None:
    line = "=" * 56
    print(line)
    print(f"   {config.ASSISTANT_NAME} - Personal Voice Assistant")
    print("   Syntecxhub Internship  |  Project 1")
    print(line)
    print(f"   Input mode : {input_mode()}")
    print(f"   TTS engine : {config.TTS_ENGINE}")
    print(line)
    print("   Sample commands you can try:")
    for cmd in commands.SAMPLE_COMMANDS:
        print(f"     - {cmd}")
    print(line)


def run() -> None:
    """Main interaction loop."""
    print_banner()

    speak(
        f"Hello! I am {config.ASSISTANT_NAME}, your personal voice assistant. "
        "Say 'help' to hear what I can do, or 'exit' to stop."
    )

    while True:
        try:
            command = listen()
        except KeyboardInterrupt:
            print()
            speak("Shutting down. Goodbye!")
            break

        if not command:
            # Nothing understood this round; prompt and continue.
            speak("I didn't catch that. Please try again.")
            continue

        if commands.is_exit_command(command):
            speak("Goodbye! Have a great day.")
            break

        response = commands.handle_command(command)
        speak(response)


def main() -> None:
    try:
        run()
    except Exception as exc:  # top-level safety net
        print(f"[FATAL] Unexpected error: {exc}")


if __name__ == "__main__":
    main()
