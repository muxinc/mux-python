# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime

from ..._models import BaseModel

__all__ = ["BaseWebhookEvent", "Attempt", "Environment", "Object"]


class Attempt(BaseModel):
    id: Optional[str] = None
    """Unique identifier for the webhook attempt"""

    address: Optional[str] = None
    """URL address for the webhook attempt"""

    created_at: Optional[datetime] = None
    """Time the webhook request was attempted"""

    max_attempts: Optional[int] = None
    """Max attempts number for the webhook attempt"""

    response_body: Optional[str] = None
    """HTTP response body for the webhook attempt"""

    response_headers: Optional[Dict[str, str]] = None
    """HTTP response headers for the webhook attempt"""

    response_status_code: Optional[int] = None
    """HTTP response status code for the webhook attempt"""

    webhook_id: Optional[str] = None
    """Unique identifier for the webhook"""


class Environment(BaseModel):
    id: str
    """Unique identifier for the environment"""

    name: str
    """Name for the environment"""


class Object(BaseModel):
    id: str

    type: str


class BaseWebhookEvent(BaseModel):
    id: str
    """Unique identifier for the event"""

    attempts: List[Attempt]
    """Attempts for sending out the webhook event"""

    created_at: datetime
    """Time the event was created"""

    data: Dict[str, object]
    """The event's payload; its shape depends on the event type."""

    environment: Environment

    object: Object

    type: str
    """Type for the webhook event"""
