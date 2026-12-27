# AI Engineering Course - Video 1
# Setup: pip install openai ; set OPENAI_API_KEY and MODEL environment variables

import os
from openai import OpenAI, APIError, RateLimitError

client = OpenAI(max_retries=3, timeout=30)
MODEL = os.environ["MODEL"]
SYSTEM = "You are a friendly study buddy. Keep answers short."
MAX_TURNS = 10

def trim(messages):
    """Keep the system prompt plus the last MAX_TURNS exchanges."""
    return [messages[0]] + messages[1:][-MAX_TURNS * 2:]

def print_stream(stream):
    reply = ""
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            piece = chunk.choices[0].delta.content
            reply += piece
            print(piece, end="", flush=True)
    print()
    return reply


messages = [{"role": "system", "content": SYSTEM}]

while True:
    user = input("you> ").strip()
    if user in {"quit", "exit"}:
        break
    messages.append({"role": "user", "content": user})
    try:
        stream = client.chat.completions.create(
            model=MODEL, messages=trim(messages), stream=True)
        print("bot> ", end="", flush=True)
        reply = print_stream(stream)
    except RateLimitError:
        print("Rate limited - wait a moment, then try again.")
        messages.pop()  # drop the unanswered question
        continue
    except APIError as err:
        print("API error:", err)
        messages.pop()
        continue
    messages.append({"role": "assistant", "content": reply})
