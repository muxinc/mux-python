# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["SlimlineAsset", "_Links", "_LinksSelf", "Meta"]


class _LinksSelf(BaseModel):
    href: str
    """URL to the Mux asset resource."""


class _Links(BaseModel):
    """Hypermedia links for the asset."""

    self: _LinksSelf


class Meta(BaseModel):
    """Mux asset metadata, if available."""

    creator_id: Optional[str] = None
    """Creator identifier from Mux metadata."""

    external_id: Optional[str] = None
    """External identifier from Mux metadata."""

    title: Optional[str] = None
    """Asset title from Mux metadata."""


class SlimlineAsset(BaseModel):
    id: str
    """Mux asset ID."""

    api_links: _Links = FieldInfo(alias="_links")
    """Hypermedia links for the asset."""

    meta: Optional[Meta] = None
    """Mux asset metadata, if available."""

    passthrough: Optional[str] = None
    """Passthrough string from the Mux asset."""
