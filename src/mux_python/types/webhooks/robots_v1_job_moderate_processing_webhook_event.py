# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_moderate_job import WebhookModerateJob

__all__ = ["RobotsV1JobModerateProcessingWebhookEvent"]


class RobotsV1JobModerateProcessingWebhookEvent(BaseWebhookEvent):
    data: WebhookModerateJob  # type: ignore
    """Version 1 job delivered in the Mux webhook event data field.

    The event type identifies its workflow and transition.
    """

    type: Literal["robots.v1.job.moderate.processing"]  # type: ignore
