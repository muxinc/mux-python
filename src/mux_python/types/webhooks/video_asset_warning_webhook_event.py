# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_asset_warning import WebhookAssetWarning

__all__ = ["VideoAssetWarningWebhookEvent"]


class VideoAssetWarningWebhookEvent(BaseWebhookEvent):
    data: WebhookAssetWarning  # type: ignore

    type: Literal["video.asset.warning"]  # type: ignore
