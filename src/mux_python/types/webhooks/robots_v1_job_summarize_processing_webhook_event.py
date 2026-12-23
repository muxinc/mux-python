# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_summarize_job import WebhookSummarizeJob

__all__ = ["RobotsV1JobSummarizeProcessingWebhookEvent"]


class RobotsV1JobSummarizeProcessingWebhookEvent(BaseWebhookEvent):
    data: WebhookSummarizeJob  # type: ignore
    """Version 1 job delivered in the Mux webhook event data field.

    The event type identifies its workflow and transition.
    """

    type: Literal["robots.v1.job.summarize.processing"]  # type: ignore
