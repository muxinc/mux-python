# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["AnnotationCreateParams"]


class AnnotationCreateParams(TypedDict, total=False):
    date: Required[int]
    """Datetime when the annotation applies (Unix timestamp)"""

    note: Required[str]
    """The annotation note content"""

    sub_property_id: str
    """Customer-defined sub-property identifier"""
