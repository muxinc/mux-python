# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions
from typing import List, Type, Iterable, cast
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._wrappers import DataWrapper
from ...pagination import SyncCursorPage, AsyncCursorPage
from ...types.video import (
    asset_list_params,
    asset_create_params,
    asset_update_params,
    asset_create_track_params,
    asset_update_track_params,
    asset_create_playback_id_params,
    asset_generate_subtitles_params,
    asset_update_mp4_support_params,
    asset_update_master_access_params,
    asset_create_static_rendition_params,
)
from ..._base_client import AsyncPaginator, make_request_options
from ...types.video.asset import Asset
from ...types.video.track import Track
from ...types.video.asset_shots import AssetShots
from ...types.shared.playback_id import PlaybackId
from ...types.video.directive_param import DirectiveParam
from ...types.shared.playback_policy import PlaybackPolicy
from ...types.video.static_rendition import StaticRendition
from ...types.video.asset_metadata_param import AssetMetadataParam
from ...types.video.input_settings_param import InputSettingsParam
from ...types.video.asset_generate_subtitles_response import AssetGenerateSubtitlesResponse
from ...types.shared_params.create_playback_id_request import CreatePlaybackIdRequest
from ...types.video.asset_retrieve_input_info_response import AssetRetrieveInputInfoResponse
from ...types.video.create_static_rendition_request_param import CreateStaticRenditionRequestParam
from ...types.video.asset_generated_subtitle_settings_param import AssetGeneratedSubtitleSettingsParam

__all__ = ["AssetsResource", "AsyncAssetsResource"]


class AssetsResource(SyncAPIResource):
    """
    An asset refers to a piece of media content that is stored or is being live streamed through the Mux system. An asset always has a duration and one or more tracks (audio, video, and text data).

    The media content of an asset cannot be updated once created, however an asset can be used to create another asset, and can be modified within that process.
    """

    @cached_property
    def with_raw_response(self) -> AssetsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AssetsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AssetsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AssetsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        inputs: Iterable[InputSettingsParam],
        advanced_playback_policies: Iterable[CreatePlaybackIdRequest] | Omit = omit,
        copy_overlays: bool | Omit = omit,
        delivery_profile: Literal["hls_podcast"] | Omit = omit,
        directives: Iterable[DirectiveParam] | Omit = omit,
        encoding_tier: Literal["smart", "baseline", "premium"] | Omit = omit,
        generate_shots: bool | Omit = omit,
        input: Iterable[InputSettingsParam] | Omit = omit,
        master_access: Literal["none", "temporary"] | Omit = omit,
        max_resolution_tier: Literal["1080p", "1440p", "2160p"] | Omit = omit,
        meta: AssetMetadataParam | Omit = omit,
        mp4_support: Literal["none", "standard", "capped-1080p", "audio-only", "audio-only,capped-1080p"] | Omit = omit,
        normalize_audio: bool | Omit = omit,
        passthrough: str | Omit = omit,
        playback_policies: List[PlaybackPolicy] | Omit = omit,
        playback_policy: List[PlaybackPolicy] | Omit = omit,
        static_renditions: Iterable[CreateStaticRenditionRequestParam] | Omit = omit,
        test: bool | Omit = omit,
        video_quality: Literal["basic", "plus", "premium"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Asset:
        """
        Create a new Mux Video asset.

        Args:
          inputs: An array of objects that each describe an input file to be used to create the
              asset. As a shortcut, input can also be a string URL for a file when only one
              input file is used. See `input[].url` for requirements.

          advanced_playback_policies: An array of playback policy objects that you want applied to this asset and
              available through `playback_ids`. `advanced_playback_policies` must be used
              instead of `playback_policies` when creating a DRM playback ID.

          copy_overlays: If the created asset is a clip, this controls whether overlays are copied from
              the source asset.

          delivery_profile: Set this field to `hls_podcast` to ensure we package the HLS output to meet
              Apple's video podcast requirements.

          directives: An array of Mux Robots directives to apply to the asset.

          encoding_tier: This field is deprecated. Please use `video_quality` instead. The encoding tier
              informs the cost, quality, and available platform features for the asset. The
              default encoding tier for an account can be set in the Mux Dashboard.
              [See the video quality guide for more details.](https://docs.mux.com/guides/use-video-quality-levels)

          generate_shots: Whether to perform shot detection on this asset. Shots are only generated for
              video assets and will not be generated for audio-only assets.

          input: Deprecated. Use `inputs` instead, which accepts an identical type.

          master_access: Specify what level (if any) of support for master access. Master access can be
              enabled temporarily for your asset to be downloaded. See the
              [Download your videos guide](https://docs.mux.com/guides/enable-static-mp4-renditions)
              for more information.

          max_resolution_tier: Max resolution tier can be used to control the maximum `resolution_tier` your
              asset is encoded, stored, and streamed at. If not set, this defaults to `1080p`.

          meta: Customer provided metadata about this asset.

              Note: This metadata may be publicly available via the video player. Do not
              include PII or sensitive information.

          mp4_support: Deprecated. See the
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

          normalize_audio: Normalize the audio track loudness level. This parameter is only applicable to
              on-demand (not live) assets.

          passthrough: You can set this field to anything you want. It will be included in the asset
              details and related webhooks. If you're looking for more structured metadata,
              such as `title` or `external_id`, you can use the `meta` object instead. **Max:
              255 characters**.

          playback_policies: An array of playback policy names that you want applied to this asset and
              available through `playback_ids`. Options include:

              - `"public"` (anyone with the playback URL can stream the asset).
              - `"signed"` (an additional access token is required to play the asset).

              If no `playback_policies` are set, the asset will have no playback IDs and will
              therefore not be playable. For simplicity, a single string name can be used in
              place of the array in the case of only one playback policy.

          playback_policy: Deprecated. Use `playback_policies` instead, which accepts an identical type.

          static_renditions: An array of static renditions to create for this asset. You may not enable both
              `static_renditions` and the deprecated `mp4_support`.

          test: Marks the asset as a test asset when the value is set to true. A Test asset can
              help evaluate the Mux Video APIs without incurring any cost. There is no limit
              on number of test assets created. Test asset are watermarked with the Mux logo,
              limited to 10 seconds, deleted after 24 hrs.

          video_quality: The video quality controls the cost, quality, and available platform features
              for the asset. The default video quality for an account can be set in the Mux
              Dashboard. This field replaces the deprecated `encoding_tier` value.
              [See the video quality guide for more details.](https://docs.mux.com/guides/use-video-quality-levels)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/video/v1/assets" if self._client._base_url_overridden else "https://api.mux.com/video/v1/assets",
            body=maybe_transform(
                {
                    "inputs": inputs,
                    "advanced_playback_policies": advanced_playback_policies,
                    "copy_overlays": copy_overlays,
                    "delivery_profile": delivery_profile,
                    "directives": directives,
                    "encoding_tier": encoding_tier,
                    "generate_shots": generate_shots,
                    "input": input,
                    "master_access": master_access,
                    "max_resolution_tier": max_resolution_tier,
                    "meta": meta,
                    "mp4_support": mp4_support,
                    "normalize_audio": normalize_audio,
                    "passthrough": passthrough,
                    "playback_policies": playback_policies,
                    "playback_policy": playback_policy,
                    "static_renditions": static_renditions,
                    "test": test,
                    "video_quality": video_quality,
                },
                asset_create_params.AssetCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Asset]._unwrapper,
            ),
            cast_to=cast(Type[Asset], DataWrapper[Asset]),
        )

    def retrieve(
        self,
        asset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Asset:
        """Retrieves the details of an asset that has previously been created.

        Supply the
        unique asset ID that was returned from your previous request, and Mux will
        return the corresponding asset information. The same information is returned
        when creating an asset.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}", asset_id=asset_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Asset]._unwrapper,
            ),
            cast_to=cast(Type[Asset], DataWrapper[Asset]),
        )

    def update(
        self,
        asset_id: str,
        *,
        meta: AssetMetadataParam | Omit = omit,
        passthrough: str | Omit = omit,
        thumbnail_time: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Asset:
        """Updates the details of an existing Asset with the provided Asset ID.

        This API
        currently only supports the `passthrough`, `meta` and `thumbnail_time` fields.

        Args:
          meta: Customer provided metadata about this asset.

              Note: This metadata may be publicly available via the video player. Do not
              include PII or sensitive information.

          passthrough: You can set this field to anything you want. It will be included in the asset
              details and related webhooks. If you're looking for more structured metadata,
              such as `title` or `external_id` , you can use the `meta` object instead. **Max:
              255 characters**. In order to clear this value, the field should be included
              with an empty string value.

          thumbnail_time: The media time within the asset used when a thumbnail without an explicit time
              is requested.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return self._patch(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}", asset_id=asset_id),
            body=maybe_transform(
                {
                    "meta": meta,
                    "passthrough": passthrough,
                    "thumbnail_time": thumbnail_time,
                },
                asset_update_params.AssetUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Asset]._unwrapper,
            ),
            cast_to=cast(Type[Asset], DataWrapper[Asset]),
        )

    def list(
        self,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        live_stream_id: str | Omit = omit,
        page: int | Omit = omit,
        upload_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursorPage[Asset]:
        """
        List all Mux assets.

        Args:
          cursor: This parameter is used to request pages beyond the first. You can find the
              cursor value in the `next_cursor` field of paginated responses.

          limit: Number of items to include in the response

          live_stream_id: Filter response to return all the assets for this live stream only

          page: Offset by this many pages, of the size of `limit`

          upload_id: Filter response to return an asset created from this direct upload only

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/video/v1/assets" if self._client._base_url_overridden else "https://api.mux.com/video/v1/assets",
            page=SyncCursorPage[Asset],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                        "live_stream_id": live_stream_id,
                        "page": page,
                        "upload_id": upload_id,
                    },
                    asset_list_params.AssetListParams,
                ),
            ),
            model=Asset,
        )

    def delete(
        self,
        asset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes a video asset and all its data.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}", asset_id=asset_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def create_playback_id(
        self,
        asset_id: str,
        *,
        drm_configuration_id: str | Omit = omit,
        policy: PlaybackPolicy | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackId:
        """
        Creates a playback ID that can be used to stream the asset to a viewer.

        Args:
          drm_configuration_id: The DRM configuration used by this playback ID. Must only be set when `policy`
              is set to `drm`.

          policy: - `public` playback IDs are accessible by constructing an HLS URL like
                `https://stream.mux.com/${PLAYBACK_ID}`

              - `signed` playback IDs should be used with tokens
                `https://stream.mux.com/${PLAYBACK_ID}?token={TOKEN}`. See
                [Secure video playback](https://docs.mux.com/guides/secure-video-playback) for
                details about creating tokens.

              - `drm` playback IDs are protected with DRM technologies.
                [See DRM documentation for more details](https://docs.mux.com/guides/protect-videos-with-drm).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/playback-ids", asset_id=asset_id),
            body=maybe_transform(
                {
                    "drm_configuration_id": drm_configuration_id,
                    "policy": policy,
                },
                asset_create_playback_id_params.AssetCreatePlaybackIdParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackId]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackId], DataWrapper[PlaybackId]),
        )

    def create_static_rendition(
        self,
        asset_id: str,
        *,
        resolution: Literal["highest", "audio-only", "2160p", "1440p", "1080p", "720p", "540p", "480p", "360p", "270p"],
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> StaticRendition:
        """Creates a static rendition (i.e.

        MP4) for an asset

        Args:
          passthrough: Arbitrary user-supplied metadata set for the static rendition. Max 255
              characters.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/static-renditions", asset_id=asset_id),
            body=maybe_transform(
                {
                    "resolution": resolution,
                    "passthrough": passthrough,
                },
                asset_create_static_rendition_params.AssetCreateStaticRenditionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[StaticRendition]._unwrapper,
            ),
            cast_to=cast(Type[StaticRendition], DataWrapper[StaticRendition]),
        )

    def create_track(
        self,
        asset_id: str,
        *,
        language_code: str,
        type: Literal["text", "audio"],
        url: str,
        closed_captions: bool | Omit = omit,
        name: str | Omit = omit,
        passthrough: str | Omit = omit,
        text_type: Literal["subtitles", "chapters"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Track:
        """
        Adds an asset track (for example, subtitles, or an alternate audio track) to an
        asset. Assets must be in the `ready` state before tracks can be added.

        Args:
          language_code: The language code of this track. The value must be a valid BCP 47 specification
              compliant value. For example, en for English or en-US for the US version of
              English.

          url: The URL of the file that Mux should download and use.

              - For `audio` tracks, the URL is the location of the audio file for Mux to
                download, for example an M4A, WAV, or MP3 file. Mux supports most audio file
                formats and codecs, but for fastest processing, you should
                [use standard inputs wherever possible](https://docs.mux.com/guides/minimize-processing-time).
              - For `text` tracks, the URL is the location of subtitle/captions file. Mux
                supports [SubRip Text (SRT)](https://en.wikipedia.org/wiki/SubRip) and
                [Web Video Text Tracks](https://www.w3.org/TR/webvtt1/) formats for ingesting
                Subtitles and Closed Captions.

          closed_captions: Indicates the track provides Subtitles for the Deaf or Hard-of-hearing (SDH).

          name: The name of the track containing a human-readable description. This value must
              be unique within each group of `text` or `audio` track types. The HLS manifest
              will associate the `text` or `audio` track with this value. For example, set the
              value to "English" for subtitles text track with `language_code` as en-US. If
              this parameter is not included, Mux will auto-populate a value based on the
              `language_code` value.

          passthrough: Arbitrary user-supplied metadata set for the track either when creating the
              asset or track.

          text_type: The type of text track. Required when `type` is `text`. Use `subtitles` for
              subtitles and closed captions, or `chapters` for a chapters track.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/tracks", asset_id=asset_id),
            body=maybe_transform(
                {
                    "language_code": language_code,
                    "type": type,
                    "url": url,
                    "closed_captions": closed_captions,
                    "name": name,
                    "passthrough": passthrough,
                    "text_type": text_type,
                },
                asset_create_track_params.AssetCreateTrackParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Track]._unwrapper,
            ),
            cast_to=cast(Type[Track], DataWrapper[Track]),
        )

    def delete_playback_id(
        self,
        asset_id: str,
        playback_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes a playback ID, rendering it nonfunctional for viewing an asset's video
        content. Please note that deleting the playback ID removes access to the
        underlying asset; a viewer who started playback before the playback ID was
        deleted may be able to watch the entire video for a limited duration.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/assets/{asset_id}/playback-ids/{playback_id}", asset_id=asset_id, playback_id=playback_id
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def delete_shots(
        self,
        asset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes detected shot boundaries and shot preview images on the asset.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/shots", asset_id=asset_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def delete_static_rendition(
        self,
        asset_id: str,
        static_rendition_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes a single static rendition for an asset

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        if not static_rendition_id:
            raise ValueError(
                f"Expected a non-empty value for `static_rendition_id` but received {static_rendition_id!r}"
            )
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/assets/{asset_id}/static-renditions/{static_rendition_id}",
                asset_id=asset_id,
                static_rendition_id=static_rendition_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def delete_thumbnail_time(
        self,
        asset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Unset the thumbnail time for an asset, returning the thumbnail to default
        behavior

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/thumbnail-time", asset_id=asset_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def delete_track(
        self,
        asset_id: str,
        track_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Removes a text or additional audio track from an asset.

        Neither video nor the
        primary audio track can be removed.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        if not track_id:
            raise ValueError(f"Expected a non-empty value for `track_id` but received {track_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/tracks/{track_id}", asset_id=asset_id, track_id=track_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def generate_shots(
        self,
        asset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AssetShots:
        """
        Generate shot boundaries and shot preview images.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/shots", asset_id=asset_id),
            body={},
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AssetShots]._unwrapper,
            ),
            cast_to=cast(Type[AssetShots], DataWrapper[AssetShots]),
        )

    def generate_subtitles(
        self,
        asset_id: str,
        track_id: str,
        *,
        generated_subtitles: Iterable[AssetGeneratedSubtitleSettingsParam],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AssetGenerateSubtitlesResponse:
        """
        Generates subtitles (captions) for a given audio track.
        [See docs for more information.](https://mux.com/docs/guides/add-autogenerated-captions-and-use-transcripts#retroactively-enable-auto-generated-captions)

        Args:
          generated_subtitles: Generate subtitle tracks using automatic speech recognition with this
              configuration.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        if not track_id:
            raise ValueError(f"Expected a non-empty value for `track_id` but received {track_id!r}")
        return self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/assets/{asset_id}/tracks/{track_id}/generate-subtitles", asset_id=asset_id, track_id=track_id
            ),
            body=maybe_transform(
                {"generated_subtitles": generated_subtitles},
                asset_generate_subtitles_params.AssetGenerateSubtitlesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AssetGenerateSubtitlesResponse]._unwrapper,
            ),
            cast_to=cast(Type[AssetGenerateSubtitlesResponse], DataWrapper[AssetGenerateSubtitlesResponse]),
        )

    def retrieve_input_info(
        self,
        asset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AssetRetrieveInputInfoResponse:
        """
        Returns a list of the input objects that were used to create the asset along
        with any settings that were applied to each input.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/input-info", asset_id=asset_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AssetRetrieveInputInfoResponse]._unwrapper,
            ),
            cast_to=cast(Type[AssetRetrieveInputInfoResponse], DataWrapper[AssetRetrieveInputInfoResponse]),
        )

    def retrieve_playback_id(
        self,
        asset_id: str,
        playback_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackId:
        """
        Retrieves information about the specified playback ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/assets/{asset_id}/playback-ids/{playback_id}", asset_id=asset_id, playback_id=playback_id
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackId]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackId], DataWrapper[PlaybackId]),
        )

    def retrieve_shots(
        self,
        asset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AssetShots:
        """
        Retrieves the shot manifest URL containing shot boundaries and shot preview
        image URLs.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/shots", asset_id=asset_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AssetShots]._unwrapper,
            ),
            cast_to=cast(Type[AssetShots], DataWrapper[AssetShots]),
        )

    def update_master_access(
        self,
        asset_id: str,
        *,
        master_access: Literal["temporary", "none"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Asset:
        """
        Allows you to add temporary access to the master (highest-quality) version of
        the asset in MP4 format. A URL will be created that can be used to download the
        master version for 24 hours. After 24 hours Master Access will revert to "none".
        This master version is not optimized for web and not meant to be streamed, only
        downloaded for purposes like archiving or editing the video offline.

        Args:
          master_access: Add or remove access to the master version of the video.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/master-access", asset_id=asset_id),
            body=maybe_transform(
                {"master_access": master_access}, asset_update_master_access_params.AssetUpdateMasterAccessParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Asset]._unwrapper,
            ),
            cast_to=cast(Type[Asset], DataWrapper[Asset]),
        )

    @typing_extensions.deprecated("deprecated")
    def update_mp4_support(
        self,
        asset_id: str,
        *,
        mp4_support: Literal["standard", "none", "capped-1080p", "audio-only", "audio-only,capped-1080p"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Asset:
        """This method has been deprecated.

        Please see the
        [Static Rendition API](https://www.mux.com/docs/guides/enable-static-mp4-renditions#after-asset-creation).
        Allows you to add or remove mp4 support for assets that were created without it.
        The values supported are `capped-1080p`, `audio-only`,
        `audio-only,capped-1080p`, `standard`(deprecated), and `none`. `none` means that
        an asset _does not_ have mp4 support, so submitting a request with `mp4_support`
        set to `none` will delete the mp4 assets from the asset in question.

        Args:
          mp4_support: Specify what level of support for mp4 playback.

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

              `none` will delete the MP4s from the asset in question.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/mp4-support", asset_id=asset_id),
            body=maybe_transform(
                {"mp4_support": mp4_support}, asset_update_mp4_support_params.AssetUpdateMP4SupportParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Asset]._unwrapper,
            ),
            cast_to=cast(Type[Asset], DataWrapper[Asset]),
        )

    def update_track(
        self,
        asset_id: str,
        track_id: str,
        *,
        closed_captions: bool | Omit = omit,
        language_code: str | Omit = omit,
        name: str | Omit = omit,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Track:
        """
        Updates the details of an existing Asset Track with the provided Asset ID and
        Track ID.

        Args:
          closed_captions: Indicates the track provides Subtitles for the Deaf or Hard-of-hearing (SDH).

          language_code: The language code of this track. The value must be a valid BCP 47 specification
              compliant value. For example, en for English or en-US for the US version of
              English.

          name: The name of the track containing a human-readable description. This value must
              be unique within each group of `text` or `audio` track types. The HLS manifest
              will associate the `text` or `audio` track with this value. For example, set the
              value to "English" for subtitles text track with `language_code` as en-US. If
              this parameter is not included, Mux will auto-populate a value based on the
              `language_code` value.

          passthrough: Arbitrary user-supplied metadata set for the track either when creating the
              asset or track.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        if not track_id:
            raise ValueError(f"Expected a non-empty value for `track_id` but received {track_id!r}")
        return self._patch(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/tracks/{track_id}", asset_id=asset_id, track_id=track_id),
            body=maybe_transform(
                {
                    "closed_captions": closed_captions,
                    "language_code": language_code,
                    "name": name,
                    "passthrough": passthrough,
                },
                asset_update_track_params.AssetUpdateTrackParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Track]._unwrapper,
            ),
            cast_to=cast(Type[Track], DataWrapper[Track]),
        )


class AsyncAssetsResource(AsyncAPIResource):
    """
    An asset refers to a piece of media content that is stored or is being live streamed through the Mux system. An asset always has a duration and one or more tracks (audio, video, and text data).

    The media content of an asset cannot be updated once created, however an asset can be used to create another asset, and can be modified within that process.
    """

    @cached_property
    def with_raw_response(self) -> AsyncAssetsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAssetsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAssetsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncAssetsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        inputs: Iterable[InputSettingsParam],
        advanced_playback_policies: Iterable[CreatePlaybackIdRequest] | Omit = omit,
        copy_overlays: bool | Omit = omit,
        delivery_profile: Literal["hls_podcast"] | Omit = omit,
        directives: Iterable[DirectiveParam] | Omit = omit,
        encoding_tier: Literal["smart", "baseline", "premium"] | Omit = omit,
        generate_shots: bool | Omit = omit,
        input: Iterable[InputSettingsParam] | Omit = omit,
        master_access: Literal["none", "temporary"] | Omit = omit,
        max_resolution_tier: Literal["1080p", "1440p", "2160p"] | Omit = omit,
        meta: AssetMetadataParam | Omit = omit,
        mp4_support: Literal["none", "standard", "capped-1080p", "audio-only", "audio-only,capped-1080p"] | Omit = omit,
        normalize_audio: bool | Omit = omit,
        passthrough: str | Omit = omit,
        playback_policies: List[PlaybackPolicy] | Omit = omit,
        playback_policy: List[PlaybackPolicy] | Omit = omit,
        static_renditions: Iterable[CreateStaticRenditionRequestParam] | Omit = omit,
        test: bool | Omit = omit,
        video_quality: Literal["basic", "plus", "premium"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Asset:
        """
        Create a new Mux Video asset.

        Args:
          inputs: An array of objects that each describe an input file to be used to create the
              asset. As a shortcut, input can also be a string URL for a file when only one
              input file is used. See `input[].url` for requirements.

          advanced_playback_policies: An array of playback policy objects that you want applied to this asset and
              available through `playback_ids`. `advanced_playback_policies` must be used
              instead of `playback_policies` when creating a DRM playback ID.

          copy_overlays: If the created asset is a clip, this controls whether overlays are copied from
              the source asset.

          delivery_profile: Set this field to `hls_podcast` to ensure we package the HLS output to meet
              Apple's video podcast requirements.

          directives: An array of Mux Robots directives to apply to the asset.

          encoding_tier: This field is deprecated. Please use `video_quality` instead. The encoding tier
              informs the cost, quality, and available platform features for the asset. The
              default encoding tier for an account can be set in the Mux Dashboard.
              [See the video quality guide for more details.](https://docs.mux.com/guides/use-video-quality-levels)

          generate_shots: Whether to perform shot detection on this asset. Shots are only generated for
              video assets and will not be generated for audio-only assets.

          input: Deprecated. Use `inputs` instead, which accepts an identical type.

          master_access: Specify what level (if any) of support for master access. Master access can be
              enabled temporarily for your asset to be downloaded. See the
              [Download your videos guide](https://docs.mux.com/guides/enable-static-mp4-renditions)
              for more information.

          max_resolution_tier: Max resolution tier can be used to control the maximum `resolution_tier` your
              asset is encoded, stored, and streamed at. If not set, this defaults to `1080p`.

          meta: Customer provided metadata about this asset.

              Note: This metadata may be publicly available via the video player. Do not
              include PII or sensitive information.

          mp4_support: Deprecated. See the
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

          normalize_audio: Normalize the audio track loudness level. This parameter is only applicable to
              on-demand (not live) assets.

          passthrough: You can set this field to anything you want. It will be included in the asset
              details and related webhooks. If you're looking for more structured metadata,
              such as `title` or `external_id`, you can use the `meta` object instead. **Max:
              255 characters**.

          playback_policies: An array of playback policy names that you want applied to this asset and
              available through `playback_ids`. Options include:

              - `"public"` (anyone with the playback URL can stream the asset).
              - `"signed"` (an additional access token is required to play the asset).

              If no `playback_policies` are set, the asset will have no playback IDs and will
              therefore not be playable. For simplicity, a single string name can be used in
              place of the array in the case of only one playback policy.

          playback_policy: Deprecated. Use `playback_policies` instead, which accepts an identical type.

          static_renditions: An array of static renditions to create for this asset. You may not enable both
              `static_renditions` and the deprecated `mp4_support`.

          test: Marks the asset as a test asset when the value is set to true. A Test asset can
              help evaluate the Mux Video APIs without incurring any cost. There is no limit
              on number of test assets created. Test asset are watermarked with the Mux logo,
              limited to 10 seconds, deleted after 24 hrs.

          video_quality: The video quality controls the cost, quality, and available platform features
              for the asset. The default video quality for an account can be set in the Mux
              Dashboard. This field replaces the deprecated `encoding_tier` value.
              [See the video quality guide for more details.](https://docs.mux.com/guides/use-video-quality-levels)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/video/v1/assets" if self._client._base_url_overridden else "https://api.mux.com/video/v1/assets",
            body=await async_maybe_transform(
                {
                    "inputs": inputs,
                    "advanced_playback_policies": advanced_playback_policies,
                    "copy_overlays": copy_overlays,
                    "delivery_profile": delivery_profile,
                    "directives": directives,
                    "encoding_tier": encoding_tier,
                    "generate_shots": generate_shots,
                    "input": input,
                    "master_access": master_access,
                    "max_resolution_tier": max_resolution_tier,
                    "meta": meta,
                    "mp4_support": mp4_support,
                    "normalize_audio": normalize_audio,
                    "passthrough": passthrough,
                    "playback_policies": playback_policies,
                    "playback_policy": playback_policy,
                    "static_renditions": static_renditions,
                    "test": test,
                    "video_quality": video_quality,
                },
                asset_create_params.AssetCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Asset]._unwrapper,
            ),
            cast_to=cast(Type[Asset], DataWrapper[Asset]),
        )

    async def retrieve(
        self,
        asset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Asset:
        """Retrieves the details of an asset that has previously been created.

        Supply the
        unique asset ID that was returned from your previous request, and Mux will
        return the corresponding asset information. The same information is returned
        when creating an asset.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}", asset_id=asset_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Asset]._unwrapper,
            ),
            cast_to=cast(Type[Asset], DataWrapper[Asset]),
        )

    async def update(
        self,
        asset_id: str,
        *,
        meta: AssetMetadataParam | Omit = omit,
        passthrough: str | Omit = omit,
        thumbnail_time: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Asset:
        """Updates the details of an existing Asset with the provided Asset ID.

        This API
        currently only supports the `passthrough`, `meta` and `thumbnail_time` fields.

        Args:
          meta: Customer provided metadata about this asset.

              Note: This metadata may be publicly available via the video player. Do not
              include PII or sensitive information.

          passthrough: You can set this field to anything you want. It will be included in the asset
              details and related webhooks. If you're looking for more structured metadata,
              such as `title` or `external_id` , you can use the `meta` object instead. **Max:
              255 characters**. In order to clear this value, the field should be included
              with an empty string value.

          thumbnail_time: The media time within the asset used when a thumbnail without an explicit time
              is requested.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return await self._patch(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}", asset_id=asset_id),
            body=await async_maybe_transform(
                {
                    "meta": meta,
                    "passthrough": passthrough,
                    "thumbnail_time": thumbnail_time,
                },
                asset_update_params.AssetUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Asset]._unwrapper,
            ),
            cast_to=cast(Type[Asset], DataWrapper[Asset]),
        )

    def list(
        self,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        live_stream_id: str | Omit = omit,
        page: int | Omit = omit,
        upload_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Asset, AsyncCursorPage[Asset]]:
        """
        List all Mux assets.

        Args:
          cursor: This parameter is used to request pages beyond the first. You can find the
              cursor value in the `next_cursor` field of paginated responses.

          limit: Number of items to include in the response

          live_stream_id: Filter response to return all the assets for this live stream only

          page: Offset by this many pages, of the size of `limit`

          upload_id: Filter response to return an asset created from this direct upload only

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/video/v1/assets" if self._client._base_url_overridden else "https://api.mux.com/video/v1/assets",
            page=AsyncCursorPage[Asset],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                        "live_stream_id": live_stream_id,
                        "page": page,
                        "upload_id": upload_id,
                    },
                    asset_list_params.AssetListParams,
                ),
            ),
            model=Asset,
        )

    async def delete(
        self,
        asset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes a video asset and all its data.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}", asset_id=asset_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def create_playback_id(
        self,
        asset_id: str,
        *,
        drm_configuration_id: str | Omit = omit,
        policy: PlaybackPolicy | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackId:
        """
        Creates a playback ID that can be used to stream the asset to a viewer.

        Args:
          drm_configuration_id: The DRM configuration used by this playback ID. Must only be set when `policy`
              is set to `drm`.

          policy: - `public` playback IDs are accessible by constructing an HLS URL like
                `https://stream.mux.com/${PLAYBACK_ID}`

              - `signed` playback IDs should be used with tokens
                `https://stream.mux.com/${PLAYBACK_ID}?token={TOKEN}`. See
                [Secure video playback](https://docs.mux.com/guides/secure-video-playback) for
                details about creating tokens.

              - `drm` playback IDs are protected with DRM technologies.
                [See DRM documentation for more details](https://docs.mux.com/guides/protect-videos-with-drm).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return await self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/playback-ids", asset_id=asset_id),
            body=await async_maybe_transform(
                {
                    "drm_configuration_id": drm_configuration_id,
                    "policy": policy,
                },
                asset_create_playback_id_params.AssetCreatePlaybackIdParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackId]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackId], DataWrapper[PlaybackId]),
        )

    async def create_static_rendition(
        self,
        asset_id: str,
        *,
        resolution: Literal["highest", "audio-only", "2160p", "1440p", "1080p", "720p", "540p", "480p", "360p", "270p"],
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> StaticRendition:
        """Creates a static rendition (i.e.

        MP4) for an asset

        Args:
          passthrough: Arbitrary user-supplied metadata set for the static rendition. Max 255
              characters.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return await self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/static-renditions", asset_id=asset_id),
            body=await async_maybe_transform(
                {
                    "resolution": resolution,
                    "passthrough": passthrough,
                },
                asset_create_static_rendition_params.AssetCreateStaticRenditionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[StaticRendition]._unwrapper,
            ),
            cast_to=cast(Type[StaticRendition], DataWrapper[StaticRendition]),
        )

    async def create_track(
        self,
        asset_id: str,
        *,
        language_code: str,
        type: Literal["text", "audio"],
        url: str,
        closed_captions: bool | Omit = omit,
        name: str | Omit = omit,
        passthrough: str | Omit = omit,
        text_type: Literal["subtitles", "chapters"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Track:
        """
        Adds an asset track (for example, subtitles, or an alternate audio track) to an
        asset. Assets must be in the `ready` state before tracks can be added.

        Args:
          language_code: The language code of this track. The value must be a valid BCP 47 specification
              compliant value. For example, en for English or en-US for the US version of
              English.

          url: The URL of the file that Mux should download and use.

              - For `audio` tracks, the URL is the location of the audio file for Mux to
                download, for example an M4A, WAV, or MP3 file. Mux supports most audio file
                formats and codecs, but for fastest processing, you should
                [use standard inputs wherever possible](https://docs.mux.com/guides/minimize-processing-time).
              - For `text` tracks, the URL is the location of subtitle/captions file. Mux
                supports [SubRip Text (SRT)](https://en.wikipedia.org/wiki/SubRip) and
                [Web Video Text Tracks](https://www.w3.org/TR/webvtt1/) formats for ingesting
                Subtitles and Closed Captions.

          closed_captions: Indicates the track provides Subtitles for the Deaf or Hard-of-hearing (SDH).

          name: The name of the track containing a human-readable description. This value must
              be unique within each group of `text` or `audio` track types. The HLS manifest
              will associate the `text` or `audio` track with this value. For example, set the
              value to "English" for subtitles text track with `language_code` as en-US. If
              this parameter is not included, Mux will auto-populate a value based on the
              `language_code` value.

          passthrough: Arbitrary user-supplied metadata set for the track either when creating the
              asset or track.

          text_type: The type of text track. Required when `type` is `text`. Use `subtitles` for
              subtitles and closed captions, or `chapters` for a chapters track.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return await self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/tracks", asset_id=asset_id),
            body=await async_maybe_transform(
                {
                    "language_code": language_code,
                    "type": type,
                    "url": url,
                    "closed_captions": closed_captions,
                    "name": name,
                    "passthrough": passthrough,
                    "text_type": text_type,
                },
                asset_create_track_params.AssetCreateTrackParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Track]._unwrapper,
            ),
            cast_to=cast(Type[Track], DataWrapper[Track]),
        )

    async def delete_playback_id(
        self,
        asset_id: str,
        playback_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes a playback ID, rendering it nonfunctional for viewing an asset's video
        content. Please note that deleting the playback ID removes access to the
        underlying asset; a viewer who started playback before the playback ID was
        deleted may be able to watch the entire video for a limited duration.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/assets/{asset_id}/playback-ids/{playback_id}", asset_id=asset_id, playback_id=playback_id
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def delete_shots(
        self,
        asset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes detected shot boundaries and shot preview images on the asset.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/shots", asset_id=asset_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def delete_static_rendition(
        self,
        asset_id: str,
        static_rendition_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes a single static rendition for an asset

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        if not static_rendition_id:
            raise ValueError(
                f"Expected a non-empty value for `static_rendition_id` but received {static_rendition_id!r}"
            )
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/assets/{asset_id}/static-renditions/{static_rendition_id}",
                asset_id=asset_id,
                static_rendition_id=static_rendition_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def delete_thumbnail_time(
        self,
        asset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Unset the thumbnail time for an asset, returning the thumbnail to default
        behavior

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/thumbnail-time", asset_id=asset_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def delete_track(
        self,
        asset_id: str,
        track_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Removes a text or additional audio track from an asset.

        Neither video nor the
        primary audio track can be removed.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        if not track_id:
            raise ValueError(f"Expected a non-empty value for `track_id` but received {track_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/tracks/{track_id}", asset_id=asset_id, track_id=track_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def generate_shots(
        self,
        asset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AssetShots:
        """
        Generate shot boundaries and shot preview images.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return await self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/shots", asset_id=asset_id),
            body={},
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AssetShots]._unwrapper,
            ),
            cast_to=cast(Type[AssetShots], DataWrapper[AssetShots]),
        )

    async def generate_subtitles(
        self,
        asset_id: str,
        track_id: str,
        *,
        generated_subtitles: Iterable[AssetGeneratedSubtitleSettingsParam],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AssetGenerateSubtitlesResponse:
        """
        Generates subtitles (captions) for a given audio track.
        [See docs for more information.](https://mux.com/docs/guides/add-autogenerated-captions-and-use-transcripts#retroactively-enable-auto-generated-captions)

        Args:
          generated_subtitles: Generate subtitle tracks using automatic speech recognition with this
              configuration.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        if not track_id:
            raise ValueError(f"Expected a non-empty value for `track_id` but received {track_id!r}")
        return await self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/assets/{asset_id}/tracks/{track_id}/generate-subtitles", asset_id=asset_id, track_id=track_id
            ),
            body=await async_maybe_transform(
                {"generated_subtitles": generated_subtitles},
                asset_generate_subtitles_params.AssetGenerateSubtitlesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AssetGenerateSubtitlesResponse]._unwrapper,
            ),
            cast_to=cast(Type[AssetGenerateSubtitlesResponse], DataWrapper[AssetGenerateSubtitlesResponse]),
        )

    async def retrieve_input_info(
        self,
        asset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AssetRetrieveInputInfoResponse:
        """
        Returns a list of the input objects that were used to create the asset along
        with any settings that were applied to each input.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/input-info", asset_id=asset_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AssetRetrieveInputInfoResponse]._unwrapper,
            ),
            cast_to=cast(Type[AssetRetrieveInputInfoResponse], DataWrapper[AssetRetrieveInputInfoResponse]),
        )

    async def retrieve_playback_id(
        self,
        asset_id: str,
        playback_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackId:
        """
        Retrieves information about the specified playback ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/assets/{asset_id}/playback-ids/{playback_id}", asset_id=asset_id, playback_id=playback_id
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackId]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackId], DataWrapper[PlaybackId]),
        )

    async def retrieve_shots(
        self,
        asset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AssetShots:
        """
        Retrieves the shot manifest URL containing shot boundaries and shot preview
        image URLs.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/shots", asset_id=asset_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AssetShots]._unwrapper,
            ),
            cast_to=cast(Type[AssetShots], DataWrapper[AssetShots]),
        )

    async def update_master_access(
        self,
        asset_id: str,
        *,
        master_access: Literal["temporary", "none"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Asset:
        """
        Allows you to add temporary access to the master (highest-quality) version of
        the asset in MP4 format. A URL will be created that can be used to download the
        master version for 24 hours. After 24 hours Master Access will revert to "none".
        This master version is not optimized for web and not meant to be streamed, only
        downloaded for purposes like archiving or editing the video offline.

        Args:
          master_access: Add or remove access to the master version of the video.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return await self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/master-access", asset_id=asset_id),
            body=await async_maybe_transform(
                {"master_access": master_access}, asset_update_master_access_params.AssetUpdateMasterAccessParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Asset]._unwrapper,
            ),
            cast_to=cast(Type[Asset], DataWrapper[Asset]),
        )

    @typing_extensions.deprecated("deprecated")
    async def update_mp4_support(
        self,
        asset_id: str,
        *,
        mp4_support: Literal["standard", "none", "capped-1080p", "audio-only", "audio-only,capped-1080p"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Asset:
        """This method has been deprecated.

        Please see the
        [Static Rendition API](https://www.mux.com/docs/guides/enable-static-mp4-renditions#after-asset-creation).
        Allows you to add or remove mp4 support for assets that were created without it.
        The values supported are `capped-1080p`, `audio-only`,
        `audio-only,capped-1080p`, `standard`(deprecated), and `none`. `none` means that
        an asset _does not_ have mp4 support, so submitting a request with `mp4_support`
        set to `none` will delete the mp4 assets from the asset in question.

        Args:
          mp4_support: Specify what level of support for mp4 playback.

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

              `none` will delete the MP4s from the asset in question.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        return await self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/mp4-support", asset_id=asset_id),
            body=await async_maybe_transform(
                {"mp4_support": mp4_support}, asset_update_mp4_support_params.AssetUpdateMP4SupportParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Asset]._unwrapper,
            ),
            cast_to=cast(Type[Asset], DataWrapper[Asset]),
        )

    async def update_track(
        self,
        asset_id: str,
        track_id: str,
        *,
        closed_captions: bool | Omit = omit,
        language_code: str | Omit = omit,
        name: str | Omit = omit,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Track:
        """
        Updates the details of an existing Asset Track with the provided Asset ID and
        Track ID.

        Args:
          closed_captions: Indicates the track provides Subtitles for the Deaf or Hard-of-hearing (SDH).

          language_code: The language code of this track. The value must be a valid BCP 47 specification
              compliant value. For example, en for English or en-US for the US version of
              English.

          name: The name of the track containing a human-readable description. This value must
              be unique within each group of `text` or `audio` track types. The HLS manifest
              will associate the `text` or `audio` track with this value. For example, set the
              value to "English" for subtitles text track with `language_code` as en-US. If
              this parameter is not included, Mux will auto-populate a value based on the
              `language_code` value.

          passthrough: Arbitrary user-supplied metadata set for the track either when creating the
              asset or track.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not asset_id:
            raise ValueError(f"Expected a non-empty value for `asset_id` but received {asset_id!r}")
        if not track_id:
            raise ValueError(f"Expected a non-empty value for `track_id` but received {track_id!r}")
        return await self._patch(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/assets/{asset_id}/tracks/{track_id}", asset_id=asset_id, track_id=track_id),
            body=await async_maybe_transform(
                {
                    "closed_captions": closed_captions,
                    "language_code": language_code,
                    "name": name,
                    "passthrough": passthrough,
                },
                asset_update_track_params.AssetUpdateTrackParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Track]._unwrapper,
            ),
            cast_to=cast(Type[Track], DataWrapper[Track]),
        )


class AssetsResourceWithRawResponse:
    def __init__(self, assets: AssetsResource) -> None:
        self._assets = assets

        self.create = to_raw_response_wrapper(
            assets.create,
        )
        self.retrieve = to_raw_response_wrapper(
            assets.retrieve,
        )
        self.update = to_raw_response_wrapper(
            assets.update,
        )
        self.list = to_raw_response_wrapper(
            assets.list,
        )
        self.delete = to_raw_response_wrapper(
            assets.delete,
        )
        self.create_playback_id = to_raw_response_wrapper(
            assets.create_playback_id,
        )
        self.create_static_rendition = to_raw_response_wrapper(
            assets.create_static_rendition,
        )
        self.create_track = to_raw_response_wrapper(
            assets.create_track,
        )
        self.delete_playback_id = to_raw_response_wrapper(
            assets.delete_playback_id,
        )
        self.delete_shots = to_raw_response_wrapper(
            assets.delete_shots,
        )
        self.delete_static_rendition = to_raw_response_wrapper(
            assets.delete_static_rendition,
        )
        self.delete_thumbnail_time = to_raw_response_wrapper(
            assets.delete_thumbnail_time,
        )
        self.delete_track = to_raw_response_wrapper(
            assets.delete_track,
        )
        self.generate_shots = to_raw_response_wrapper(
            assets.generate_shots,
        )
        self.generate_subtitles = to_raw_response_wrapper(
            assets.generate_subtitles,
        )
        self.retrieve_input_info = to_raw_response_wrapper(
            assets.retrieve_input_info,
        )
        self.retrieve_playback_id = to_raw_response_wrapper(
            assets.retrieve_playback_id,
        )
        self.retrieve_shots = to_raw_response_wrapper(
            assets.retrieve_shots,
        )
        self.update_master_access = to_raw_response_wrapper(
            assets.update_master_access,
        )
        self.update_mp4_support = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                assets.update_mp4_support,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update_track = to_raw_response_wrapper(
            assets.update_track,
        )


class AsyncAssetsResourceWithRawResponse:
    def __init__(self, assets: AsyncAssetsResource) -> None:
        self._assets = assets

        self.create = async_to_raw_response_wrapper(
            assets.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            assets.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            assets.update,
        )
        self.list = async_to_raw_response_wrapper(
            assets.list,
        )
        self.delete = async_to_raw_response_wrapper(
            assets.delete,
        )
        self.create_playback_id = async_to_raw_response_wrapper(
            assets.create_playback_id,
        )
        self.create_static_rendition = async_to_raw_response_wrapper(
            assets.create_static_rendition,
        )
        self.create_track = async_to_raw_response_wrapper(
            assets.create_track,
        )
        self.delete_playback_id = async_to_raw_response_wrapper(
            assets.delete_playback_id,
        )
        self.delete_shots = async_to_raw_response_wrapper(
            assets.delete_shots,
        )
        self.delete_static_rendition = async_to_raw_response_wrapper(
            assets.delete_static_rendition,
        )
        self.delete_thumbnail_time = async_to_raw_response_wrapper(
            assets.delete_thumbnail_time,
        )
        self.delete_track = async_to_raw_response_wrapper(
            assets.delete_track,
        )
        self.generate_shots = async_to_raw_response_wrapper(
            assets.generate_shots,
        )
        self.generate_subtitles = async_to_raw_response_wrapper(
            assets.generate_subtitles,
        )
        self.retrieve_input_info = async_to_raw_response_wrapper(
            assets.retrieve_input_info,
        )
        self.retrieve_playback_id = async_to_raw_response_wrapper(
            assets.retrieve_playback_id,
        )
        self.retrieve_shots = async_to_raw_response_wrapper(
            assets.retrieve_shots,
        )
        self.update_master_access = async_to_raw_response_wrapper(
            assets.update_master_access,
        )
        self.update_mp4_support = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                assets.update_mp4_support,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update_track = async_to_raw_response_wrapper(
            assets.update_track,
        )


class AssetsResourceWithStreamingResponse:
    def __init__(self, assets: AssetsResource) -> None:
        self._assets = assets

        self.create = to_streamed_response_wrapper(
            assets.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            assets.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            assets.update,
        )
        self.list = to_streamed_response_wrapper(
            assets.list,
        )
        self.delete = to_streamed_response_wrapper(
            assets.delete,
        )
        self.create_playback_id = to_streamed_response_wrapper(
            assets.create_playback_id,
        )
        self.create_static_rendition = to_streamed_response_wrapper(
            assets.create_static_rendition,
        )
        self.create_track = to_streamed_response_wrapper(
            assets.create_track,
        )
        self.delete_playback_id = to_streamed_response_wrapper(
            assets.delete_playback_id,
        )
        self.delete_shots = to_streamed_response_wrapper(
            assets.delete_shots,
        )
        self.delete_static_rendition = to_streamed_response_wrapper(
            assets.delete_static_rendition,
        )
        self.delete_thumbnail_time = to_streamed_response_wrapper(
            assets.delete_thumbnail_time,
        )
        self.delete_track = to_streamed_response_wrapper(
            assets.delete_track,
        )
        self.generate_shots = to_streamed_response_wrapper(
            assets.generate_shots,
        )
        self.generate_subtitles = to_streamed_response_wrapper(
            assets.generate_subtitles,
        )
        self.retrieve_input_info = to_streamed_response_wrapper(
            assets.retrieve_input_info,
        )
        self.retrieve_playback_id = to_streamed_response_wrapper(
            assets.retrieve_playback_id,
        )
        self.retrieve_shots = to_streamed_response_wrapper(
            assets.retrieve_shots,
        )
        self.update_master_access = to_streamed_response_wrapper(
            assets.update_master_access,
        )
        self.update_mp4_support = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                assets.update_mp4_support,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update_track = to_streamed_response_wrapper(
            assets.update_track,
        )


class AsyncAssetsResourceWithStreamingResponse:
    def __init__(self, assets: AsyncAssetsResource) -> None:
        self._assets = assets

        self.create = async_to_streamed_response_wrapper(
            assets.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            assets.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            assets.update,
        )
        self.list = async_to_streamed_response_wrapper(
            assets.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            assets.delete,
        )
        self.create_playback_id = async_to_streamed_response_wrapper(
            assets.create_playback_id,
        )
        self.create_static_rendition = async_to_streamed_response_wrapper(
            assets.create_static_rendition,
        )
        self.create_track = async_to_streamed_response_wrapper(
            assets.create_track,
        )
        self.delete_playback_id = async_to_streamed_response_wrapper(
            assets.delete_playback_id,
        )
        self.delete_shots = async_to_streamed_response_wrapper(
            assets.delete_shots,
        )
        self.delete_static_rendition = async_to_streamed_response_wrapper(
            assets.delete_static_rendition,
        )
        self.delete_thumbnail_time = async_to_streamed_response_wrapper(
            assets.delete_thumbnail_time,
        )
        self.delete_track = async_to_streamed_response_wrapper(
            assets.delete_track,
        )
        self.generate_shots = async_to_streamed_response_wrapper(
            assets.generate_shots,
        )
        self.generate_subtitles = async_to_streamed_response_wrapper(
            assets.generate_subtitles,
        )
        self.retrieve_input_info = async_to_streamed_response_wrapper(
            assets.retrieve_input_info,
        )
        self.retrieve_playback_id = async_to_streamed_response_wrapper(
            assets.retrieve_playback_id,
        )
        self.retrieve_shots = async_to_streamed_response_wrapper(
            assets.retrieve_shots,
        )
        self.update_master_access = async_to_streamed_response_wrapper(
            assets.update_master_access,
        )
        self.update_mp4_support = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                assets.update_mp4_support,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update_track = async_to_streamed_response_wrapper(
            assets.update_track,
        )
