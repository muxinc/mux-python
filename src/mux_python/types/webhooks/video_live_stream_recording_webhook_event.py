# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_live_stream import WebhookLiveStream

__all__ = ["VideoLiveStreamRecordingWebhookEvent"]


class VideoLiveStreamRecordingWebhookEvent(BaseWebhookEvent):
    data: WebhookLiveStream  # type: ignore

    type: Literal["video.live_stream.recording"]  # type: ignore
