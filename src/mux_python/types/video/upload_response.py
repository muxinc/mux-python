# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .upload import Upload
from ..._models import BaseModel

__all__ = ["UploadResponse"]


class UploadResponse(BaseModel):
    data: Upload
