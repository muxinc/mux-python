# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_translate_audio_job import WebhookTranslateAudioJob

__all__ = ["RobotsV1JobTranslateAudioProcessingWebhookEvent"]


class RobotsV1JobTranslateAudioProcessingWebhookEvent(BaseWebhookEvent):
    data: WebhookTranslateAudioJob  # type: ignore
    """Version 1 job delivered in the Mux webhook event data field.

    The event type identifies its workflow and transition.
    """

    type: Literal["robots.v1.job.translate_audio.processing"]  # type: ignore
