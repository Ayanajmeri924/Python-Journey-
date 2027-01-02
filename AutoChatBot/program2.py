import os
import re
import time
import pyautogui
import pyperclip
from google import genai
import ollama

MY_NAME = "Ayan"                 # exactly as it appears in the copied text
start = (1889, 199)
end = (1137, 1003)
# app_icon = (1415, 1052)
app_icon = (1385 ,1051)
msg_box = (1000, 1000)           # CHANGE to your message box position

pyautogui.PAUSE = 0.05
pyautogui.FAILSAFE = True        # push mouse into top-left corner to stop
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

def copy_chat():
    pyperclip.copy("")
    pyautogui.moveTo(*start)
    pyautogui.mouseDown()
    pyautogui.moveRel(15, 5, duration=0.15)
    pyautogui.moveTo(*end, duration=0.4)
    pyautogui.mouseUp()
    time.sleep(0.2)
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(0.2)
    pyautogui.click(*msg_box)    # deselect
    return pyperclip.paste()


time.sleep(3)
pyautogui.click(*app_icon)       # open WhatsApp once
time.sleep(2)

last_handled = None

while True:
    chat = copy_chat()
    found = list(re.finditer(r"^\[[^\]]+\] ([^:]+): ", chat, re.MULTILINE))

    if found:
        sender = found[-1].group(1).strip()
        last_msg = chat[found[-1].start():].strip()

        if sender != MY_NAME and last_msg != last_handled:
            try:
                reply = ollama.chat(
                model="llama3.2:3b",
                messages=[{"role": "system", "content": f"You are {MY_NAME}. Reply to the last message " 
                                                        "in one short, casual line. Return only the reply."},
                            {"role": "user", "content": chat},
                        ],
                    ).message.content.strip()

                pyperclip.copy(reply)
                pyautogui.click(*msg_box)
                pyautogui.hotkey('ctrl', 'v')
                time.sleep(0.2)
                pyautogui.press('enter')
                last_handled = last_msg
                print("Sent:", reply)
            except Exception as e:
                print("Error:", e)
                time.sleep(30)   # e.g. rate limit

    time.sleep(5)

# import pyautogui
# import pyperclip
# import time

# start = (675,187)
# end = (1078,964)

# time.sleep(3)
# pyautogui.click(1415,1052)   # open WhatsApp
# time.sleep(2)

# pyperclip.copy("")            # so old clipboard text doesn't mislead you

# pyautogui.moveTo(*start, duration=0.5)
# time.sleep(0.3)
# pyautogui.mouseDown()
# time.sleep(0.3)

# # small first move so the app detects a drag
# pyautogui.moveRel(15, 5, duration=0.3)
# pyautogui.moveTo(*end, duration=2)
# time.sleep(0.5)
# pyautogui.mouseUp()

# time.sleep(0.5)
# pyautogui.hotkey('ctrl', 'c')
# time.sleep(0.5)

# pyautogui.click(1078,964) # dis select the text

# time.sleep(0.3)
# pyautogui.click(1415,1052)   # close WhatsApp


# text = pyperclip.paste()
# print(text if text else "Nothing was selected")