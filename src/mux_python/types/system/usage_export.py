# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

import datetime
from typing import Optional

from ..._models import BaseModel

__all__ = ["UsageExport"]


class UsageExport(BaseModel):
    date: datetime.date
    """The calendar date this CSV covers, in `YYYY-MM-DD` format."""

    download_url: str
    """A pre-signed URL to download the CSV. Valid until `download_url_expires_at`."""

    download_url_expires_at: int
    """Unix timestamp (seconds since epoch) at which `download_url` expires."""

    file_size: Optional[int] = None
    """Uncompressed size of the CSV file in bytes.

    May be `null` if the size is unavailable.
    """
