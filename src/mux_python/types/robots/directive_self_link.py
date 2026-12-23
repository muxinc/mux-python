# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["DirectiveSelfLink"]


class DirectiveSelfLink(BaseModel):
    href: str
    """URL to the directive in its creation API version."""
