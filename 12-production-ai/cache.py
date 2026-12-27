# Video 12: exact-match caching
import os, time
from langchain.chat_models import init_chat_model
from langchain_core.globals import set_llm_cache
from langchain_core.caches import InMemoryCache

set_llm_cache(InMemoryCache())      # production: a shared cache, like Redis

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0)
question = "In one sentence: what is Acme Cloud's refund window?"

for attempt in (1, 2):
    start = time.perf_counter()
    answer = llm.invoke(question).content
    ms = (time.perf_counter() - start) * 1000
    print(f"attempt {attempt}: {ms:.0f} ms  {answer}")
