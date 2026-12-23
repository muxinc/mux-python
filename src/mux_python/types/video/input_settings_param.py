# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, TypedDict

from .asset_generated_subtitle_settings_param import AssetGeneratedSubtitleSettingsParam

__all__ = ["InputSettingsParam", "OverlaySettings"]


class OverlaySettings(TypedDict, total=False):
    """
    An object that describes how the image file referenced in URL should be placed over the video (i.e. watermarking). Ensure that the URL is active and persists the entire lifespan of the video object.
    """

    height: str
    """How tall the overlay should appear.

    Can be expressed as a percent ("10%") or as a pixel value ("100px"). If both
    width and height are left blank the height will be the true pixels of the image,
    applied as if the video has been scaled to fit a 1920x1080 frame. If width is
    supplied with no height, the height will scale proportionally to the width.
    """

    horizontal_align: Literal["left", "center", "right"]
    """Where the horizontal positioning of the overlay/watermark should begin from."""

    horizontal_margin: str
    """
    The distance from the horizontal_align starting point and the image's closest
    edge. Can be expressed as a percent ("10%") or as a pixel value ("100px").
    Negative values will move the overlay offscreen. In the case of 'center', a
    positive value will shift the image towards the right and and a negative value
    will shift it towards the left.
    """

    opacity: str
    """How opaque the overlay should appear, expressed as a percent. (Default 100%)"""

    vertical_align: Literal["top", "middle", "bottom"]
    """Where the vertical positioning of the overlay/watermark should begin from.

    Defaults to `"top"`
    """

    vertical_margin: str
    """The distance from the vertical_align starting point and the image's closest
    edge.

    Can be expressed as a percent ("10%") or as a pixel value ("100px"). Negative
    values will move the overlay offscreen. In the case of 'middle', a positive
    value will shift the overlay towards the bottom and and a negative value will
    shift it towards the top.
    """

    width: str
    """How wide the overlay should appear.

    Can be expressed as a percent ("10%") or as a pixel value ("100px"). If both
    width and height are left blank the width will be the true pixels of the image,
    applied as if the video has been scaled to fit a 1920x1080 frame. If height is
    supplied with no width, the width will scale proportionally to the height.
    """


class InputSettingsParam(TypedDict, total=False):
    """
    An array of objects that each describe an input file to be used to create the asset. As a shortcut, `input` can also be a string URL for a file when only one input file is used. See `input[].url` for requirements.
    """

    closed_captions: bool
    """Indicates the track provides Subtitles for the Deaf or Hard-of-hearing (SDH).

    This optional parameter should be used for tracks with `type` of `text` and
    `text_type` set to `subtitles`.
    """

    end_time: float
    """
    The time offset in seconds from the beginning of the video, indicating the
    clip's ending marker. The default value is the duration of the video when not
    included. This parameter is only applicable for creating clips when `input.url`
    has `mux://assets/{asset_id}` format.
    """

    generated_subtitles: Iterable[AssetGeneratedSubtitleSettingsParam]
    """
    Generate subtitle tracks using automatic speech recognition with this
    configuration. Subtitles are generated using the audio of the input they are
    nested within. For direct uploads, this first input should omit the url
    parameter, as the main input file is provided via the direct upload. Note that
    subtitle generation happens after initial ingest, so the generated tracks will
    be in the `preparing` state when the asset transitions to `ready`.
    """

    language_code: str
    """
    The language code value must be a valid
    [BCP 47](https://tools.ietf.org/html/bcp47) specification compliant value. For
    example, `en` for English or `en-US` for the US version of English. This
    parameter is required for `text` and `audio` track types.
    """

    name: str
    """The name of the track containing a human-readable description.

    This value must be unique within each group of `text` or `audio` track types.
    The HLS manifest will associate a subtitle text track with this value. For
    example, the value should be "English" for a subtitle text track with
    `language_code` set to `en`. This optional parameter should be used only for
    `text` and `audio` type tracks. This parameter can be optionally provided for
    the first video input to denote the name of the muxed audio track if present. If
    this parameter is not included, Mux will auto-populate based on the
    `input[].language_code` value.
    """

    overlay_settings: OverlaySettings
    """
    An object that describes how the image file referenced in URL should be placed
    over the video (i.e. watermarking). Ensure that the URL is active and persists
    the entire lifespan of the video object.
    """

    passthrough: str
    """
    This optional parameter should be used for tracks with `type` of `text` and
    `text_type` set to `subtitles`.
    """

    start_time: float
    """
    The time offset in seconds from the beginning of the video indicating the clip's
    starting marker. The default value is 0 when not included. This parameter is
    only applicable for creating clips when `input.url` has
    `mux://assets/{asset_id}` format.
    """

    text_type: Literal["subtitles", "chapters"]
    """Type of text track.

    Use `subtitles` for subtitles and closed captions, or `chapters` for a chapters
    track. For more information on Subtitles / Closed Captions,
    [see this blog post](https://mux.com/blog/subtitles-captions-webvtt-hls-and-those-magic-flags/).
    This parameter is required for `text` type tracks.
    """

    type: Literal["video", "audio", "text"]
    """This parameter is required for `text` type tracks."""

    url: str
    """The URL of the file that Mux should download and use.

    - For the main input file, this should be the URL to the muxed file for Mux to
      download, for example an MP4, MOV, MKV, or TS file. Mux supports most
      audio/video file formats and codecs, but for fastest processing, you should
      [use standard inputs wherever possible](https://docs.mux.com/guides/minimize-processing-time).
    - For `audio` tracks, the URL is the location of the audio file for Mux to
      download, for example an M4A, WAV, or MP3 file. Mux supports most audio file
      formats and codecs, but for fastest processing, you should
      [use standard inputs wherever possible](https://docs.mux.com/guides/minimize-processing-time).
    - For `text` tracks, the URL is the location of subtitle/captions file. Mux
      supports [SubRip Text (SRT)](https://en.wikipedia.org/wiki/SubRip) and
      [Web Video Text Tracks](https://www.w3.org/TR/webvtt1/) formats for ingesting
      Subtitles and Closed Captions.
    - For Watermarking or Overlay, the URL is the location of the watermark image.
      The maximum size is 4096x4096.
    - When creating clips from existing Mux assets, the URL is defined with
      `mux://assets/{asset_id}` template where `asset_id` is the Asset Identifier
      for creating the clip from. The url property may be omitted on the first input
      object when providing asset settings for LiveStream and Upload objects, in
      order to configure settings related to the primary (live stream or direct
      upload) input.
    """
