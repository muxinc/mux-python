# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["AssetShots", "Errors"]


class Errors(BaseModel):
    """An object describing any errors encountered during the shot detection process.

    This field is only present when `status` is `errored`.
    """

    messages: Optional[List[str]] = None
    """A list of error messages describing the errors that occurred in more detail"""

    type: Optional[str] = None
    """The type of error that occurred"""


class AssetShots(BaseModel):
    """The results of generating shots on the video"""

    created_at: str
    """
    Time the shot detection process was created, defined as a Unix timestamp
    (seconds since epoch).
    """

    status: Literal["pending", "completed", "errored", "skipped", "deleted"]
    """The status of the shot detection process"""

    errors: Optional[Errors] = None
    """An object describing any errors encountered during the shot detection process.

    This field is only present when `status` is `errored`.
    """

    shots_manifest_url: Optional[str] = None
    """
    A URL to a JSON manifest describing the shot changes detected in the video along
    with shot preview images for each shot. This field is only present when `status`
    is `completed`.
    """
