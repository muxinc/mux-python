# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

from .asset_generated_subtitle_settings_param import AssetGeneratedSubtitleSettingsParam

__all__ = ["AssetGenerateSubtitlesParams"]


class AssetGenerateSubtitlesParams(TypedDict, total=False):
    generated_subtitles: Required[Iterable[AssetGeneratedSubtitleSettingsParam]]
    """
    Generate subtitle tracks using automatic speech recognition with this
    configuration.
    """
