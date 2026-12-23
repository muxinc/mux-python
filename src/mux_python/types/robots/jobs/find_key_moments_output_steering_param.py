# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, TypedDict

from ...._types import SequenceNotStr
from ..output_steering_scope_param import OutputSteeringScopeParam
from ..output_steering_taxonomy_param import OutputSteeringTaxonomyParam

__all__ = ["FindKeyMomentsOutputSteeringParam"]


class FindKeyMomentsOutputSteeringParam(TypedDict, total=False):
    """
    Curated output_steering controls for execution scope, selection strategy, title style, audience, taxonomy, and rubric tie-breakers. Scope is enforced; other controls guide model behavior but do not guarantee exact output.
    """

    audience: str
    """Intended audience used as best-effort model guidance.

    Does not change the output schema.
    """

    brand_terms: SequenceNotStr[str]
    """Preferred brand or domain terms to use when supported by the source content.

    The combined length of all terms must be 240 characters or fewer.
    """

    rubric_priorities: List[Literal["clarity_in_isolation", "emotional_intensity", "novelty", "soundbite_quality"]]
    """Rubric dimensions to use as tie-breakers after applying selection strategy.

    Best-effort guidance only.
    """

    scope: OutputSteeringScopeParam
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less
    than end_time. An end_time past the end of the media is clamped to it, and a
    window that starts at or after the end of the media is rejected. Results remain
    timestamped against the original media timeline.
    """

    selection_strategy: Literal[
        "standalone_hooks", "educational_takeaways", "story_beats", "product_moments", "speaker_highlights"
    ]
    """Best-effort guidance for what qualifies as a strong standalone key moment."""

    title_style: Literal["descriptive", "punchy", "educational", "social"]
    """Best-effort title style guidance for generated moment titles."""

    topic_taxonomy: OutputSteeringTaxonomyParam
    """
    Controlled vocabulary used as best-effort guidance for generated labels and
    concepts.
    """
