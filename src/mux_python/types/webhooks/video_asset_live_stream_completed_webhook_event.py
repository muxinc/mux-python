# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .webhook_asset import WebhookAsset
from .base_webhook_event import BaseWebhookEvent

__all__ = ["VideoAssetLiveStreamCompletedWebhookEvent"]


class VideoAssetLiveStreamCompletedWebhookEvent(BaseWebhookEvent):
    data: WebhookAsset  # type: ignore

    type: Literal["video.asset.live_stream_completed"]  # type: ignore
