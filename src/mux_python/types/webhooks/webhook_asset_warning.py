# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["WebhookAssetWarning", "Warning"]


class Warning(BaseModel):
    message: Optional[str] = None
    """Human-readable detail for the warning."""

    type: Optional[str] = None
    """Short identifier for the warning, e.g.

    `custom_slate_unavailable`, `custom_slate_invalid`, `custom_slate_error`,
    `embedded_subtitles_unsupported`. New values may be added.
    """


class WebhookAssetWarning(BaseModel):
    id: Optional[str] = None
    """Unique identifier for the Asset. Max 255 characters."""

    live_stream_id: Optional[str] = None
    """Unique identifier for the live stream.

    This is an optional parameter added when the asset is created from a live
    stream.
    """

    passthrough: Optional[str] = None
    """You can set this field to anything you want.

    It will be included in the asset details and related webhooks. If you're looking
    for more structured metadata, such as `title` or `external_id` , you can use the
    `meta` object instead. **Max: 255 characters**.
    """

    source_asset_id: Optional[str] = None
    """Asset Identifier of the video used as the source for creating the clip."""

    status: Optional[Literal["preparing", "ready", "errored"]] = None
    """The status of the asset."""

    upload_id: Optional[str] = None
    """Unique identifier for the Direct Upload.

    This is an optional parameter added when the asset is created from a direct
    upload.
    """

    warning: Optional[Warning] = None
