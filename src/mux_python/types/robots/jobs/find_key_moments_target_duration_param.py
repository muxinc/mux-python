# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["FindKeyMomentsTargetDurationParam"]


class FindKeyMomentsTargetDurationParam(TypedDict, total=False):
    """Preferred highlight duration range in seconds.

    Best-effort guidance, with millisecond precision.
    """

    max: Required[float]
    """Preferred maximum highlight duration in seconds, with millisecond precision."""

    min: Required[float]
    """Preferred minimum highlight duration in seconds, with millisecond precision."""
