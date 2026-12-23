# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["WebhookVideoDeliveryHighTraffic", "Data", "DataDeliveredSecondsByResolution"]


class DataDeliveredSecondsByResolution(BaseModel):
    """Seconds delivered broken into resolution tiers.

    Each tier will only be displayed if there was content delivered in the tier.
    """

    tier_1080p: Optional[float] = None
    """
    Total number of delivered seconds during this time window that had a resolution
    larger than the 720p tier but less than or equal to the 1440p tier (over 921,600
    and <= 2,073,600 pixels total).
    """

    tier_1440p: Optional[float] = None
    """
    Total number of delivered seconds during this time window that had a resolution
    larger than the 1080p tier but less than or equal to the 2160p tier (over
    2,073,600 and <= 4,194,304 pixels total).
    """

    tier_2160p: Optional[float] = None
    """
    Total number of delivered seconds during this time window that had a resolution
    larger than the 1440p tier (over 4,194,304 pixels total).
    """

    tier_720p: Optional[float] = None
    """
    Total number of delivered seconds during this time window that had a resolution
    within the 720p tier (up to 921,600 pixels total, based on typical 1280x720).
    """

    tier_audio_only: Optional[float] = None
    """
    Total number of delivered seconds during this time window that had a resolution
    of audio only.
    """


class Data(BaseModel):
    asset_duration: float
    """The duration of the asset in seconds."""

    asset_encoding_tier: Literal["smart", "baseline", "premium"]
    """This field is deprecated.

    Please use `asset_video_quality` instead. The encoding tier that the asset was
    ingested at.
    [See the video quality guide for more details.](https://docs.mux.com/guides/use-video-quality-levels)
    """

    asset_id: str
    """Unique identifier for the asset."""

    asset_resolution_tier: Literal["audio-only", "720p", "1080p", "1440p", "2160p"]
    """
    The resolution tier that the asset was ingested at, affecting billing for ingest
    & storage
    """

    asset_state: Literal["ready", "errored", "deleted"]
    """The state of the asset."""

    created_at: int
    """Time at which the asset was created. Measured in seconds since the Unix epoch."""

    delivered_seconds: float
    """Total number of delivered seconds during this time window."""

    delivered_seconds_by_resolution: DataDeliveredSecondsByResolution
    """Seconds delivered broken into resolution tiers.

    Each tier will only be displayed if there was content delivered in the tier.
    """

    asset_video_quality: Optional[Literal["basic", "plus", "premium"]] = None
    """The video quality that the asset was ingested at.

    This field replaces `asset_encoding_tier`.
    [See the video quality guide for more details.](https://docs.mux.com/guides/use-video-quality-levels)
    """

    deleted_at: Optional[int] = None
    """If exists, time at which the asset was deleted.

    Measured in seconds since the Unix epoch.
    """

    live_stream_id: Optional[str] = None
    """Unique identifier for the live stream that created the asset."""

    passthrough: Optional[str] = None
    """The `passthrough` value for the asset."""


class WebhookVideoDeliveryHighTraffic(BaseModel):
    id: Optional[str] = None

    data: Optional[List[Data]] = None

    threshold: Optional[int] = None
    """Current threshold set for alerting"""

    timeframe: Optional[List[int]] = None
