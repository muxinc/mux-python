# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...types.data import error_list_params
from ..._base_client import make_request_options
from ...types.data.errors_response import ErrorsResponse

__all__ = ["ErrorsResource", "AsyncErrorsResource"]


class ErrorsResource(SyncAPIResource):
    """Playback errors are tracked and aggregated by Mux Data.

    Errors can be listed by the API, which contains data about the error code, message, and how often the error occurred.
    """

    @cached_property
    def with_raw_response(self) -> ErrorsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return ErrorsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ErrorsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return ErrorsResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ErrorsResponse:
        """Returns a list of errors.

        Args:
          filters: Filter results using key:value pairs.

        Must be provided as an array query string
              parameter.

              **Basic filtering:**

              - `filters[]=dimension:value` - Include rows where dimension equals value
              - `filters[]=!dimension:value` - Exclude rows where dimension equals value

              **For trace dimensions (like video_cdn_trace):**

              - `filters[]=+dimension:value` - Include rows where trace contains value
              - `filters[]=-dimension:value` - Exclude rows where trace contains value
              - `filters[]=dimension:[value1,value2]` - Exact trace match

              **Examples:**

              - `filters[]=country:US` - US views only
              - `filters[]=+video_cdn_trace:fastly` - Views using Fastly CDN

          metric_filters: Limit the results to rows that match inequality conditions from provided metric
              comparison clauses. Must be provided as an array query string parameter.

              Possible filterable metrics are the same as the set of metric ids, with the
              exceptions of `exits_before_video_start`, `unique_viewers`,
              `video_startup_failure_percentage`, `view_dropped_percentage`, and `views`.

              Example:

              - `metric_filters[]=aggregate_startup_time>=1000`

          timeframe: Timeframe window to limit results by. Must be provided as an array query string
              parameter (e.g. timeframe[]=).

              Accepted formats are...

              - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
              - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/data/v1/errors" if self._client._base_url_overridden else "https://api.mux.com/data/v1/errors",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filters": filters,
                        "metric_filters": metric_filters,
                        "timeframe": timeframe,
                    },
                    error_list_params.ErrorListParams,
                ),
            ),
            cast_to=ErrorsResponse,
        )


class AsyncErrorsResource(AsyncAPIResource):
    """Playback errors are tracked and aggregated by Mux Data.

    Errors can be listed by the API, which contains data about the error code, message, and how often the error occurred.
    """

    @cached_property
    def with_raw_response(self) -> AsyncErrorsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncErrorsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncErrorsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncErrorsResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ErrorsResponse:
        """Returns a list of errors.

        Args:
          filters: Filter results using key:value pairs.

        Must be provided as an array query string
              parameter.

              **Basic filtering:**

              - `filters[]=dimension:value` - Include rows where dimension equals value
              - `filters[]=!dimension:value` - Exclude rows where dimension equals value

              **For trace dimensions (like video_cdn_trace):**

              - `filters[]=+dimension:value` - Include rows where trace contains value
              - `filters[]=-dimension:value` - Exclude rows where trace contains value
              - `filters[]=dimension:[value1,value2]` - Exact trace match

              **Examples:**

              - `filters[]=country:US` - US views only
              - `filters[]=+video_cdn_trace:fastly` - Views using Fastly CDN

          metric_filters: Limit the results to rows that match inequality conditions from provided metric
              comparison clauses. Must be provided as an array query string parameter.

              Possible filterable metrics are the same as the set of metric ids, with the
              exceptions of `exits_before_video_start`, `unique_viewers`,
              `video_startup_failure_percentage`, `view_dropped_percentage`, and `views`.

              Example:

              - `metric_filters[]=aggregate_startup_time>=1000`

          timeframe: Timeframe window to limit results by. Must be provided as an array query string
              parameter (e.g. timeframe[]=).

              Accepted formats are...

              - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
              - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/data/v1/errors" if self._client._base_url_overridden else "https://api.mux.com/data/v1/errors",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "filters": filters,
                        "metric_filters": metric_filters,
                        "timeframe": timeframe,
                    },
                    error_list_params.ErrorListParams,
                ),
            ),
            cast_to=ErrorsResponse,
        )


class ErrorsResourceWithRawResponse:
    def __init__(self, errors: ErrorsResource) -> None:
        self._errors = errors

        self.list = to_raw_response_wrapper(
            errors.list,
        )


class AsyncErrorsResourceWithRawResponse:
    def __init__(self, errors: AsyncErrorsResource) -> None:
        self._errors = errors

        self.list = async_to_raw_response_wrapper(
            errors.list,
        )


class ErrorsResourceWithStreamingResponse:
    def __init__(self, errors: ErrorsResource) -> None:
        self._errors = errors

        self.list = to_streamed_response_wrapper(
            errors.list,
        )


class AsyncErrorsResourceWithStreamingResponse:
    def __init__(self, errors: AsyncErrorsResource) -> None:
        self._errors = errors

        self.list = async_to_streamed_response_wrapper(
            errors.list,
        )
