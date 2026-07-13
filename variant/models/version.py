"""Version model for the Variant platform."""

from enum import Enum

from pydantic import BaseModel, Field


class VersionStatus(str, Enum):
    """Possible states for a documentation version."""

    DRAFT = "draft"
    PREVIEW = "preview"
    ALPHA = "alpha"
    BETA = "beta"
    RC = "rc"
    RELEASED = "released"
    DEPRECATED = "deprecated"
    ARCHIVED = "archived"


class Version(BaseModel):
    """Represents a version of a product's documentation.

    Versions support aliases (e.g., 'latest', 'stable') and
    track release metadata and lifecycle status.
    """

    id: str = Field(..., description="Unique identifier for the version")
    title: str = Field(..., description="Human-readable version title")
    aliases: list[str] = Field(default_factory=list, description="Alternative names for this version")
    release_date: str | None = Field(None, description="Release date in ISO format")
    status: VersionStatus = Field(
        default=VersionStatus.RELEASED, description="Current lifecycle status"
    )

    model_config = {"frozen": True}