# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_find_key_moments_job import WebhookFindKeyMomentsJob

__all__ = ["RobotsV1JobFindKeyMomentsProcessingWebhookEvent"]


class RobotsV1JobFindKeyMomentsProcessingWebhookEvent(BaseWebhookEvent):
    data: WebhookFindKeyMomentsJob  # type: ignore
    """Version 1 job delivered in the Mux webhook event data field.

    The event type identifies its workflow and transition.
    """

    type: Literal["robots.v1.job.find_key_moments.processing"]  # type: ignore
