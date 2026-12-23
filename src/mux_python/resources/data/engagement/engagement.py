# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .assets import (
    AssetsResource,
    AsyncAssetsResource,
    AssetsResourceWithRawResponse,
    AsyncAssetsResourceWithRawResponse,
    AssetsResourceWithStreamingResponse,
    AsyncAssetsResourceWithStreamingResponse,
)
from .videos import (
    VideosResource,
    AsyncVideosResource,
    VideosResourceWithRawResponse,
    AsyncVideosResourceWithRawResponse,
    VideosResourceWithStreamingResponse,
    AsyncVideosResourceWithStreamingResponse,
)
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from .playback_ids import (
    PlaybackIdsResource,
    AsyncPlaybackIdsResource,
    PlaybackIdsResourceWithRawResponse,
    AsyncPlaybackIdsResourceWithRawResponse,
    PlaybackIdsResourceWithStreamingResponse,
    AsyncPlaybackIdsResourceWithStreamingResponse,
)

__all__ = ["EngagementResource", "AsyncEngagementResource"]


class EngagementResource(SyncAPIResource):
    @cached_property
    def assets(self) -> AssetsResource:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return AssetsResource(self._client)

    @cached_property
    def playback_ids(self) -> PlaybackIdsResource:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return PlaybackIdsResource(self._client)

    @cached_property
    def videos(self) -> VideosResource:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return VideosResource(self._client)

    @cached_property
    def with_raw_response(self) -> EngagementResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return EngagementResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> EngagementResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return EngagementResourceWithStreamingResponse(self)


class AsyncEngagementResource(AsyncAPIResource):
    @cached_property
    def assets(self) -> AsyncAssetsResource:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return AsyncAssetsResource(self._client)

    @cached_property
    def playback_ids(self) -> AsyncPlaybackIdsResource:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return AsyncPlaybackIdsResource(self._client)

    @cached_property
    def videos(self) -> AsyncVideosResource:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return AsyncVideosResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncEngagementResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncEngagementResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncEngagementResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncEngagementResourceWithStreamingResponse(self)


class EngagementResourceWithRawResponse:
    def __init__(self, engagement: EngagementResource) -> None:
        self._engagement = engagement

    @cached_property
    def assets(self) -> AssetsResourceWithRawResponse:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return AssetsResourceWithRawResponse(self._engagement.assets)

    @cached_property
    def playback_ids(self) -> PlaybackIdsResourceWithRawResponse:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return PlaybackIdsResourceWithRawResponse(self._engagement.playback_ids)

    @cached_property
    def videos(self) -> VideosResourceWithRawResponse:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return VideosResourceWithRawResponse(self._engagement.videos)


class AsyncEngagementResourceWithRawResponse:
    def __init__(self, engagement: AsyncEngagementResource) -> None:
        self._engagement = engagement

    @cached_property
    def assets(self) -> AsyncAssetsResourceWithRawResponse:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return AsyncAssetsResourceWithRawResponse(self._engagement.assets)

    @cached_property
    def playback_ids(self) -> AsyncPlaybackIdsResourceWithRawResponse:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return AsyncPlaybackIdsResourceWithRawResponse(self._engagement.playback_ids)

    @cached_property
    def videos(self) -> AsyncVideosResourceWithRawResponse:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return AsyncVideosResourceWithRawResponse(self._engagement.videos)


class EngagementResourceWithStreamingResponse:
    def __init__(self, engagement: EngagementResource) -> None:
        self._engagement = engagement

    @cached_property
    def assets(self) -> AssetsResourceWithStreamingResponse:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return AssetsResourceWithStreamingResponse(self._engagement.assets)

    @cached_property
    def playback_ids(self) -> PlaybackIdsResourceWithStreamingResponse:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return PlaybackIdsResourceWithStreamingResponse(self._engagement.playback_ids)

    @cached_property
    def videos(self) -> VideosResourceWithStreamingResponse:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return VideosResourceWithStreamingResponse(self._engagement.videos)


class AsyncEngagementResourceWithStreamingResponse:
    def __init__(self, engagement: AsyncEngagementResource) -> None:
        self._engagement = engagement

    @cached_property
    def assets(self) -> AsyncAssetsResourceWithStreamingResponse:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return AsyncAssetsResourceWithStreamingResponse(self._engagement.assets)

    @cached_property
    def playback_ids(self) -> AsyncPlaybackIdsResourceWithStreamingResponse:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return AsyncPlaybackIdsResourceWithStreamingResponse(self._engagement.playback_ids)

    @cached_property
    def videos(self) -> AsyncVideosResourceWithStreamingResponse:
        """
        Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
        """
        return AsyncVideosResourceWithStreamingResponse(self._engagement.videos)
