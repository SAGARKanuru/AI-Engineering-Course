# AI Engineering Course - Video 2: Prompt Engineering in Code
# pip install openai pydantic ; set OPENAI_API_KEY and MODEL

from typing import Literal
from pydantic import BaseModel

class Ticket(BaseModel):
    category: Literal["billing", "technical", "account",
                      "feature_request", "other"]
    urgency: Literal["low", "medium", "high"]
    summary: str
    needs_human: bool
