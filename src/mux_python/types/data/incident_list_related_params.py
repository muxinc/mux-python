# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["IncidentListRelatedParams"]


class IncidentListRelatedParams(TypedDict, total=False):
    limit: int
    """Number of items to include in the response"""

    order_by: Literal["negative_impact", "value", "views", "field"]
    """Value to order the results by"""

    order_direction: Literal["asc", "desc"]
    """Sort order."""

    page: int
    """Offset by this many pages, of the size of `limit`"""
