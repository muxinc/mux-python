# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_asset_static_rendition import WebhookAssetStaticRendition

__all__ = ["VideoAssetStaticRenditionCreatedWebhookEvent"]


class VideoAssetStaticRenditionCreatedWebhookEvent(BaseWebhookEvent):
    data: WebhookAssetStaticRendition  # type: ignore

    type: Literal["video.asset.static_rendition.created"]  # type: ignore
