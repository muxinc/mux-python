# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["IncidentNotification"]


class IncidentNotification(BaseModel):
    id: int

    attempted_at: str

    queued_at: str
