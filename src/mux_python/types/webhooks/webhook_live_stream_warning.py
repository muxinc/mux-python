# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["WebhookLiveStreamWarning", "Warning"]


class Warning(BaseModel):
    message: Optional[str] = None
    """Human-readable detail for the warning."""

    type: Optional[str] = None
    """Short identifier for the warning, e.g.

    `custom_slate_unavailable`, `custom_slate_invalid`, `custom_slate_error`,
    `embedded_subtitles_unsupported`. New values may be added.
    """


class WebhookLiveStreamWarning(BaseModel):
    id: Optional[str] = None
    """Unique identifier for the Live Stream. Max 255 characters."""

    active_asset_id: Optional[str] = None
    """The Asset that is currently being created if there is an active broadcast."""

    passthrough: Optional[str] = None
    """Arbitrary user-supplied metadata set for the asset. Max 255 characters."""

    status: Optional[Literal["active", "idle", "disabled"]] = None
    """`idle` indicates that there is no active broadcast.

    `active` indicates that there is an active broadcast and `disabled` status
    indicates that no future RTMP streams can be published.
    """

    stream_key: Optional[str] = None
    """Unique key used for streaming to a Mux RTMP endpoint.

    This should be considered as sensitive as credentials, anyone with this stream
    key can begin streaming. Max 64 characters.
    """

    warning: Optional[Warning] = None
