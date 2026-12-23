# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo
from .asset_options_param import AssetOptionsParam

__all__ = ["UploadCreateParams"]


class UploadCreateParams(TypedDict, total=False):
    cors_origin: Required[str]
    """
    If the upload URL will be used in a browser, you must specify the origin in
    order for the signed URL to have the correct CORS headers.
    """

    new_asset_settings: AssetOptionsParam

    test: bool
    """
    Indicates if this is a test Direct Upload, in which case the Asset that gets
    created will be a `test` Asset.
    """

    url_timeout: Annotated[int, PropertyInfo(alias="timeout")]
    """Max time in seconds for the signed upload URL to be valid.

    If a successful upload has not occurred before the timeout limit, the direct
    upload is marked `timed_out`
    """
