# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["HlsChapterTitle"]


class HlsChapterTitle(BaseModel):
    language: str
    """
    The [BCP 47](https://tools.ietf.org/html/bcp47) language code of the title, or
    `und` if the title is language-neutral.
    """

    title: str
    """The chapter title in the given language."""
