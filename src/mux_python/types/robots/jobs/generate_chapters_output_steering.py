# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["GenerateChaptersOutputSteering"]


class GenerateChaptersOutputSteering(BaseModel):
    """
    Curated output_steering controls for chapter style, granularity, audience, and brand terminology. These controls guide model behavior but do not guarantee exact output.
    """

    audience: Optional[str] = None
    """Intended audience used as best-effort model guidance.

    Does not change the output schema.
    """

    brand_terms: Optional[List[str]] = None
    """Preferred brand or domain terms to use when supported by the source content.

    The combined length of all terms must be 240 characters or fewer.
    """

    chapter_granularity: Optional[Literal["coarse", "balanced", "fine"]] = None
    """Best-effort guidance for how coarse or fine chapter boundaries should be."""

    chapter_style: Optional[Literal["descriptive", "punchy", "educational", "seo", "platform_neutral"]] = None
    """Best-effort style guidance for generated chapter titles."""
