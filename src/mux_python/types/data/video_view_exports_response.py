# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import date

from ..._models import BaseModel

__all__ = ["VideoViewExportsResponse", "Data", "DataFile"]


class DataFile(BaseModel):
    path: str

    type: str

    version: int


class Data(BaseModel):
    export_date: date

    files: List[DataFile]


class VideoViewExportsResponse(BaseModel):
    data: List[Data]

    timeframe: List[int]

    total_row_count: Optional[int] = None
