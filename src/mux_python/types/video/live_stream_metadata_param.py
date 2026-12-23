# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["LiveStreamMetadataParam"]


class LiveStreamMetadataParam(TypedDict, total=False):
    """Customer provided metadata about this live stream.

    Note: This metadata may be publicly available via the video player. Do not include PII or sensitive information.
    """

    title: str
    """The live stream title. Max 512 code points."""
