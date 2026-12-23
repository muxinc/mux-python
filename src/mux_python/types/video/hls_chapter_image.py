# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["HlsChapterImage"]


class HlsChapterImage(BaseModel):
    image_category: str = FieldInfo(alias="image-category")
    """A category identifying similar images across chapters, for example `thumbnail`."""

    pixel_height: float = FieldInfo(alias="pixel-height")
    """The height of the image in pixels."""

    pixel_width: float = FieldInfo(alias="pixel-width")
    """The width of the image in pixels."""

    url: str
    """The absolute or relative URL of the image.

    Relative URLs are relative to the chapters document.
    """
