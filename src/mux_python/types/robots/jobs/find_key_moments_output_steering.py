# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ...._models import BaseModel
from ..output_steering_scope import OutputSteeringScope
from ..output_steering_taxonomy import OutputSteeringTaxonomy

__all__ = ["FindKeyMomentsOutputSteering"]


class FindKeyMomentsOutputSteering(BaseModel):
    """
    Curated output_steering controls for execution scope, selection strategy, title style, audience, taxonomy, and rubric tie-breakers. Scope is enforced; other controls guide model behavior but do not guarantee exact output.
    """

    audience: Optional[str] = None
    """Intended audience used as best-effort model guidance.

    Does not change the output schema.
    """

    brand_terms: Optional[List[str]] = None
    """Preferred brand or domain terms to use when supported by the source content.

    The combined length of all terms must be 240 characters or fewer.
    """

    rubric_priorities: Optional[
        List[Literal["clarity_in_isolation", "emotional_intensity", "novelty", "soundbite_quality"]]
    ] = None
    """Rubric dimensions to use as tie-breakers after applying selection strategy.

    Best-effort guidance only.
    """

    scope: Optional[OutputSteeringScope] = None
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less
    than end_time. An end_time past the end of the media is clamped to it, and a
    window that starts at or after the end of the media is rejected. Results remain
    timestamped against the original media timeline.
    """

    selection_strategy: Optional[
        Literal["standalone_hooks", "educational_takeaways", "story_beats", "product_moments", "speaker_highlights"]
    ] = None
    """Best-effort guidance for what qualifies as a strong standalone key moment."""

    title_style: Optional[Literal["descriptive", "punchy", "educational", "social"]] = None
    """Best-effort title style guidance for generated moment titles."""

    topic_taxonomy: Optional[OutputSteeringTaxonomy] = None
    """
    Controlled vocabulary used as best-effort guidance for generated labels and
    concepts.
    """
