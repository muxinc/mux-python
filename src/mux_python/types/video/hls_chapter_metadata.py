# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["HlsChapterMetadata"]


class HlsChapterMetadata(BaseModel):
    key: str
    """The metadata key."""

    value: object
    """The metadata value. Can be a string, number, boolean, array, or object."""

    language: Optional[str] = None
    """
    The [BCP 47](https://tools.ietf.org/html/bcp47) language code of the value, if
    it is language-specific.
    """
