# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel
from .signing_key import SigningKey

__all__ = ["SigningKeyResponse"]


class SigningKeyResponse(BaseModel):
    data: SigningKey
