"""Central configuration for the Personal Voice Assistant."""

# Name the assistant will respond to / introduce itself as.
ASSISTANT_NAME = "Nova"

# The user name used in greetings (purely cosmetic).
USER_NAME = "Friend"

# -------------------- Text-to-Speech (TTS) --------------------
# Engine to use for speaking:
#   "pyttsx3" -> fully offline, no internet needed (recommended, default)
#   "gtts"    -> online Google TTS, needs internet + playsound
TTS_ENGINE = "pyttsx3"

# pyttsx3 voice settings
TTS_RATE = 175        # speaking speed (words per minute-ish)
TTS_VOLUME = 1.0      # 0.0 to 1.0
TTS_VOICE_INDEX = 0   # 0 = default, 1 = often a second/female voice if installed

# -------------------- Speech-to-Text (STT) --------------------
# When True, the assistant listens through the microphone.
# When False (or if no mic is available), it reads typed input instead.
USE_MICROPHONE = True

# Seconds to wait for the user to start speaking before timing out.
LISTEN_TIMEOUT = 6
# Max seconds of a single spoken phrase.
PHRASE_TIME_LIMIT = 8

# Language for Google's free speech recognizer.
STT_LANGUAGE = "en-US"

# -------------------- Behaviour --------------------
# Words that end the assistant session.
EXIT_KEYWORDS = ("exit", "quit", "stop", "goodbye", "bye", "shutdown")
