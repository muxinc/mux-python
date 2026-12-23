# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

from .job_status import JobStatus

__all__ = ["JobListParams"]


class JobListParams(TypedDict, total=False):
    asset_id: str
    """Filter by Mux asset ID"""

    limit: int
    """Maximum number of jobs to return (default 25, max 100)"""

    page: int
    """Page number (default 1)"""

    status: JobStatus
    """Filter by job status"""

    workflow: Literal[
        "analyze-structure",
        "summarize",
        "generate-contextual-text",
        "moderate",
        "generate-chapters",
        "edit-captions",
        "translate-captions",
        "translate-audio",
        "ask-questions",
        "find-key-moments",
        "generate-engagement-insights",
        "generate-premium-captions",
        "find-best-thumbnails",
    ]
    """Filter by workflow name"""
