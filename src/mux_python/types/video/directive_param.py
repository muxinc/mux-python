# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["DirectiveParam"]


class DirectiveParam(TypedDict, total=False):
    """A Mux Robots directive to apply to the asset."""

    id: Required[str]
    """The Mux Robots directive identifier."""
