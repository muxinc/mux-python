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
from ..._base_client import make_request_options
from ...types.system import usage_export_list_params
from ...types.system.usage_exports_response import UsageExportsResponse

__all__ = ["UsageExportsResource", "AsyncUsageExportsResource"]


class UsageExportsResource(SyncAPIResource):
    """
    Usage Exports provide programmatic access to your organization's billing usage data. The Usage Exports feature must be enabled for your organization in the Mux Dashboard under **Usage > Exports**.
    """

    @cached_property
    def with_raw_response(self) -> UsageExportsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return UsageExportsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> UsageExportsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return UsageExportsResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        download_url_ttl: int | Omit = omit,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UsageExportsResponse:
        """
        Lists available billing usage exports for your organization along with
        pre-signed download URLs, sorted newest first. CSVs are available for dates
        between 400 days ago and yesterday.

        Args:
          download_url_ttl: Lifetime in seconds for the pre-signed download URL.

          limit: Number of items to include in the response

          page: Offset by this many pages, of the size of `limit`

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
            "/system/v1/usage/exports"
            if self._client._base_url_overridden
            else "https://api.mux.com/system/v1/usage/exports",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "download_url_ttl": download_url_ttl,
                        "limit": limit,
                        "page": page,
                        "timeframe": timeframe,
                    },
                    usage_export_list_params.UsageExportListParams,
                ),
            ),
            cast_to=UsageExportsResponse,
        )


class AsyncUsageExportsResource(AsyncAPIResource):
    """
    Usage Exports provide programmatic access to your organization's billing usage data. The Usage Exports feature must be enabled for your organization in the Mux Dashboard under **Usage > Exports**.
    """

    @cached_property
    def with_raw_response(self) -> AsyncUsageExportsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncUsageExportsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncUsageExportsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncUsageExportsResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        download_url_ttl: int | Omit = omit,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UsageExportsResponse:
        """
        Lists available billing usage exports for your organization along with
        pre-signed download URLs, sorted newest first. CSVs are available for dates
        between 400 days ago and yesterday.

        Args:
          download_url_ttl: Lifetime in seconds for the pre-signed download URL.

          limit: Number of items to include in the response

          page: Offset by this many pages, of the size of `limit`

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
            "/system/v1/usage/exports"
            if self._client._base_url_overridden
            else "https://api.mux.com/system/v1/usage/exports",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "download_url_ttl": download_url_ttl,
                        "limit": limit,
                        "page": page,
                        "timeframe": timeframe,
                    },
                    usage_export_list_params.UsageExportListParams,
                ),
            ),
            cast_to=UsageExportsResponse,
        )


class UsageExportsResourceWithRawResponse:
    def __init__(self, usage_exports: UsageExportsResource) -> None:
        self._usage_exports = usage_exports

        self.list = to_raw_response_wrapper(
            usage_exports.list,
        )


class AsyncUsageExportsResourceWithRawResponse:
    def __init__(self, usage_exports: AsyncUsageExportsResource) -> None:
        self._usage_exports = usage_exports

        self.list = async_to_raw_response_wrapper(
            usage_exports.list,
        )


class UsageExportsResourceWithStreamingResponse:
    def __init__(self, usage_exports: UsageExportsResource) -> None:
        self._usage_exports = usage_exports

        self.list = to_streamed_response_wrapper(
            usage_exports.list,
        )


class AsyncUsageExportsResourceWithStreamingResponse:
    def __init__(self, usage_exports: AsyncUsageExportsResource) -> None:
        self._usage_exports = usage_exports

        self.list = async_to_streamed_response_wrapper(
            usage_exports.list,
        )
