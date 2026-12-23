# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_simulcast_target import WebhookSimulcastTarget

__all__ = ["VideoLiveStreamSimulcastTargetStartingWebhookEvent"]


class VideoLiveStreamSimulcastTargetStartingWebhookEvent(BaseWebhookEvent):
    data: WebhookSimulcastTarget  # type: ignore

    type: Literal["video.live_stream.simulcast_target.starting"]  # type: ignore
