"""Shared Ollama client with optional per-execution prompt tracing."""

from contextlib import contextmanager
from contextvars import ContextVar
from time import perf_counter

import ollama

MODEL_NAME = "qwen3.5:4b"
OLLAMA_HOST = "http://localhost:11434"

client = ollama.Client(host=OLLAMA_HOST)
_ACTIVE_TRACE = ContextVar("active_llm_trace", default=None)


@contextmanager
def capture_llm_calls():
    """Capture all LLM calls made inside this context."""
    calls = []
    token = _ACTIVE_TRACE.set(calls)
    try:
        yield calls
    finally:
        _ACTIVE_TRACE.reset(token)


def get_llm_response(messages, temperature=0.7, response_format=None):
    """Call Ollama and optionally record prompts, response, and latency."""
    started = perf_counter()

    kwargs = {
        "model": MODEL_NAME,
        "messages": messages,
        "options": {"temperature": temperature},
    }
    if response_format:
        kwargs["format"] = response_format

    response = client.chat(**kwargs)
    content = response.message.content
    elapsed = perf_counter() - started

    trace = _ACTIVE_TRACE.get()
    if trace is not None:
        trace.append({
            "model": MODEL_NAME,
            "temperature": temperature,
            "response_format": response_format,
            "messages": [dict(message) for message in messages],
            "response": content,
            "execution_time": elapsed,
        })

    return content
