# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_directive_run import WebhookDirectiveRun

__all__ = ["RobotsV1DirectiveRunCreatedWebhookEvent"]


class RobotsV1DirectiveRunCreatedWebhookEvent(BaseWebhookEvent):
    data: WebhookDirectiveRun  # type: ignore
    """Version 1 directive run delivered in the Mux webhook event data field."""

    type: Literal["robots.v1.directive_run.created"]  # type: ignore
