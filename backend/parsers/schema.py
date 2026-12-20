"""CV data schema validation."""

from typing import Any, Dict, List, Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class Location(BaseModel):
    """Structured location (rendered as "city, region" in the layout)."""

    city: str
    region: Optional[str] = None
    street: Optional[str] = None
    postal_code: Optional[str] = None


class Personal(BaseModel):
    """Personal header block: name, role and contact details."""

    name: str
    title: str
    headline: Optional[str] = None
    location: Location
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    linkedin: Optional[str] = None
    github: Optional[str] = None


class Highlight(BaseModel):
    """Achievement bullet; the optional label is rendered in bold."""

    text: str
    label: Optional[str] = None


class CompetencyGroup(BaseModel):
    """Group of competencies rendered as one row in the skills table."""

    id: str
    title: str
    items: List[str] = Field(default_factory=list)


class Experience(BaseModel):
    """Work experience entry."""

    title: str
    company: str
    location: str
    period: str
    description: Optional[str] = None
    highlights: List[Highlight] = Field(default_factory=list)
    environment: Optional[str] = None
    technologies: List[str] = Field(default_factory=list)


class Education(BaseModel):
    """Education entry."""

    degree: str
    institution: str
    location: Optional[str] = None
    period: Optional[str] = None
    description: Optional[str] = None


class Language(BaseModel):
    """Spoken language and proficiency level."""

    id: Optional[str] = None
    language: str
    level: str


class Certification(BaseModel):
    """Professional certification entry."""

    id: Optional[str] = None
    name: str
    issuer: Optional[str] = None
    date: Optional[str] = None


class Training(BaseModel):
    """Continuous training / course entry."""

    id: Optional[str] = None
    name: str
    issuer: Optional[str] = None
    date: Optional[str] = None


class Project(BaseModel):
    """Personal project entry (rendered in the project cards)."""

    id: str
    name: str
    description: str
    date: Optional[str] = None
    repository: Optional[str] = None
    technologies: List[str] = Field(default_factory=list)


class CVData(BaseModel):
    """Complete CV data structure."""

    personal: Personal
    summary: str
    competency_groups: List[CompetencyGroup] = Field(default_factory=list)
    experience: List[Experience] = Field(default_factory=list)
    education: List[Education] = Field(default_factory=list)
    skills: List[str] = Field(default_factory=list)
    languages: List[Language] = Field(default_factory=list)
    certifications: List[Certification] = Field(default_factory=list)
    continuous_training: List[Training] = Field(default_factory=list)
    personal_projects: List[Project] = Field(default_factory=list)

    # Unknown keys are kept (they may be used by custom templates)
    model_config = ConfigDict(extra="allow")


def validate_cv(data: Dict[str, Any]) -> CVData:
    """Validate CV data against schema.

    Args:
        data: CV data dictionary

    Returns:
        Validated CVData object

    Raises:
        ValidationError: If data doesn't match schema
    """
    return CVData(**data)
