# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast

import httpx

from ..._types import Body, Query, Headers, NotGiven, not_given
from ..._utils import path_template
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._wrappers import DataWrapper
from ..._base_client import make_request_options
from ...types.video.playback_ids_retrieve_response import PlaybackIdsRetrieveResponse

__all__ = ["PlaybackIdsResource", "AsyncPlaybackIdsResource"]


class PlaybackIdsResource(SyncAPIResource):
    """
    Operations related to the manipulation of playback IDs, through which users are able to stream videos and live streams from Mux.
    """

    @cached_property
    def with_raw_response(self) -> PlaybackIdsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return PlaybackIdsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PlaybackIdsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return PlaybackIdsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        playback_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackIdsRetrieveResponse:
        """
        Retrieves the Identifier of the Asset or Live Stream associated with the
        Playback ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/playback-ids/{playback_id}", playback_id=playback_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackIdsRetrieveResponse]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackIdsRetrieveResponse], DataWrapper[PlaybackIdsRetrieveResponse]),
        )


class AsyncPlaybackIdsResource(AsyncAPIResource):
    """
    Operations related to the manipulation of playback IDs, through which users are able to stream videos and live streams from Mux.
    """

    @cached_property
    def with_raw_response(self) -> AsyncPlaybackIdsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncPlaybackIdsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPlaybackIdsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncPlaybackIdsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        playback_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackIdsRetrieveResponse:
        """
        Retrieves the Identifier of the Asset or Live Stream associated with the
        Playback ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/playback-ids/{playback_id}", playback_id=playback_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackIdsRetrieveResponse]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackIdsRetrieveResponse], DataWrapper[PlaybackIdsRetrieveResponse]),
        )


class PlaybackIdsResourceWithRawResponse:
    def __init__(self, playback_ids: PlaybackIdsResource) -> None:
        self._playback_ids = playback_ids

        self.retrieve = to_raw_response_wrapper(
            playback_ids.retrieve,
        )


class AsyncPlaybackIdsResourceWithRawResponse:
    def __init__(self, playback_ids: AsyncPlaybackIdsResource) -> None:
        self._playback_ids = playback_ids

        self.retrieve = async_to_raw_response_wrapper(
            playback_ids.retrieve,
        )


class PlaybackIdsResourceWithStreamingResponse:
    def __init__(self, playback_ids: PlaybackIdsResource) -> None:
        self._playback_ids = playback_ids

        self.retrieve = to_streamed_response_wrapper(
            playback_ids.retrieve,
        )


class AsyncPlaybackIdsResourceWithStreamingResponse:
    def __init__(self, playback_ids: AsyncPlaybackIdsResource) -> None:
        self._playback_ids = playback_ids

        self.retrieve = async_to_streamed_response_wrapper(
            playback_ids.retrieve,
        )
