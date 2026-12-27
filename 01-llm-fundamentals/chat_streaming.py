# AI Engineering Course - Video 1
# Setup: pip install openai ; set OPENAI_API_KEY and MODEL environment variables

import os
from openai import OpenAI

client = OpenAI()
MODEL = os.environ["MODEL"]
SYSTEM = "You are a friendly study buddy. Keep answers short."
messages = [{"role": "system", "content": SYSTEM}]

while True:
    user = input("you> ").strip()
    if user in {"quit", "exit"}:
        break
    messages.append({"role": "user", "content": user})

    stream = client.chat.completions.create(
        model=MODEL, messages=messages, stream=True)

    print("bot> ", end="", flush=True)
    reply = ""
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            piece = chunk.choices[0].delta.content
            reply += piece
            print(piece, end="", flush=True)
    print()
    messages.append({"role": "assistant", "content": reply})
