# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["DirectiveSubject"]


class DirectiveSubject(BaseModel):
    """Mux asset lifecycle subject. Live streams are not supported."""

    type: Literal["video.asset"]
