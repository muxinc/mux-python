# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_generate_engagement_insights_job import WebhookGenerateEngagementInsightsJob

__all__ = ["RobotsV1JobGenerateEngagementInsightsCompletedWebhookEvent"]


class RobotsV1JobGenerateEngagementInsightsCompletedWebhookEvent(BaseWebhookEvent):
    data: WebhookGenerateEngagementInsightsJob  # type: ignore
    """Version 1 job delivered in the Mux webhook event data field.

    The event type identifies its workflow and transition.
    """

    type: Literal["robots.v1.job.generate_engagement_insights.completed"]  # type: ignore
