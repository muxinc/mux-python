# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .directive_links import DirectiveLinks

__all__ = ["DirectiveListResponse"]


class DirectiveListResponse(BaseModel):
    """Directive summary.

    Follow the self link to retrieve its configuration through its creation API version.
    """

    id: str
    """Opaque directive identifier (drv\\__...)."""

    api_links: DirectiveLinks = FieldInfo(alias="_links")

    automation: Optional["DirectiveAutomation"] = None
    """
    When enabled, automation starts this Directive for eligible new assets when they
    become ready. Enabling automation does not scan or backfill the existing asset
    library. Allow up to one minute for automation changes to take effect. Disabling
    automation preserves its conditions. Runs already started continue and use
    billable Robots units at the normal workflow rates. Manual starts and explicit
    asset attachments are independent of these conditions.
    """

    created_at: int
    """Creation Unix timestamp in seconds."""

    name: str
    """Human-readable directive name."""

    updated_at: int
    """Last update Unix timestamp in seconds."""


from .directive_automation import DirectiveAutomation
