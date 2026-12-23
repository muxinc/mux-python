# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .hls_chapter_image import HlsChapterImage
from .hls_chapter_title import HlsChapterTitle
from .hls_chapter_metadata import HlsChapterMetadata

__all__ = ["HlsChapter"]


class HlsChapter(BaseModel):
    """
    A chapter entry in the [HLS JSON chapters format](https://developer.apple.com/documentation/http-live-streaming/providing-javascript-object-notation-json-chapters). A chapter runs from its `start-time` to the `start-time` of the next chapter unless `duration` is set.
    """

    start_time: float = FieldInfo(alias="start-time")
    """The chapter start time in seconds."""

    chapter: Optional[float] = None
    """The chapter number."""

    duration: Optional[float] = None
    """The chapter duration in seconds. Only present when chapters overlap or nest."""

    images: Optional[List[HlsChapterImage]] = None
    """Images associated with the chapter."""

    metadata: Optional[List[HlsChapterMetadata]] = None
    """Arbitrary metadata associated with the chapter."""

    titles: Optional[List[HlsChapterTitle]] = None
    """The chapter title in each available language."""
