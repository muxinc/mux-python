# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["UsageExportsMeta"]


class UsageExportsMeta(BaseModel):
    limit: int
    """Maximum number of items per page."""

    page: int
    """Current page number (1-based)."""

    pages: int
    """Total number of pages."""

    total: int
    """Total number of available export files matching the query."""
