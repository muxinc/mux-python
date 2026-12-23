# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

from ...._types import SequenceNotStr
from ..output_steering_scope_param import OutputSteeringScopeParam

__all__ = ["GenerateContextualTextOutputSteeringParam"]


class GenerateContextualTextOutputSteeringParam(TypedDict, total=False):
    """Curated controls that apply to every generated artifact in every variant.

    Scope bounds execution; the other fields are best-effort writing guidance. To vary voice or audience between variants, use variant instructions.
    """

    audience: str
    """
    The intended reader, used as best-effort guidance for framing, vocabulary, and
    assumed context.
    """

    brand_terms: SequenceNotStr[str]
    """Preferred brand or domain terms to use when supported by the source content.

    The combined length of all terms must be 240 characters or fewer.
    """

    call_to_action: Literal["none", "soft", "direct"]
    """
    Best-effort guidance for whether and how the text should invite the reader to
    engage further.
    """

    scope: OutputSteeringScopeParam
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less
    than end_time. An end_time past the end of the media is clamped to it, and a
    window that starts at or after the end of the media is rejected. Results remain
    timestamped against the original media timeline.
    """

    voice: Literal["conversational", "editorial", "playful", "professional"]
    """Best-effort writing voice for every generated artifact in every variant.

    To give variants different voices, describe the voice in each variant's
    instructions instead.
    """
