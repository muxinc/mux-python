# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

from .create_static_rendition_request_param import CreateStaticRenditionRequestParam

__all__ = ["LiveStreamUpdateNewAssetSettingsStaticRenditionsParams"]


class LiveStreamUpdateNewAssetSettingsStaticRenditionsParams(TypedDict, total=False):
    static_renditions: Required[Iterable[CreateStaticRenditionRequestParam]]
