"""Fabrication guard: every name the model outputs must appear in the source text.

Used now to check the resume parser; later it will check tailored resumes
against the master profile so the bot can never invent skills or employers.
"""
import re

from .schema import Profile


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.lower())


def _present(value: str, haystack: str) -> bool:
    value = _norm(value)
    return not value or value in haystack


def check_grounding(profile: Profile, source_text: str) -> list[str]:
    """Return a warning for each extracted fact that is not found in the source."""
    src = _norm(source_text)
    warnings: list[str] = []

    def check(kind: str, value: str) -> None:
        if value and not _present(value, src):
            warnings.append(f"{kind} not found in source text: {value!r}")

    check("name", profile.basics.name)
    check("email", profile.basics.email)
    check("phone", profile.basics.phone)
    for skill in profile.skills:
        check("skill", skill)
    for w in profile.work:
        check("company", w.company)
        check("job title", w.title)
    for e in profile.education:
        check("institution", e.institution)
    for p in profile.projects:
        check("project", p.name)
        for t in p.tech:
            check("project tech", t)
    for c in profile.certifications:
        check("certification", c.name)
    return warnings
