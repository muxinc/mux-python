# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["DirectiveStringPredicateParam"]


class DirectiveStringPredicateParam(TypedDict, total=False):
    """Compares a text, ingest type, resolution tier or aspect ratio asset field.

    Unsupported field and operator combinations are rejected with 422.
    """

    field: Required[str]
    """
    Text asset field: meta.title, meta.creator_id, meta.external_id, passthrough,
    ingest_type, resolution_tier or aspect_ratio.
    """

    operator: Required[str]
    """One of equals, not_equals, contains, in, not_in.

    contains applies to the text fields only. in and not_in take a list of 1–50
    values; every other operator takes a single value. Missing or inapplicable asset
    fields, including unknown frame rate, fail every comparison, including
    not_equals and not_in.
    """

    value: Required[Union[str, SequenceNotStr[str]]]
    """String, or a list of them for in and not_in.

    Text fields compare literal, case-sensitive strings of 1–1024 characters with
    whitespace preserved and no Unicode normalization. ingest_type takes
    on_demand_url, on_demand_direct_upload, on_demand_clip. resolution_tier takes
    720p, 1080p, 1440p, 2160p, audio-only. aspect_ratio takes a positive integer
    width:height, each component at most 4294967295, normalized by greatest common
    divisor (32:18 becomes 16:9).
    """
