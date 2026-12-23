# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncPageWithTimeframe, AsyncPageWithTimeframe
from ...types.video import delivery_usage_list_params
from ..._base_client import AsyncPaginator, make_request_options
from ...types.video.delivery_report import DeliveryReport

__all__ = ["DeliveryUsageResource", "AsyncDeliveryUsageResource"]


class DeliveryUsageResource(SyncAPIResource):
    """
    The Delivery Usage API allows you to get delivery/streaming usage details for each asset and across all assets. Delivery usage details are aggregated every hour at the top of the hour and can be requested for a specified time window within the last 90 days starting at 12 hours prior to when the request is made.

    Assets are ordered by delivery usage starting with the one with the highest usage. Only assets with delivery usage greater than 0 seconds are returned in the response.
    """

    @cached_property
    def with_raw_response(self) -> DeliveryUsageResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return DeliveryUsageResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DeliveryUsageResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return DeliveryUsageResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        asset_id: str | Omit = omit,
        limit: int | Omit = omit,
        live_stream_id: str | Omit = omit,
        page: int | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncPageWithTimeframe[DeliveryReport]:
        """
        Returns a list of delivery usage records and their associated Asset IDs or Live
        Stream IDs.

        Args:
          asset_id: Filter response to return delivery usage for this asset only. You cannot specify
              both the `asset_id` and `live_stream_id` parameters together.

          limit: Number of items to include in the response

          live_stream_id: Filter response to return delivery usage for assets for this live stream. You
              cannot specify both the `asset_id` and `live_stream_id` parameters together.

          page: Offset by this many pages, of the size of `limit`

          timeframe: Time window to get delivery usage information. timeframe[0] indicates the start
              time, timeframe[1] indicates the end time in seconds since the Unix epoch.
              Default time window is 1 hour representing usage from 13th to 12th hour from
              when the request is made.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/video/v1/delivery-usage"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/delivery-usage",
            page=SyncPageWithTimeframe[DeliveryReport],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "asset_id": asset_id,
                        "limit": limit,
                        "live_stream_id": live_stream_id,
                        "page": page,
                        "timeframe": timeframe,
                    },
                    delivery_usage_list_params.DeliveryUsageListParams,
                ),
            ),
            model=DeliveryReport,
        )


class AsyncDeliveryUsageResource(AsyncAPIResource):
    """
    The Delivery Usage API allows you to get delivery/streaming usage details for each asset and across all assets. Delivery usage details are aggregated every hour at the top of the hour and can be requested for a specified time window within the last 90 days starting at 12 hours prior to when the request is made.

    Assets are ordered by delivery usage starting with the one with the highest usage. Only assets with delivery usage greater than 0 seconds are returned in the response.
    """

    @cached_property
    def with_raw_response(self) -> AsyncDeliveryUsageResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncDeliveryUsageResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDeliveryUsageResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncDeliveryUsageResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        asset_id: str | Omit = omit,
        limit: int | Omit = omit,
        live_stream_id: str | Omit = omit,
        page: int | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[DeliveryReport, AsyncPageWithTimeframe[DeliveryReport]]:
        """
        Returns a list of delivery usage records and their associated Asset IDs or Live
        Stream IDs.

        Args:
          asset_id: Filter response to return delivery usage for this asset only. You cannot specify
              both the `asset_id` and `live_stream_id` parameters together.

          limit: Number of items to include in the response

          live_stream_id: Filter response to return delivery usage for assets for this live stream. You
              cannot specify both the `asset_id` and `live_stream_id` parameters together.

          page: Offset by this many pages, of the size of `limit`

          timeframe: Time window to get delivery usage information. timeframe[0] indicates the start
              time, timeframe[1] indicates the end time in seconds since the Unix epoch.
              Default time window is 1 hour representing usage from 13th to 12th hour from
              when the request is made.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/video/v1/delivery-usage"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/delivery-usage",
            page=AsyncPageWithTimeframe[DeliveryReport],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "asset_id": asset_id,
                        "limit": limit,
                        "live_stream_id": live_stream_id,
                        "page": page,
                        "timeframe": timeframe,
                    },
                    delivery_usage_list_params.DeliveryUsageListParams,
                ),
            ),
            model=DeliveryReport,
        )


class DeliveryUsageResourceWithRawResponse:
    def __init__(self, delivery_usage: DeliveryUsageResource) -> None:
        self._delivery_usage = delivery_usage

        self.list = to_raw_response_wrapper(
            delivery_usage.list,
        )


class AsyncDeliveryUsageResourceWithRawResponse:
    def __init__(self, delivery_usage: AsyncDeliveryUsageResource) -> None:
        self._delivery_usage = delivery_usage

        self.list = async_to_raw_response_wrapper(
            delivery_usage.list,
        )


class DeliveryUsageResourceWithStreamingResponse:
    def __init__(self, delivery_usage: DeliveryUsageResource) -> None:
        self._delivery_usage = delivery_usage

        self.list = to_streamed_response_wrapper(
            delivery_usage.list,
        )


class AsyncDeliveryUsageResourceWithStreamingResponse:
    def __init__(self, delivery_usage: AsyncDeliveryUsageResource) -> None:
        self._delivery_usage = delivery_usage

        self.list = async_to_streamed_response_wrapper(
            delivery_usage.list,
        )
