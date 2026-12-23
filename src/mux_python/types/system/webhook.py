# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from ..._models import BaseModel

__all__ = ["Webhook"]


class Webhook(BaseModel):
    id: str
    """Unique identifier for the webhook."""

    address: str
    """The URL where Mux sends webhook notifications."""

    created_at: datetime
    """Time at which the webhook was created, as an ISO 8601 UTC datetime."""

    enabled: bool
    """Whether Mux attempts to deliver notifications to this webhook."""

    signing_secret: Optional[str] = None
    """Secret used to verify that webhook payloads were sent by Mux.

    **Note that this value is only returned once when creating a webhook.**
    """
