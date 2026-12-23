# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_asset_track import WebhookAssetTrack

__all__ = ["VideoAssetTrackSkippedWebhookEvent"]


class VideoAssetTrackSkippedWebhookEvent(BaseWebhookEvent):
    data: WebhookAssetTrack  # type: ignore

    type: Literal["video.asset.track.skipped"]  # type: ignore
