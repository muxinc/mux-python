# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_find_best_thumbnails_job import WebhookFindBestThumbnailsJob

__all__ = ["RobotsV1JobFindBestThumbnailsProcessingWebhookEvent"]


class RobotsV1JobFindBestThumbnailsProcessingWebhookEvent(BaseWebhookEvent):
    data: WebhookFindBestThumbnailsJob  # type: ignore
    """Version 1 job delivered in the Mux webhook event data field.

    The event type identifies its workflow and transition.
    """

    type: Literal["robots.v1.job.find_best_thumbnails.processing"]  # type: ignore
