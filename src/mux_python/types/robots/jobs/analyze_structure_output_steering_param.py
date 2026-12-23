# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

from ...._types import SequenceNotStr
from ..output_steering_scope_param import OutputSteeringScopeParam
from ..output_steering_taxonomy_param import OutputSteeringTaxonomyParam

__all__ = ["AnalyzeStructureOutputSteeringParam"]


class AnalyzeStructureOutputSteeringParam(TypedDict, total=False):
    """
    Curated controls that restrict Analyze Structure execution or guide its generated metadata without exposing raw prompt editing. The scope start is inclusive, the end is exclusive, and returned timestamps remain absolute.
    """

    audience: str
    """
    Intended audience used as best-effort guidance without changing the output
    schema.
    """

    brand_terms: SequenceNotStr[str]
    """Preferred brand or domain terms to use when supported by the source content.

    The combined length of all terms must be 240 characters or fewer.
    """

    granularity: Literal["coarse", "balanced", "fine"]
    """Best-effort guidance that moves scene and chapter density together."""

    scope: OutputSteeringScopeParam
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less
    than end_time. An end_time past the end of the media is clamped to it, and a
    window that starts at or after the end of the media is rejected. Results remain
    timestamped against the original media timeline.
    """

    topic_taxonomy: OutputSteeringTaxonomyParam
    """
    Controlled vocabulary used as best-effort guidance for generated labels and
    concepts.
    """
