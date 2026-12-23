# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .asset_options import AssetOptions

__all__ = ["Upload", "Error"]


class Error(BaseModel):
    """Only set if an error occurred during asset creation."""

    message: Optional[str] = None
    """Human readable error message"""

    type: Optional[str] = None
    """Label for the specific error"""


class Upload(BaseModel):
    id: str
    """Unique identifier for the Direct Upload."""

    cors_origin: str
    """
    If the upload URL will be used in a browser, you must specify the origin in
    order for the signed URL to have the correct CORS headers.
    """

    status: Literal["waiting", "asset_created", "errored", "cancelled", "timed_out"]

    timeout: int
    """Max time in seconds for the signed upload URL to be valid.

    If a successful upload has not occurred before the timeout limit, the direct
    upload is marked `timed_out`
    """

    asset_id: Optional[str] = None
    """Only set once the upload is in the `asset_created` state."""

    error: Optional[Error] = None
    """Only set if an error occurred during asset creation."""

    new_asset_settings: Optional[AssetOptions] = None

    test: Optional[bool] = None
    """
    Indicates if this is a test Direct Upload, in which case the Asset that gets
    created will be a `test` Asset.
    """

    url: Optional[str] = None
    """The URL to upload the associated source media to."""
