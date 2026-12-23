# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["EditCaptionsSpeakerReplacementParam"]


class EditCaptionsSpeakerReplacementParam(TypedDict, total=False):
    find: Required[str]
    """Existing speaker label without the surrounding square brackets.

    Must match the label in the track exactly, including case.
    """

    replace: Required[str]
    """New speaker label without the surrounding square brackets."""
