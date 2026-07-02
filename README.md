# 🎙️ Personal Voice Assistant — Syntecxhub Internship (Project 1)

A Python **Personal Voice Assistant** named **Nova** that listens to your
voice commands, maps them to actions using rule-based logic, and responds
with speech. Built for the **Syntecxhub Internship Program — Project 1**.

> ✅ Works with a microphone **and** falls back to typed keyboard input if no
> microphone / internet is available, so it runs on any machine.

---

## ✨ Features

| Feature | Description |
| --- | --- |
| 🗣️ **Speech-to-Text** | Converts spoken commands to text using `SpeechRecognition` + Google's free recognizer. |
| 🧠 **Command Mapping** | Rule-based mapping of text to actions (open app, search web, tell time, etc.). |
| 🔊 **Text-to-Speech** | Speaks responses using `pyttsx3` (offline) or `gTTS` (online, optional). |
| 🛡️ **Robust Error Handling** | Gracefully handles no-mic, no-internet, unrecognized speech, and timeouts. |
| ⌨️ **Typed Fallback** | Automatically switches to keyboard input when the mic is unavailable. |

---

## 📂 Project Structure

```
Syntecxhub_Personal_Voice_Assistant/
├── main.py                     # Entry point — runs the assistant loop
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── assistant/
    ├── __init__.py
    ├── config.py               # All settings (name, voice, timeouts, engine)
    ├── text_to_speech.py       # speak() — TTS with graceful fallbacks
    ├── speech_to_text.py       # listen() — STT with typed fallback
    └── commands.py             # Rule-based command → action mapping
```

---

## 🚀 Setup & Installation

### 1. (Recommended) Create a virtual environment
```powershell
python -m venv venv
venv\Scripts\activate        # Windows PowerShell
# source venv/bin/activate   # macOS / Linux
```

### 2. Install dependencies
```powershell
pip install -r requirements.txt
```

> **PyAudio trouble on Windows?** If `pip install PyAudio` fails, run:
> ```powershell
> pip install pipwin
> pipwin install pyaudio
> ```
> The assistant still works without PyAudio — it will use typed input.

### 3. Run the assistant
```powershell
python main.py
```

---

## 💬 Sample Commands

| Say / Type | What it does |
| --- | --- |
| `What time is it?` | Tells the current time |
| `What's today's date?` | Tells today's date |
| `Hello` | Greets you based on time of day |
| `Open browser` | Opens your web browser |
| `Open YouTube` | Opens YouTube |
| `Open calculator` | Opens the calculator app |
| `Open notepad` | Opens Notepad (Windows) |
| `Search the web for Python tutorials` | Runs a Google search |
| `Who are you?` | Introduces the assistant |
| `Help` | Lists available commands |
| `Exit` / `Quit` / `Bye` | Stops the assistant |

---

## ⚙️ Configuration

Edit [`assistant/config.py`](assistant/config.py) to customize behaviour:

- `ASSISTANT_NAME` — change the assistant's name
- `TTS_ENGINE` — `"pyttsx3"` (offline, default) or `"gtts"` (online)
- `USE_MICROPHONE` — set `False` to force typed input
- `TTS_RATE`, `TTS_VOLUME`, `TTS_VOICE_INDEX` — tune the voice
- `LISTEN_TIMEOUT`, `PHRASE_TIME_LIMIT` — tune listening behaviour

---

## 🧩 How It Works

```
┌────────────┐     ┌────────────────┐     ┌──────────────┐     ┌────────────┐
│  Microphone│ ──▶ │ Speech-to-Text │ ──▶ │ Command Map  │ ──▶ │Text-to-Spch│
│  / Keyboard│     │ (recognize)    │     │ (rule-based) │     │ (speak)    │
└────────────┘     └────────────────┘     └──────────────┘     └────────────┘
```

1. **`speech_to_text.listen()`** captures a phrase and returns lowercase text.
2. **`commands.handle_command()`** matches keywords and runs the action.
3. **`text_to_speech.speak()`** voices the response (and prints it too).

---

## 🛠️ Extending It

Add a new command in [`assistant/commands.py`](assistant/commands.py):

```python
def _tell_joke(_: str) -> str:
    return "Why did the developer go broke? Because he used up all his cache!"

# add to the COMMANDS table:
COMMANDS = [
    (("joke", "make me laugh"), _tell_joke),
    # ...existing commands...
]
```

---

## 🧯 Troubleshooting

| Problem | Fix |
| --- | --- |
| No sound output | pyttsx3 needs system TTS; try `TTS_ENGINE = "gtts"` (needs internet). |
| Mic not detected | Install PyAudio (see setup) or use typed input automatically. |
| "Speech service unavailable" | Google STT needs internet; assistant falls back to typing. |
| PyAudio install fails | Use `pipwin install pyaudio` on Windows. |

---

## 📜 Submission Notes (Syntecxhub)

- Repository name: **`Syntecxhub_Personal_Voice_Assistant`**
- Share your internship status on **LinkedIn** and mention **@Syntecxhub**.
- Submit via the official **Submission Form**.

---

**Built with 🐍 Python for the Syntecxhub Internship — Create | Think | Solve**
