from google import genai
from google.genai import types

client = genai.Client()

chat = client.chats.create(
    # model="gemini-3.8-flash",
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="You are Jarvis, a voice assistant. "
        "Reply in one or two short sentences, without markdown."
    ),
)
print(str(chat))