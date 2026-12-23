# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ...._models import BaseModel

__all__ = ["FindKeyMomentsTargetDuration"]


class FindKeyMomentsTargetDuration(BaseModel):
    """Preferred highlight duration range in seconds.

    Best-effort guidance, with millisecond precision.
    """

    max: float
    """Preferred maximum highlight duration in seconds, with millisecond precision."""

    min: float
    """Preferred minimum highlight duration in seconds, with millisecond precision."""
