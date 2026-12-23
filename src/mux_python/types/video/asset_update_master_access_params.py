# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["AssetUpdateMasterAccessParams"]


class AssetUpdateMasterAccessParams(TypedDict, total=False):
    master_access: Required[Literal["temporary", "none"]]
    """Add or remove access to the master version of the video."""
