# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_edit_captions_job import WebhookEditCaptionsJob

__all__ = ["RobotsV1JobEditCaptionsCancelledWebhookEvent"]


class RobotsV1JobEditCaptionsCancelledWebhookEvent(BaseWebhookEvent):
    data: WebhookEditCaptionsJob  # type: ignore
    """Version 1 job delivered in the Mux webhook event data field.

    The event type identifies its workflow and transition.
    """

    type: Literal["robots.v1.job.edit_captions.cancelled"]  # type: ignore
