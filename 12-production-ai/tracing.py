# Video 12: trace every model call: tokens, latency and cost
import time
from langchain_core.callbacks import BaseCallbackHandler
from assistant import assistant

PRICE_IN, PRICE_OUT = 0.15, 0.60    # $ per million tokens: use your model's prices

class CostTracker(BaseCallbackHandler):
    def __init__(self):
        self.calls, self.tokens_in, self.tokens_out = 0, 0, 0

    def on_chat_model_start(self, serialized, messages, **kwargs):
        self.start = time.perf_counter()

    def on_llm_end(self, response, **kwargs):
        usage = response.generations[0][0].message.usage_metadata or {}
        self.calls += 1
        self.tokens_in += usage.get("input_tokens", 0)
        self.tokens_out += usage.get("output_tokens", 0)
        ms = (time.perf_counter() - self.start) * 1000
        print(f"call {self.calls}: {usage.get('input_tokens')} in, "
              f"{usage.get('output_tokens')} out, {ms:.0f} ms")

    def cost(self) -> float:
        return (self.tokens_in * PRICE_IN + self.tokens_out * PRICE_OUT) / 1e6

tracker = CostTracker()
config = {"configurable": {"thread_id": "trace-1"}, "callbacks": [tracker]}
assistant.invoke({"messages": [("user", "How long do refunds take?")]}, config)
total = tracker.tokens_in + tracker.tokens_out
print(f"{tracker.calls} calls, {total} tokens, ${tracker.cost():.5f}")
