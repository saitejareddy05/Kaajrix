"""Resume PDF -> structured master profile (local LLM, no cloud)."""
from pathlib import Path

import pymupdf  # PyMuPDF

from .. import config
from ..llm import chat_structured
from .grounding import check_grounding
from .schema import Profile

MAX_CHARS = 15000  # keeps the prompt inside an 8k-token context window

SYSTEM_PROMPT = """You extract structured data from a resume.
Rules:
- Use ONLY information that is written in the resume text.
- NEVER invent or guess employers, titles, dates, skills, degrees or numbers.
- If a field is missing, leave it as an empty string or empty list.
- Copy bullet points as written; do not rewrite or embellish them.
- Put every skill/tool/language/framework the resume mentions into `skills`."""


def extract_text(pdf_path: str | Path) -> str:
    """Pull plain text out of every page of a PDF."""
    with pymupdf.open(pdf_path) as doc:
        return "\n".join(page.get_text() for page in doc).strip()


def parse_resume(pdf_path: str | Path, model: str | None = None) -> tuple[Profile, list[str]]:
    """Parse a resume PDF. Returns (profile, grounding_warnings)."""
    text = extract_text(pdf_path)
    if len(text) < 50:
        raise ValueError(
            "Almost no text found. The PDF may be a scanned image; OCR support is planned."
        )
    notes: list[str] = []
    if len(text) > MAX_CHARS:
        notes.append(f"Resume text truncated from {len(text)} to {MAX_CHARS} characters.")
        text = text[:MAX_CHARS]

    profile = chat_structured(
        f"Resume text:\n\n{text}",
        Profile,
        system=SYSTEM_PROMPT,
        model=model or config.MODEL_MAIN,
    )
    return profile, notes + check_grounding(profile, text)
