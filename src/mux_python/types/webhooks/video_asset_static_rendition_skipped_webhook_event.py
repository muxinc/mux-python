# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_asset_static_rendition import WebhookAssetStaticRendition

__all__ = ["VideoAssetStaticRenditionSkippedWebhookEvent"]


class VideoAssetStaticRenditionSkippedWebhookEvent(BaseWebhookEvent):
    data: WebhookAssetStaticRendition  # type: ignore

    type: Literal["video.asset.static_rendition.skipped"]  # type: ignore
