# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["AssetUpdateTrackParams"]


class AssetUpdateTrackParams(TypedDict, total=False):
    closed_captions: bool
    """Indicates the track provides Subtitles for the Deaf or Hard-of-hearing (SDH)."""

    language_code: str
    """The language code of this track.

    The value must be a valid BCP 47 specification compliant value. For example, en
    for English or en-US for the US version of English.
    """

    name: str
    """The name of the track containing a human-readable description.

    This value must be unique within each group of `text` or `audio` track types.
    The HLS manifest will associate the `text` or `audio` track with this value. For
    example, set the value to "English" for subtitles text track with
    `language_code` as en-US. If this parameter is not included, Mux will
    auto-populate a value based on the `language_code` value.
    """

    passthrough: str
    """
    Arbitrary user-supplied metadata set for the track either when creating the
    asset or track.
    """
