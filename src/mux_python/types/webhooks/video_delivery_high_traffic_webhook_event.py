# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_video_delivery_high_traffic import WebhookVideoDeliveryHighTraffic

__all__ = ["VideoDeliveryHighTrafficWebhookEvent"]


class VideoDeliveryHighTrafficWebhookEvent(BaseWebhookEvent):
    data: WebhookVideoDeliveryHighTraffic  # type: ignore

    type: Literal["video.delivery.high_traffic"]  # type: ignore
