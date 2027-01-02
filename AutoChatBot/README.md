# AI Auto-Reply (Learning Project)

A Python script that copies the open chat (built and tried on WhatsApp Web) using screen coordinates, asks the Gemini API for a short reply, and sends it when the last message is from the other person.

## How it works

1. Drags across the chat and copies the text
2. Finds the sender of the last message
3. Skips it if it is yours or already handled
4. Generates a reply with `gemini-3.5-flash-lite`
5. Pastes it into the message box and presses Enter
6. Waits 5 seconds and repeats

## Requirements

- Windows, Python 3
- WhatsApp Web logged in
- A Gemini API key from [Google AI Studio](https://aistudio.google.com)

```bash
pip install pyautogui pyperclip google-genai
```

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

```powershell
# Windows PowerShell
venv\Scripts\Activate.ps1
```

```bat
:: Windows Command Prompt
venv\Scripts\activate.bat
```

Install all required packages at once:

```bash
pip install -r requirements.txt
```

When you are done, deactivate the environment:

```bash
deactivate
```

## Setup

Set your API key in PowerShell:

```powershell
$env:GEMINI_API_KEY="your_key_here"
```

Update these values in the script for your screen:

| Variable | Meaning |
|---|---|
| `MY_NAME` | Your name exactly as it appears in copied messages |
| `start`, `end` | Drag points covering the messages |
| `app_icon` | Taskbar icon of the browser |
| `msg_box` | Message typing box |

To find positions, run `main.py`, hover over each spot and note the values. Stop it with `Ctrl+C`.

```python
import pyautogui
import time

while True:
    print(pyautogui.position())
    time.sleep(0.5)
```

## Using it with other apps

The same idea can be adapted to Instagram, Facebook Messenger, Telegram and others:

1. Adjust `start`, `end`, `app_icon` and `msg_box`
2. Change the sender detection. The current pattern expects WhatsApp's `[time, date] Name: message` format, and other apps copy text differently
3. Check that the app lets you select and copy messages

These are not tested. Each platform has its own rules on automation, so check them first.

## Run

Open the chat in WhatsApp Web, minimise the browser, then run this from the same PowerShell window (replace `auto_reply.py` with your file name):

```bash
python auto_reply.py
```

The script clicks the taskbar icon to bring the browser forward. To stop it, press `Ctrl+C` in the terminal, or push the mouse into the top-left corner.

## Limitations

- Coordinates depend on screen resolution, zoom, window position and chat layout
- It may work in one chat and fail in another
- Selection can fail or miss the newest message
- At least two messages may need to be selected to get names and timestamps
- Replies are sent without review

## Privacy and responsible use

Copied chat text is sent to Google's Gemini API, and free-tier data may be used to improve Google's products. Test only with people who have agreed. Messaging platforms restrict automation, so your account could be limited. This is for learning, not for bulk or unattended messaging.