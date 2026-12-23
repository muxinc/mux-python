# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["SigningKey"]


class SigningKey(BaseModel):
    id: str
    """Unique identifier for the Signing Key."""

    created_at: str
    """Time at which the object was created. Measured in seconds since the Unix epoch."""

    private_key: Optional[str] = None
    """
    A Base64 encoded private key that can be used with the RS256 algorithm when
    creating a [JWT](https://jwt.io/). **Note that this value is only returned once
    when creating a URL signing key.**
    """
