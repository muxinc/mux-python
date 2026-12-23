# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from typing_extensions import Annotated, TypeAlias

from pydantic import Field as FieldInfo

from ..._utils import PropertyInfo
from ..._models import BaseModel
from .directive_links import DirectiveLinks
from .directive_binding import DirectiveBinding
from .directive_subject import DirectiveSubject
from .directive_shots_resource import DirectiveShotsResource
from .directive_track_resource import DirectiveTrackResource

__all__ = ["Directive", "Resource"]

Resource: TypeAlias = Annotated[
    Union[DirectiveTrackResource, DirectiveShotsResource], PropertyInfo(discriminator="type")
]


class Directive(BaseModel):
    id: str
    """Opaque directive identifier (drv\\__...)."""

    api_links: DirectiveLinks = FieldInfo(alias="_links")

    automation: "DirectiveAutomation"
    """
    When enabled, automation starts this Directive for eligible new assets when they
    become ready. Enabling automation does not scan or backfill the existing asset
    library. Allow up to one minute for automation changes to take effect. Disabling
    automation preserves its conditions. Runs already started continue and use
    billable Robots units at the normal workflow rates. Manual starts and explicit
    asset attachments are independent of these conditions.
    """

    bindings: List[DirectiveBinding]

    created_at: int
    """Creation Unix timestamp in seconds."""

    name: str
    """Human-readable directive name."""

    resources: List[Resource]

    subject: DirectiveSubject
    """Mux asset lifecycle subject. Live streams are not supported."""

    updated_at: int
    """Last update Unix timestamp in seconds."""


from .directive_automation import DirectiveAutomation
