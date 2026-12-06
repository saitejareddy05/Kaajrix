import pymupdf

from kaajrix.profile.grounding import check_grounding
from kaajrix.profile.parser import extract_text
from kaajrix.profile.schema import Basics, Profile, Work

RESUME = """Asha Rao
asha@example.com
Skills: Python, FastAPI, SQL
Experience: Backend Intern at Acme Corp
"""


def test_empty_profile_is_valid_and_roundtrips():
    p = Profile()
    assert Profile.model_validate_json(p.model_dump_json()) == p


def test_grounded_profile_has_no_warnings():
    p = Profile(
        basics=Basics(name="Asha Rao", email="asha@example.com"),
        skills=["Python", "FastAPI", "SQL"],
        work=[Work(company="Acme Corp", title="Backend Intern")],
    )
    assert check_grounding(p, RESUME) == []


def test_fabricated_facts_are_flagged():
    p = Profile(
        skills=["Python", "Kubernetes"],
        work=[Work(company="Google", title="Staff Engineer")],
    )
    warnings = check_grounding(p, RESUME)
    assert any("Kubernetes" in w for w in warnings)
    assert any("Google" in w for w in warnings)
    assert any("Staff Engineer" in w for w in warnings)


def test_extract_text_from_pdf(tmp_path):
    pdf = tmp_path / "Resume.pdf"
    doc = pymupdf.open()
    doc.new_page().insert_text((72, 72), "Asha Rao - Python developer")
    doc.save(pdf)
    assert "Asha Rao" in extract_text(pdf)
