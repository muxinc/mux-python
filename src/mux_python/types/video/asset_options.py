# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .directive import Directive
from .asset_metadata import AssetMetadata
from .input_settings import InputSettings
from ..shared.playback_policy import PlaybackPolicy
from .create_static_rendition_request import CreateStaticRenditionRequest
from ..shared.create_playback_id_request import CreatePlaybackIdRequest

__all__ = ["AssetOptions"]


class AssetOptions(BaseModel):
    advanced_playback_policies: Optional[List[CreatePlaybackIdRequest]] = None
    """
    An array of playback policy objects that you want applied to this asset and
    available through `playback_ids`. `advanced_playback_policies` must be used
    instead of `playback_policies` when creating a DRM playback ID.
    """

    copy_overlays: Optional[bool] = None
    """
    If the created asset is a clip, this controls whether overlays are copied from
    the source asset.
    """

    delivery_profile: Optional[Literal["hls_podcast"]] = None
    """
    Set this field to `hls_podcast` to ensure we package the HLS output to meet
    Apple's video podcast requirements.
    """

    directives: Optional[List[Directive]] = None
    """An array of Mux Robots directives to apply to the asset."""

    encoding_tier: Optional[Literal["smart", "baseline", "premium"]] = None
    """This field is deprecated.

    Please use `video_quality` instead. The encoding tier informs the cost, quality,
    and available platform features for the asset. The default encoding tier for an
    account can be set in the Mux Dashboard.
    [See the video quality guide for more details.](https://docs.mux.com/guides/use-video-quality-levels)
    """

    generate_shots: Optional[bool] = None
    """Whether to perform shot detection on this asset.

    Shots are only generated for video assets and will not be generated for
    audio-only assets.
    """

    input: Optional[List[InputSettings]] = None
    """Deprecated. Use `inputs` instead, which accepts an identical type."""

    inputs: Optional[List[InputSettings]] = None
    """
    An array of objects that each describe an input file to be used to create the
    asset. As a shortcut, input can also be a string URL for a file when only one
    input file is used. See `input[].url` for requirements.
    """

    master_access: Optional[Literal["none", "temporary"]] = None
    """Specify what level (if any) of support for master access.

    Master access can be enabled temporarily for your asset to be downloaded. See
    the
    [Download your videos guide](https://docs.mux.com/guides/enable-static-mp4-renditions)
    for more information.
    """

    max_resolution_tier: Optional[Literal["1080p", "1440p", "2160p"]] = None
    """
    Max resolution tier can be used to control the maximum `resolution_tier` your
    asset is encoded, stored, and streamed at. If not set, this defaults to `1080p`.
    """

    meta: Optional[AssetMetadata] = None
    """Customer provided metadata about this asset.

    Note: This metadata may be publicly available via the video player. Do not
    include PII or sensitive information.
    """

    mp4_support: Optional[Literal["none", "standard", "capped-1080p", "audio-only", "audio-only,capped-1080p"]] = None
    """Deprecated.

    See the
    [Static Renditions API](https://www.mux.com/docs/guides/enable-static-mp4-renditions)
    for the updated API.

    Specify what level of support for mp4 playback. You may not enable both
    `mp4_support` and `static_renditions`.

    - The `capped-1080p` option produces a single MP4 file, called
      `capped-1080p.mp4`, with the video resolution capped at 1080p. This option
      produces an `audio.m4a` file for an audio-only asset.
    - The `audio-only` option produces a single M4A file, called `audio.m4a` for a
      video or an audio-only asset. MP4 generation will error when this option is
      specified for a video-only asset.
    - The `audio-only,capped-1080p` option produces both the `audio.m4a` and
      `capped-1080p.mp4` files. Only the `capped-1080p.mp4` file is produced for a
      video-only asset, while only the `audio.m4a` file is produced for an
      audio-only asset.

    The `standard`(deprecated) option produces up to three MP4 files with different
    levels of resolution (`high.mp4`, `medium.mp4`, `low.mp4`, or `audio.m4a` for an
    audio-only asset).

    MP4 files are not produced for `none` (default).

    In most cases you should use our default HLS-based streaming playback
    (`{playback_id}.m3u8`) which can automatically adjust to viewers' connection
    speeds, but an mp4 can be useful for some legacy devices or downloading for
    offline playback. See the
    [Download your videos guide](https://docs.mux.com/guides/enable-static-mp4-renditions)
    for more information.
    """

    normalize_audio: Optional[bool] = None
    """Normalize the audio track loudness level.

    This parameter is only applicable to on-demand (not live) assets.
    """

    passthrough: Optional[str] = None
    """You can set this field to anything you want.

    It will be included in the asset details and related webhooks. If you're looking
    for more structured metadata, such as `title` or `external_id`, you can use the
    `meta` object instead. **Max: 255 characters**.
    """

    playback_policies: Optional[List[PlaybackPolicy]] = None
    """
    An array of playback policy names that you want applied to this asset and
    available through `playback_ids`. Options include:

    - `"public"` (anyone with the playback URL can stream the asset).
    - `"signed"` (an additional access token is required to play the asset).

    If no `playback_policies` are set, the asset will have no playback IDs and will
    therefore not be playable. For simplicity, a single string name can be used in
    place of the array in the case of only one playback policy.
    """

    playback_policy: Optional[List[PlaybackPolicy]] = None
    """Deprecated. Use `playback_policies` instead, which accepts an identical type."""

    static_renditions: Optional[List[CreateStaticRenditionRequest]] = None
    """An array of static renditions to create for this asset.

    You may not enable both `static_renditions` and the deprecated `mp4_support`.
    """

    test: Optional[bool] = None
    """Marks the asset as a test asset when the value is set to true.

    A Test asset can help evaluate the Mux Video APIs without incurring any cost.
    There is no limit on number of test assets created. Test asset are watermarked
    with the Mux logo, limited to 10 seconds, deleted after 24 hrs.
    """

    video_quality: Optional[Literal["basic", "plus", "premium"]] = None
    """
    The video quality controls the cost, quality, and available platform features
    for the asset. The default video quality for an account can be set in the Mux
    Dashboard. This field replaces the deprecated `encoding_tier` value.
    [See the video quality guide for more details.](https://docs.mux.com/guides/use-video-quality-levels)
    """
