"""Thin wrapper around Ollama that always returns validated, structured output."""
from typing import Type, TypeVar

import ollama
from pydantic import BaseModel, ValidationError

from . import config

T = TypeVar("T", bound=BaseModel)


def chat_structured(
    prompt: str,
    schema: Type[T],
    *,
    system: str,
    model: str | None = None,
    num_ctx: int = 8192,
    temperature: float = 0.0,
    retries: int = 2,
) -> T:
    """Ask the local model for JSON matching `schema`; retry if it is malformed."""
    client = ollama.Client(host=config.OLLAMA_HOST)
    last_error: Exception | None = None
    for _ in range(retries + 1):
        response = client.chat(
            model=model or config.MODEL_MAIN,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": prompt},
            ],
            format=schema.model_json_schema(),  # constrains output to the schema
            options={"temperature": temperature, "num_ctx": num_ctx},
        )
        try:
            return schema.model_validate_json(response.message.content)
        except ValidationError as err:
            last_error = err
    raise RuntimeError(f"Model returned invalid JSON after {retries + 1} tries: {last_error}")
