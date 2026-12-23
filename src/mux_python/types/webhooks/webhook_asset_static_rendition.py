# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["WebhookAssetStaticRendition", "Error"]


class Error(BaseModel):
    """Object that describes any errors that happened when processing this asset."""

    messages: Optional[List[str]] = None
    """Error messages with more details."""

    type: Optional[str] = None
    """The type of error that occurred for this asset."""


class WebhookAssetStaticRendition(BaseModel):
    id: Optional[str] = None
    """The ID of this static rendition, used in managing this static rendition.

    Only present for static renditions created with the Static Renditions API. Not
    set for renditions created with the deprecated `mp4_support` option.
    """

    asset_id: Optional[str] = None
    """Unique identifier for the Asset. Max 255 characters."""

    bitrate: Optional[int] = None
    """The bitrate in bits per second"""

    error: Optional[Error] = None
    """Object that describes any errors that happened when processing this asset."""

    ext: Optional[Literal["mp4", "m4a"]] = None
    """Extension of the static rendition file"""

    filesize: Optional[int] = None
    """The file size in bytes"""

    height: Optional[int] = None
    """The height of the static rendition's file in pixels"""

    name: Optional[
        Literal[
            "low.mp4",
            "medium.mp4",
            "high.mp4",
            "highest.mp4",
            "audio.m4a",
            "capped-1080p.mp4",
            "2160p.mp4",
            "1440p.mp4",
            "1080p.mp4",
            "720p.mp4",
            "540p.mp4",
            "480p.mp4",
            "360p.mp4",
            "270p.mp4",
        ]
    ] = None
    """Name of the static rendition file"""

    passthrough: Optional[str] = None
    """Arbitrary user-supplied metadata set for the static rendition.

    Max 255 characters.
    """

    resolution: Optional[
        Literal["highest", "audio-only", "2160p", "1440p", "1080p", "720p", "540p", "480p", "360p", "270p"]
    ] = None
    """Indicates the resolution of this specific MP4 version of this asset.

    Only present for static renditions created with the Static Renditions API. Not
    set for renditions created with the deprecated `mp4_support` option.
    """

    resolution_tier: Optional[Literal["2160p", "1440p", "1080p", "720p", "audio-only"]] = None
    """Indicates the resolution tier of this specific MP4 version of this asset.

    Only present for static renditions created with the Static Renditions API. Not
    set for renditions created with the deprecated `mp4_support` option.
    """

    status: Optional[Literal["ready", "preparing", "skipped", "errored", "deleted"]] = None
    """Indicates the status of this specific MP4 version of this asset.

    Only present for static renditions created with the Static Renditions API. Not
    set for renditions created with the deprecated `mp4_support` option. For
    `mp4_support` renditions, see the top-level `static_renditions.status` field on
    the asset instead.

    - `ready` indicates the MP4 has been generated and is ready for download
    - `preparing` indicates the asset has not been ingested or the static rendition
      is still being generated after an asset is ready
    - `skipped` indicates the static rendition will not be generated because the
      requested resolution conflicts with the asset attributes after the asset has
      been ingested
    - `errored` indicates the static rendition cannot be generated. For example, an
      asset could not be ingested
    """

    type: Optional[Literal["standard", "advanced"]] = None
    """Indicates the static rendition type of this specific MP4 version of this asset.

    Only present for static renditions created with the Static Renditions API. Not
    set for renditions created with the deprecated `mp4_support` option.
    """

    width: Optional[int] = None
    """The width of the static rendition's file in pixels"""
