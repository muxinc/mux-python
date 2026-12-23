# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

from ...._types import SequenceNotStr
from .summary_tag_taxonomy_param import SummaryTagTaxonomyParam
from ..output_steering_scope_param import OutputSteeringScopeParam

__all__ = ["SummarizeOutputSteeringParam"]


class SummarizeOutputSteeringParam(TypedDict, total=False):
    """
    Curated output_steering controls for execution scope, summary style, audience, brand terminology, and tag taxonomy. Scope is enforced; other controls guide model behavior but do not guarantee exact output.
    """

    audience: str
    """Intended audience used as best-effort model guidance.

    Does not change the output schema.
    """

    brand_terms: SequenceNotStr[str]
    """Preferred brand or domain terms to use when supported by the source content.

    The combined length of all terms must be 240 characters or fewer.
    """

    scope: OutputSteeringScopeParam
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less
    than end_time. An end_time past the end of the media is clamped to it, and a
    window that starts at or after the end of the media is rejected. Results remain
    timestamped against the original media timeline.
    """

    summary_style: Literal["concise", "detailed", "editorial"]
    """Best-effort style guidance for the generated title and description."""

    tag_taxonomy: SummaryTagTaxonomyParam
    """Controlled vocabulary for tag generation.

    This steers tags and may be deterministically filtered after generation.
    Supports up to 50 values and 2000 serialized characters.
    """
