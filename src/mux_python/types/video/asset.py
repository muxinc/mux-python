# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .track import Track
from ..._models import BaseModel
from .directive import Directive
from .asset_shots import AssetShots
from .asset_metadata import AssetMetadata
from .asset_progress import AssetProgress
from .static_rendition import StaticRendition
from ..shared.playback_id import PlaybackId

__all__ = ["Asset", "Errors", "Master", "NonStandardInputReasons", "RecordingTime", "StaticRenditions"]


class Errors(BaseModel):
    """Object that describes any errors that happened when processing this asset."""

    messages: Optional[List[str]] = None
    """Error messages with more details."""

    type: Optional[str] = None
    """The type of error that occurred for this asset."""


class Master(BaseModel):
    """
    An object containing the current status of Master Access and the link to the Master MP4 file when ready. This object does not exist if `master_access` is set to `none` and when the temporary URL expires.
    """

    status: Optional[Literal["ready", "preparing", "errored"]] = None

    url: Optional[str] = None
    """The temporary URL to the master version of the video, as an MP4 file.

    This URL will expire after 24 hours.
    """


class NonStandardInputReasons(BaseModel):
    """An object containing one or more reasons the input file is non-standard.

    See [the guide on minimizing processing time](https://docs.mux.com/guides/minimize-processing-time) for more information on what a standard input is defined as. This object only exists on on-demand assets that have non-standard inputs, so if missing you can assume the input qualifies as standard.
    """

    audio_codec: Optional[str] = None
    """The audio codec used on the input file. Non-AAC audio codecs are non-standard."""

    audio_edit_list: Optional[Literal["non-standard"]] = None
    """
    Audio Edit List reason indicates that the input file's audio track contains a
    complex Edit Decision List.
    """

    pixel_aspect_ratio: Optional[str] = None
    """The video pixel aspect ratio of the input file."""

    unexpected_media_file_parameters: Optional[Literal["non-standard"]] = None
    """
    A catch-all reason when the input file in created with non-standard encoding
    parameters.
    """

    unsupported_pixel_format: Optional[str] = None
    """The video pixel format, as a string, returned by libav.

    Considered non-standard if not one of yuv420p or yuvj420p. HEVC inputs
    additionally permit yuv420p10le.
    """

    video_bitrate: Optional[Literal["high"]] = None
    """The video bitrate of the input file is `high`.

    This parameter is present when the average bitrate of any key frame interval
    (also known as Group of Pictures or GOP) is higher than what's considered
    standard which typically is 16 Mbps.
    """

    video_codec: Optional[str] = None
    """The video codec used on the input file.

    For example, the input file encoded with `av1` video codec is non-standard and
    the value of this parameter is `av1`.
    """

    video_edit_list: Optional[Literal["non-standard"]] = None
    """
    Video Edit List reason indicates that the input file's video track contains a
    complex Edit Decision List.
    """

    video_frame_rate: Optional[str] = None
    """The video frame rate of the input file.

    Video with average frames per second (fps) less than 5 or greater than 120 is
    non-standard. A `-1` frame rate value indicates Mux could not determine the
    frame rate of the video track.
    """

    video_gop_size: Optional[Literal["high"]] = None
    """
    The video key frame Interval (also called as Group of Picture or GOP) of the
    input file is `high`. This parameter is present when the gop is greater than 20
    seconds.
    """

    video_resolution: Optional[str] = None
    """The video resolution of the input file.

    Video resolution higher than 2048 pixels on any one dimension (height or width)
    is considered non-standard, The resolution value is presented as `width` x
    `height` in pixels.
    """


class RecordingTime(BaseModel):
    duration: Optional[float] = None
    """The duration of the live stream recorded. The time value is in seconds."""

    started_at: Optional[datetime] = None
    """The time at which the recording for the live stream started.

    The time value is Unix epoch time represented in ISO 8601 format.
    """

    type: Optional[Literal["content", "slate"]] = None
    """
    The type of media represented by the recording session, either `content` for
    normal stream content or `slate` for slate media inserted during stream
    interruptions.
    """


class StaticRenditions(BaseModel):
    """
    An object containing the current status of any static renditions (MP4s) for this asset. The object does not exist if no static renditions have been requested. See [Download your videos](https://docs.mux.com/guides/enable-static-mp4-renditions) for more information.

    This object is populated by both the [Static Renditions API](https://www.mux.com/docs/guides/enable-static-mp4-renditions) and the deprecated `mp4_support` option, and the two report status differently:

    * Renditions created with the Static Renditions API each carry their own `id`, `status`, `type`, `resolution`, and `resolution_tier` in `files`. Track progress per rendition using `files[].status`.
    * Renditions created with the deprecated `mp4_support` option share a single aggregate `status` on this object, and their `files` entries do not include the per-rendition fields above.
    """

    files: Optional[List[StaticRendition]] = None
    """Array of file objects."""

    status: Optional[Literal["ready", "preparing", "disabled", "errored"]] = None
    """
    Indicates the aggregate status of MP4 renditions created with the deprecated
    `mp4_support` option. This field is only meaningful when `mp4_support` is
    enabled on the asset. For renditions created with the Static Renditions API, use
    the per-rendition `files[].status` field instead.
    """


class Asset(BaseModel):
    id: str
    """Unique identifier for the Asset. Max 255 characters."""

    created_at: str
    """Time the Asset was created, defined as a Unix timestamp (seconds since epoch)."""

    encoding_tier: Literal["smart", "baseline", "premium"]
    """This field is deprecated.

    Please use `video_quality` instead. The encoding tier informs the cost, quality,
    and available platform features for the asset. The default encoding tier for an
    account can be set in the Mux Dashboard.
    [See the video quality guide for more details.](https://docs.mux.com/guides/use-video-quality-levels)
    """

    master_access: Literal["temporary", "none"]

    max_resolution_tier: Literal["1080p", "1440p", "2160p"]
    """
    Max resolution tier can be used to control the maximum `resolution_tier` your
    asset is encoded, stored, and streamed at. If not set, this defaults to `1080p`.
    """

    progress: AssetProgress
    """Detailed state information about the asset ingest process."""

    status: Literal["preparing", "ready", "errored"]
    """The status of the asset."""

    aspect_ratio: Optional[str] = None
    """
    The aspect ratio of the asset in the form of `width:height`, for example `16:9`.
    """

    delivery_profile: Optional[Literal["hls_podcast"]] = None
    """The delivery profile set on this asset.

    `hls_podcast` is the only profile today.
    """

    directives: Optional[List[Directive]] = None
    """The Mux Robots directives applied to the asset."""

    duration: Optional[float] = None
    """
    The duration of the asset in seconds (max duration for a single asset is 12
    hours).
    """

    errors: Optional[Errors] = None
    """Object that describes any errors that happened when processing this asset."""

    generate_shots: Optional[bool] = None
    """Whether to perform shot detection on this asset.

    Shots are only generated for video assets and will not be generated for
    audio-only assets.
    """

    ingest_type: Optional[
        Literal["on_demand_url", "on_demand_direct_upload", "on_demand_clip", "live_rtmp", "live_srt"]
    ] = None
    """The type of ingest used to create the asset."""

    is_live: Optional[bool] = None
    """
    Indicates whether the live stream that created this asset is currently `active`
    and not in `idle` state. This is an optional parameter added when the asset is
    created from a live stream.
    """

    live_stream_id: Optional[str] = None
    """Unique identifier for the live stream.

    This is an optional parameter added when the asset is created from a live
    stream.
    """

    master: Optional[Master] = None
    """
    An object containing the current status of Master Access and the link to the
    Master MP4 file when ready. This object does not exist if `master_access` is set
    to `none` and when the temporary URL expires.
    """

    max_stored_frame_rate: Optional[float] = None
    """The maximum frame rate that has been stored for the asset.

    The asset may be delivered at lower frame rates depending on the device and
    bandwidth, however it cannot be delivered at a higher value than is stored. This
    field may return -1 if the frame rate of the input cannot be reliably
    determined.
    """

    max_stored_resolution: Optional[Literal["Audio only", "SD", "HD", "FHD", "UHD"]] = None
    """This field is deprecated.

    Please use `resolution_tier` instead. The maximum resolution that has been
    stored for the asset. The asset may be delivered at lower resolutions depending
    on the device and bandwidth, however it cannot be delivered at a higher value
    than is stored.
    """

    meta: Optional[AssetMetadata] = None
    """Customer provided metadata about this asset.

    Note: This metadata may be publicly available via the video player. Do not
    include PII or sensitive information.
    """

    mp4_support: Optional[Literal["standard", "none", "capped-1080p", "audio-only", "audio-only,capped-1080p"]] = None
    """Deprecated.

    The level of MP4 support requested through the legacy `mp4_support` option, or
    `none` if it was not used. Renditions created this way appear in the
    `static_renditions` object alongside renditions created with the
    [Static Renditions API](https://www.mux.com/docs/guides/enable-static-mp4-renditions);
    see that object for how the two differ. An asset cannot use both mechanisms at
    the same time.
    """

    non_standard_input_reasons: Optional[NonStandardInputReasons] = None
    """An object containing one or more reasons the input file is non-standard.

    See
    [the guide on minimizing processing time](https://docs.mux.com/guides/minimize-processing-time)
    for more information on what a standard input is defined as. This object only
    exists on on-demand assets that have non-standard inputs, so if missing you can
    assume the input qualifies as standard.
    """

    normalize_audio: Optional[bool] = None
    """Normalize the audio track loudness level.

    This parameter is only applicable to on-demand (not live) assets.
    """

    passthrough: Optional[str] = None
    """You can set this field to anything you want.

    It will be included in the asset details and related webhooks. If you're looking
    for more structured metadata, such as `title` or `external_id` , you can use the
    `meta` object instead. **Max: 255 characters**.
    """

    playback_ids: Optional[List[PlaybackId]] = None
    """An array of Playback ID objects.

    Use these to create HLS playback URLs. See
    [Play your videos](https://docs.mux.com/guides/play-your-videos) for more
    details.
    """

    recording_times: Optional[List[RecordingTime]] = None
    """An array of individual live stream recording sessions.

    A recording session is created on each encoder connection during the live
    stream. Additionally any time slate media is inserted during brief interruptions
    in the live stream media or times when the live streaming software disconnects,
    a recording session representing the slate media will be added with a "slate"
    type.
    """

    resolution_tier: Optional[Literal["audio-only", "720p", "1080p", "1440p", "2160p"]] = None
    """
    The resolution tier that the asset was ingested at, affecting billing for ingest
    & storage. This field also represents the highest resolution tier that the
    content can be delivered at, however the actual resolution may be lower
    depending on the device, bandwidth, and exact resolution of the uploaded asset.
    """

    shots: Optional[AssetShots] = None
    """The results of generating shots on the video"""

    source_asset_id: Optional[str] = None
    """Asset Identifier of the video used as the source for creating the clip."""

    static_renditions: Optional[StaticRenditions] = None
    """
    An object containing the current status of any static renditions (MP4s) for this
    asset. The object does not exist if no static renditions have been requested.
    See
    [Download your videos](https://docs.mux.com/guides/enable-static-mp4-renditions)
    for more information.

    This object is populated by both the
    [Static Renditions API](https://www.mux.com/docs/guides/enable-static-mp4-renditions)
    and the deprecated `mp4_support` option, and the two report status differently:

    - Renditions created with the Static Renditions API each carry their own `id`,
      `status`, `type`, `resolution`, and `resolution_tier` in `files`. Track
      progress per rendition using `files[].status`.
    - Renditions created with the deprecated `mp4_support` option share a single
      aggregate `status` on this object, and their `files` entries do not include
      the per-rendition fields above.
    """

    test: Optional[bool] = None
    """True means this live stream is a test asset.

    A test asset can help evaluate the Mux Video APIs without incurring any cost.
    There is no limit on number of test assets created. Test assets are watermarked
    with the Mux logo, limited to 10 seconds, and deleted after 24 hrs.
    """

    thumbnail_time: Optional[float] = None
    """
    The media time within the asset used when a thumbnail without an explicit time
    is requested.
    """

    tracks: Optional[List[Track]] = None
    """The individual media tracks that make up an asset."""

    upload_id: Optional[str] = None
    """Unique identifier for the Direct Upload.

    This is an optional parameter added when the asset is created from a direct
    upload.
    """

    video_quality: Optional[Literal["basic", "plus", "premium"]] = None
    """
    The video quality controls the cost, quality, and available platform features
    for the asset. The default video quality for an account can be set in the Mux
    Dashboard. This field replaces the deprecated `encoding_tier` value.
    [See the video quality guide for more details.](https://docs.mux.com/guides/use-video-quality-levels)
    """
