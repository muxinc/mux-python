# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["CreateStaticRenditionRequestParam"]


class CreateStaticRenditionRequestParam(TypedDict, total=False):
    resolution: Required[
        Literal["highest", "audio-only", "2160p", "1440p", "1080p", "720p", "540p", "480p", "360p", "270p"]
    ]

    passthrough: str
    """Arbitrary user-supplied metadata set for the static rendition.

    Max 255 characters.
    """
