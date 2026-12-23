# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .base_webhook_event import BaseWebhookEvent

__all__ = [
    "VideoAssetShotsDeletedWebhookEvent",
    "VideoAssetShotsDeletedWebhookEventData",
    "VideoAssetShotsDeletedWebhookEventDataErrors",
]


class VideoAssetShotsDeletedWebhookEventDataErrors(BaseModel):
    """An object describing any errors encountered during the shot detection process.

    This field is only present when `status` is `errored`.
    """

    messages: Optional[List[str]] = None
    """A list of error messages describing the errors that occurred in more detail"""

    type: Optional[str] = None
    """The type of error that occurred"""


class VideoAssetShotsDeletedWebhookEventData(BaseModel):
    """The results of generating shots on the video"""

    created_at: int

    status: Literal["pending", "completed", "errored", "skipped", "deleted"]
    """The status of the shot detection process"""

    asset_id: Optional[str] = None
    """Unique identifier for the Asset. Max 255 characters."""

    errors: Optional[VideoAssetShotsDeletedWebhookEventDataErrors] = None
    """An object describing any errors encountered during the shot detection process.

    This field is only present when `status` is `errored`.
    """

    shots_manifest_url: Optional[str] = None
    """
    A URL to a JSON manifest describing the shot changes detected in the video along
    with shot preview images for each shot. This field is only present when `status`
    is `completed`.
    """


class VideoAssetShotsDeletedWebhookEvent(BaseWebhookEvent):
    data: VideoAssetShotsDeletedWebhookEventData  # type: ignore
    """The results of generating shots on the video"""

    type: Literal["video.asset.shots.deleted"]  # type: ignore
