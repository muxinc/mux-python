# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from ..._models import BaseModel
from ..shared.playback_policy import PlaybackPolicy

__all__ = ["PlaybackIdsRetrieveResponse", "Object"]


class Object(BaseModel):
    """Describes the Asset or LiveStream object associated with the playback ID."""

    id: str
    """The identifier of the object."""

    type: Literal["asset", "live_stream"]
    """Identifies the object type associated with the playback ID."""


class PlaybackIdsRetrieveResponse(BaseModel):
    id: str
    """The Playback ID used to retrieve the corresponding asset or the live stream ID"""

    object: Object
    """Describes the Asset or LiveStream object associated with the playback ID."""

    policy: PlaybackPolicy
    """
    - `public` playback IDs are accessible by constructing an HLS URL like
      `https://stream.mux.com/${PLAYBACK_ID}`

    - `signed` playback IDs should be used with tokens
      `https://stream.mux.com/${PLAYBACK_ID}?token={TOKEN}`. See
      [Secure video playback](https://docs.mux.com/guides/secure-video-playback) for
      details about creating tokens.

    - `drm` playback IDs are protected with DRM technologies.
      [See DRM documentation for more details](https://docs.mux.com/guides/protect-videos-with-drm).
    """
