# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

from .asset_metadata_param import AssetMetadataParam

__all__ = ["AssetUpdateParams"]


class AssetUpdateParams(TypedDict, total=False):
    meta: AssetMetadataParam
    """Customer provided metadata about this asset.

    Note: This metadata may be publicly available via the video player. Do not
    include PII or sensitive information.
    """

    passthrough: str
    """You can set this field to anything you want.

    It will be included in the asset details and related webhooks. If you're looking
    for more structured metadata, such as `title` or `external_id` , you can use the
    `meta` object instead. **Max: 255 characters**. In order to clear this value,
    the field should be included with an empty string value.
    """

    thumbnail_time: float
    """
    The media time within the asset used when a thumbnail without an explicit time
    is requested.
    """
