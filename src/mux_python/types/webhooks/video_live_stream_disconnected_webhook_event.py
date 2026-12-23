# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_live_stream import WebhookLiveStream

__all__ = ["VideoLiveStreamDisconnectedWebhookEvent"]


class VideoLiveStreamDisconnectedWebhookEvent(BaseWebhookEvent):
    data: WebhookLiveStream  # type: ignore

    type: Literal["video.live_stream.disconnected"]  # type: ignore
