# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["ErrorsResponse", "Data"]


class Data(BaseModel):
    id: int
    """A unique identifier for this error."""

    code: Optional[int] = None
    """The error code"""

    count: int
    """The total number of views that experienced this error."""

    description: Optional[str] = None
    """Description of the error."""

    last_seen: str
    """The last time this error was seen (ISO 8601 timestamp)."""

    message: Optional[str] = None
    """The error message."""

    notes: Optional[str] = None
    """Notes that are attached to this error."""

    percentage: float
    """The percentage of views that experienced this error."""

    player_error_code: Optional[str] = None
    """The string version of the error code"""


class ErrorsResponse(BaseModel):
    data: List[Data]

    timeframe: List[int]

    total_row_count: Optional[int] = None
