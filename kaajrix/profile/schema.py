"""Master profile: the single source of truth about a person.

Every field has a default so small local models can't fail validation by
omitting something. Tailored resumes are always built FROM this profile.
"""
from pydantic import BaseModel, Field


class Link(BaseModel):
    label: str = ""  # e.g. "GitHub", "LinkedIn", "Portfolio"
    url: str = ""


class Basics(BaseModel):
    name: str = ""
    email: str = ""
    phone: str = ""
    location: str = ""
    links: list[Link] = Field(default_factory=list)


class Work(BaseModel):
    company: str = ""
    title: str = ""
    start: str = ""
    end: str = ""  # "Present" if current
    location: str = ""
    highlights: list[str] = Field(default_factory=list)


class Education(BaseModel):
    institution: str = ""
    degree: str = ""
    field: str = ""
    start: str = ""
    end: str = ""
    score: str = ""  # CGPA / percentage as written


class Project(BaseModel):
    name: str = ""
    description: str = ""
    tech: list[str] = Field(default_factory=list)
    highlights: list[str] = Field(default_factory=list)
    url: str = ""


class Certification(BaseModel):
    name: str = ""
    issuer: str = ""
    year: str = ""


class Profile(BaseModel):
    basics: Basics = Field(default_factory=Basics)
    summary: str = ""
    skills: list[str] = Field(default_factory=list)
    work: list[Work] = Field(default_factory=list)
    education: list[Education] = Field(default_factory=list)
    projects: list[Project] = Field(default_factory=list)
    certifications: list[Certification] = Field(default_factory=list)
    achievements: list[str] = Field(default_factory=list)
