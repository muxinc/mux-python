# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["WebhookCreateParams"]


class WebhookCreateParams(TypedDict, total=False):
    address: Required[str]
    """The URL where Mux should send webhook notifications.

    Must be unique among the environment's webhooks.
    """
