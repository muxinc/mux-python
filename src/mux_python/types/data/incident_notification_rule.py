# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .notification_rule import NotificationRule

__all__ = ["IncidentNotificationRule"]


class IncidentNotificationRule(BaseModel):
    id: str

    action: str

    property_id: str

    rules: List[NotificationRule]

    status: str
