# AI Engineering Course - Video 1
# Setup: pip install openai ; set OPENAI_API_KEY and MODEL environment variables

import os
from openai import OpenAI

client = OpenAI()  # reads OPENAI_API_KEY from your environment
MODEL = os.environ["MODEL"]  # the model name from your provider

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are a concise teacher."},
        {"role": "user", "content": "Explain tokens in one sentence."},
    ],
    temperature=0.2,
    max_completion_tokens=100,
)

print(response.choices[0].message.content)
print(response.usage)

# --- cost estimate (example prices; check your provider) ---
u = response.usage
PRICE_IN = 0.15 / 1_000_000   # $ per input token (example)
PRICE_OUT = 0.60 / 1_000_000  # $ per output token (example)

cost = u.prompt_tokens * PRICE_IN + u.completion_tokens * PRICE_OUT
print(f"{u.total_tokens} tokens, about ${cost:.6f}")
