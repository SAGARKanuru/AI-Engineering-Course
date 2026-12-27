# Video 10: planning with structured output
from setup import *

from pydantic import BaseModel, Field

class Plan(BaseModel):
    steps: list[str] = Field(description="2 to 4 short research questions")

planner = llm.with_structured_output(Plan)

task = ("Write a short welcome guide for a new hire: "
        "time off, remote work, and expenses.")
plan = planner.invoke(f"Break this task into research questions:\n{task}")

for i, step in enumerate(plan.steps, 1):
    print(i, step)
