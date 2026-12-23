# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_live_stream_warning import WebhookLiveStreamWarning

__all__ = ["VideoLiveStreamWarningWebhookEvent"]


class VideoLiveStreamWarningWebhookEvent(BaseWebhookEvent):
    data: WebhookLiveStreamWarning  # type: ignore

    type: Literal["video.live_stream.warning"]  # type: ignore
