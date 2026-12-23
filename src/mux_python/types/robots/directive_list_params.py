# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["DirectiveListParams"]


class DirectiveListParams(TypedDict, total=False):
    limit: int
    """Maximum number of results to return (default 25, max 100)."""

    page: int
    """Page number, 1-indexed (default 1)."""
