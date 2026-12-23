# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_generate_contextual_text_job import WebhookGenerateContextualTextJob

__all__ = ["RobotsV1JobGenerateContextualTextProcessingWebhookEvent"]


class RobotsV1JobGenerateContextualTextProcessingWebhookEvent(BaseWebhookEvent):
    data: WebhookGenerateContextualTextJob  # type: ignore
    """Version 1 job delivered in the Mux webhook event data field.

    The event type identifies its workflow and transition.
    """

    type: Literal["robots.v1.job.generate_contextual_text.processing"]  # type: ignore
