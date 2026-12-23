# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

from ..output_steering_scope_param import OutputSteeringScopeParam

__all__ = ["AskQuestionsOutputSteeringParam"]


class AskQuestionsOutputSteeringParam(TypedDict, total=False):
    """
    Curated controls that optionally restrict question answering to an asset time range.
    """

    scope: OutputSteeringScopeParam
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less
    than end_time. An end_time past the end of the media is clamped to it, and a
    window that starts at or after the end of the media is rejected. Results remain
    timestamped against the original media timeline.
    """
