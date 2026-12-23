# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel
from .incident_breakdown import IncidentBreakdown
from .incident_notification import IncidentNotification
from .incident_notification_rule import IncidentNotificationRule

__all__ = ["Incident"]


class Incident(BaseModel):
    id: str

    affected_views: int

    affected_views_per_hour: int

    affected_views_per_hour_on_open: int

    breakdowns: List[IncidentBreakdown]

    description: str

    error_description: str

    impact: str

    incident_key: str

    measured_value: Optional[float] = None

    measured_value_on_close: Optional[float] = None

    measurement: str

    notification_rules: List[IncidentNotificationRule]

    notifications: List[IncidentNotification]

    resolved_at: Optional[str] = None

    sample_size: int

    sample_size_unit: str

    severity: str

    started_at: str

    status: str

    threshold: float
