# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .job_status import JobStatus

__all__ = ["JobSummary", "_Links", "_LinksSelf"]


class _LinksSelf(BaseModel):
    href: str
    """URL to this resource."""


class _Links(BaseModel):
    """Hypermedia links for this job."""

    self: _LinksSelf


class JobSummary(BaseModel):
    id: str
    """Unique job identifier."""

    api_links: _Links = FieldInfo(alias="_links")
    """Hypermedia links for this job."""

    created_at: int
    """Unix timestamp (seconds) when the job was created."""

    status: JobStatus
    """Current job status."""

    updated_at: int
    """Unix timestamp (seconds) of the job's last state transition (e.g.

    when it started processing or reached a terminal state).
    """

    workflow: Literal[
        "analyze-structure",
        "summarize",
        "generate-contextual-text",
        "moderate",
        "generate-chapters",
        "find-scenes",
        "edit-captions",
        "translate-captions",
        "translate-audio",
        "ask-questions",
        "find-key-moments",
        "generate-engagement-insights",
        "generate-premium-captions",
        "find-best-thumbnails",
    ]
    """Workflow type that created this job."""
