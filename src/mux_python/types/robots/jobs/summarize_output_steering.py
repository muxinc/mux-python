# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ...._models import BaseModel
from .summary_tag_taxonomy import SummaryTagTaxonomy
from ..output_steering_scope import OutputSteeringScope

__all__ = ["SummarizeOutputSteering"]


class SummarizeOutputSteering(BaseModel):
    """
    Curated output_steering controls for execution scope, summary style, audience, brand terminology, and tag taxonomy. Scope is enforced; other controls guide model behavior but do not guarantee exact output.
    """

    audience: Optional[str] = None
    """Intended audience used as best-effort model guidance.

    Does not change the output schema.
    """

    brand_terms: Optional[List[str]] = None
    """Preferred brand or domain terms to use when supported by the source content.

    The combined length of all terms must be 240 characters or fewer.
    """

    scope: Optional[OutputSteeringScope] = None
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less
    than end_time. An end_time past the end of the media is clamped to it, and a
    window that starts at or after the end of the media is rejected. Results remain
    timestamped against the original media timeline.
    """

    summary_style: Optional[Literal["concise", "detailed", "editorial"]] = None
    """Best-effort style guidance for the generated title and description."""

    tag_taxonomy: Optional[SummaryTagTaxonomy] = None
    """Controlled vocabulary for tag generation.

    This steers tags and may be deterministically filtered after generation.
    Supports up to 50 values and 2000 serialized characters.
    """
