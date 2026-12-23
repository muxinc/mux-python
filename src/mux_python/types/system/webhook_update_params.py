# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["WebhookUpdateParams"]


class WebhookUpdateParams(TypedDict, total=False):
    address: str
    """The URL where Mux should send webhook notifications.

    Must be unique among the environment's webhooks.
    """

    enabled: bool
    """Whether Mux attempts to deliver notifications to this webhook."""
