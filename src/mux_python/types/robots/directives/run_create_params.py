# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["RunCreateParams"]


class RunCreateParams(TypedDict, total=False):
    asset_id: Required[str]
    """
    The bare Mux asset ID to run the directive against, as returned by the Mux Video
    API.
    """
