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
    response = client.chat.completions.create(
        model=MODEL, messages=messages)
    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    print("bot>", reply)
