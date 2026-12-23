# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel
from .directive_self_link import DirectiveSelfLink

__all__ = ["DirectiveLinks"]


class DirectiveLinks(BaseModel):
    self: DirectiveSelfLink
