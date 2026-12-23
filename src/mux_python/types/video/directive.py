# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["Directive"]


class Directive(BaseModel):
    """A Mux Robots directive to apply to the asset."""

    id: str
    """The Mux Robots directive identifier."""
