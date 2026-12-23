# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from typing_extensions import TypeAlias

from .hls_chapter import HlsChapter

__all__ = ["PlaybackChaptersResponse"]

PlaybackChaptersResponse: TypeAlias = List[HlsChapter]
