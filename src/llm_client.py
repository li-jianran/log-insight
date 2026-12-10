"""Thin wrapper around the LLM API. --mock lets you run everything offline."""
import json
import re

MODEL = "claude-sonnet-5-5"


def ask_llm(system: str, prompt: str) -> str:
    import anthropic  # imported here so mock mode works without the package

    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment
    msg = client.messages.create(
        model=MODEL,
        max_tokens=1000,
        system=system,
        messages=[{"role": "user", "content": prompt}],
    )
    return msg.content[0].text


def parse_json(text: str):
    """LLMs sometimes wrap JSON in ```json fences; strip them before parsing."""
    cleaned = re.sub(r"```(?:json)?", "", text).strip()
    return json.loads(cleaned)
