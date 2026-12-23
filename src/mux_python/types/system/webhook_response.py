# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .webhook import Webhook
from ..._models import BaseModel

__all__ = ["WebhookResponse"]


class WebhookResponse(BaseModel):
    data: Optional[Webhook] = None
