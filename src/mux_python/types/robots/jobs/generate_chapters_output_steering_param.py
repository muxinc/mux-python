# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

from ...._types import SequenceNotStr

__all__ = ["GenerateChaptersOutputSteeringParam"]


class GenerateChaptersOutputSteeringParam(TypedDict, total=False):
    """
    Curated output_steering controls for chapter style, granularity, audience, and brand terminology. These controls guide model behavior but do not guarantee exact output.
    """

    audience: str
    """Intended audience used as best-effort model guidance.

    Does not change the output schema.
    """

    brand_terms: SequenceNotStr[str]
    """Preferred brand or domain terms to use when supported by the source content.

    The combined length of all terms must be 240 characters or fewer.
    """

    chapter_granularity: Literal["coarse", "balanced", "fine"]
    """Best-effort guidance for how coarse or fine chapter boundaries should be."""

    chapter_style: Literal["descriptive", "punchy", "educational", "seo", "platform_neutral"]
    """Best-effort style guidance for generated chapter titles."""
