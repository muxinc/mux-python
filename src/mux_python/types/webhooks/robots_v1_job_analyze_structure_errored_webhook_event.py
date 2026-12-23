# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_analyze_structure_job import WebhookAnalyzeStructureJob

__all__ = ["RobotsV1JobAnalyzeStructureErroredWebhookEvent"]


class RobotsV1JobAnalyzeStructureErroredWebhookEvent(BaseWebhookEvent):
    data: WebhookAnalyzeStructureJob  # type: ignore
    """Version 1 job delivered in the Mux webhook event data field.

    The event type identifies its workflow and transition.
    """

    type: Literal["robots.v1.job.analyze_structure.errored"]  # type: ignore
