"""
Rule-based command mapping for the Personal Voice Assistant.

Each command is matched by keywords in the user's transcribed text and
mapped to a Python action. Actions return a text response that the caller
speaks aloud. The design is intentionally simple and easy to extend: add a
new (keywords, handler) entry to `COMMANDS`.
"""

from __future__ import annotations

import datetime
import os
import platform
import subprocess
import webbrowser
from typing import Callable, List, Tuple

from . import config

# A handler receives the full command text and returns a spoken response.
Handler = Callable[[str], str]


# -------------------- Individual command handlers --------------------

def _tell_time(_: str) -> str:
    now = datetime.datetime.now().strftime("%I:%M %p")
    return f"The current time is {now}."


def _tell_date(_: str) -> str:
    today = datetime.datetime.now().strftime("%A, %d %B %Y")
    return f"Today is {today}."


def _greet(_: str) -> str:
    hour = datetime.datetime.now().hour
    if hour < 12:
        part = "Good morning"
    elif hour < 17:
        part = "Good afternoon"
    else:
        part = "Good evening"
    return f"{part}, {config.USER_NAME}! How can I help you?"


def _open_browser(_: str) -> str:
    try:
        webbrowser.open("https://www.google.com")
        return "Opening your web browser."
    except Exception as exc:
        return f"Sorry, I could not open the browser. {exc}"


def _search_web(command: str) -> str:
    # Strip the trigger words to isolate the actual query.
    query = command
    for trigger in ("search the web for", "search for", "search web", "search", "google"):
        query = query.replace(trigger, "")
    query = query.strip()

    if not query:
        return "What would you like me to search for?"

    try:
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Here are the search results for {query}."
    except Exception as exc:
        return f"Sorry, I could not perform the search. {exc}"


def _open_youtube(_: str) -> str:
    try:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube."
    except Exception as exc:
        return f"Sorry, I could not open YouTube. {exc}"


def _open_application(command: str) -> str:
    """
    Open a common desktop application. Supports a few well-known apps in a
    cross-platform way; extend the mapping as needed.
    """
    system = platform.system()

    app_map_windows = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "calc": "calc.exe",
        "paint": "mspaint.exe",
        "command prompt": "cmd.exe",
        "cmd": "cmd.exe",
        "explorer": "explorer.exe",
        "file explorer": "explorer.exe",
    }
    app_map_mac = {
        "calculator": "Calculator",
        "calc": "Calculator",
        "notes": "Notes",
        "safari": "Safari",
        "terminal": "Terminal",
    }
    app_map_linux = {
        "calculator": "gnome-calculator",
        "calc": "gnome-calculator",
        "text editor": "gedit",
        "terminal": "gnome-terminal",
        "files": "nautilus",
    }

    if system == "Windows":
        app_map = app_map_windows
    elif system == "Darwin":
        app_map = app_map_mac
    else:
        app_map = app_map_linux

    for name, launcher in app_map.items():
        if name in command:
            try:
                if system == "Windows":
                    os.startfile(launcher)  # type: ignore[attr-defined]
                elif system == "Darwin":
                    subprocess.Popen(["open", "-a", launcher])
                else:
                    subprocess.Popen([launcher])
                return f"Opening {name}."
            except Exception as exc:
                return f"Sorry, I could not open {name}. {exc}"

    return (
        "I am not sure which application to open. "
        "Try saying 'open calculator' or 'open notepad'."
    )


def _who_are_you(_: str) -> str:
    return (
        f"I am {config.ASSISTANT_NAME}, your personal voice assistant, "
        "built in Python for the Syntecxhub internship."
    )


def _help(_: str) -> str:
    return (
        "Here are some things you can ask me: "
        + ", ".join(SAMPLE_COMMANDS)
        + ". Say 'exit' when you want me to stop."
    )


# -------------------- Command table (keywords -> handler) --------------------
# Order matters: more specific phrases should appear before generic ones.
COMMANDS: List[Tuple[Tuple[str, ...], Handler]] = [
    (("what time", "the time", "tell time", "current time"), _tell_time),
    (("what date", "today's date", "the date", "what day"), _tell_date),
    (("hello", "hi ", "hey", "greetings"), _greet),
    (("open youtube",), _open_youtube),
    (("search", "google", "look up"), _search_web),
    (("open browser", "open google", "open chrome"), _open_browser),
    (("open ", "launch ", "start "), _open_application),
    (("who are you", "your name", "about you"), _who_are_you),
    (("help", "what can you do", "commands"), _help),
]


# A user-facing list of example commands (also used by the help action).
SAMPLE_COMMANDS: List[str] = [
    "What time is it?",
    "What's today's date?",
    "Open browser",
    "Open YouTube",
    "Open calculator",
    "Search the web for Python tutorials",
    "Who are you?",
    "Help",
    "Exit",
]


def handle_command(command: str) -> str:
    """
    Map a transcribed command to an action and return the spoken response.

    Returns a friendly fallback message when no rule matches.
    """
    if not command:
        return "I didn't catch that. Could you please repeat?"

    command = command.lower().strip()

    for keywords, handler in COMMANDS:
        if any(keyword in command for keyword in keywords):
            try:
                return handler(command)
            except Exception as exc:  # never let a handler crash the loop
                return f"Something went wrong while handling that. {exc}"

    return (
        "Sorry, I don't know that command yet. "
        "Say 'help' to hear what I can do."
    )


def is_exit_command(command: str) -> bool:
    """Return True if the command asks the assistant to stop."""
    if not command:
        return False
    command = command.lower().strip()
    return any(word in command for word in config.EXIT_KEYWORDS)
