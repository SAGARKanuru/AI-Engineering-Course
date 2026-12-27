# AI Engineering Course - Video 2: Prompt Engineering in Code
# pip install openai pydantic ; set OPENAI_API_KEY and MODEL

import os
from openai import OpenAI
from pydantic import ValidationError

from models import Ticket
from prompts import build_messages

client = OpenAI()
MODEL = os.environ["MODEL"]

def classify(ticket: str, retries: int = 2) -> Ticket:
    messages = build_messages(ticket)
    for attempt in range(retries + 1):
        response = client.chat.completions.create(
            model=MODEL, messages=messages, temperature=0,
            response_format={"type": "json_object"})
        raw = response.choices[0].message.content
        try:
            return Ticket.model_validate_json(raw)
        except ValidationError as err:
            messages = messages + [
                {"role": "assistant", "content": raw},
                {"role": "user", "content": f"Fix this error: {err}"},
            ]
    raise ValueError("No valid ticket after retries")


def classify_strict(ticket: str) -> Ticket:
    completion = client.chat.completions.parse(
        model=MODEL,
        messages=build_messages(ticket),
        response_format=Ticket,
        temperature=0,
    )
    message = completion.choices[0].message
    if message.refusal:
        raise ValueError(f"Model refused: {message.refusal}")
    return message.parsed
