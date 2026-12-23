# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from ..._models import BaseModel

__all__ = ["Annotation"]


class Annotation(BaseModel):
    id: str
    """Unique identifier for the annotation"""

    date: datetime
    """Datetime when the annotation applies"""

    note: str
    """The annotation note content"""

    sub_property_id: Optional[str] = None
    """Customer-defined sub-property identifier"""
