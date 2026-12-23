# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["DirectiveSubjectParam"]


class DirectiveSubjectParam(TypedDict, total=False):
    """Mux asset lifecycle subject. Live streams are not supported."""

    type: Required[Literal["video.asset"]]
