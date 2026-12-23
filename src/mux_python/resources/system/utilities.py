# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast

import httpx

from ..._types import Body, Query, Headers, NotGiven, not_given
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
from ...types.system.utility_whoami_response import UtilityWhoamiResponse

__all__ = ["UtilitiesResource", "AsyncUtilitiesResource"]


class UtilitiesResource(SyncAPIResource):
    """Collection of utility methods for using Mux APIs.

    There's only one thing in here right now, maybe there will be more later.
    """

    @cached_property
    def with_raw_response(self) -> UtilitiesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return UtilitiesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> UtilitiesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return UtilitiesResourceWithStreamingResponse(self)

    def whoami(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UtilityWhoamiResponse:
        """
        Retrieve information about your current access token, including organization,
        environment, and permissions. Note that this can only be access with an access
        token, and _all_ access tokens can access this route, regardless of what
        permissions they have assigned.
        """
        return self._get(
            "/system/v1/whoami" if self._client._base_url_overridden else "https://api.mux.com/system/v1/whoami",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[UtilityWhoamiResponse]._unwrapper,
            ),
            cast_to=cast(Type[UtilityWhoamiResponse], DataWrapper[UtilityWhoamiResponse]),
        )


class AsyncUtilitiesResource(AsyncAPIResource):
    """Collection of utility methods for using Mux APIs.

    There's only one thing in here right now, maybe there will be more later.
    """

    @cached_property
    def with_raw_response(self) -> AsyncUtilitiesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncUtilitiesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncUtilitiesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncUtilitiesResourceWithStreamingResponse(self)

    async def whoami(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UtilityWhoamiResponse:
        """
        Retrieve information about your current access token, including organization,
        environment, and permissions. Note that this can only be access with an access
        token, and _all_ access tokens can access this route, regardless of what
        permissions they have assigned.
        """
        return await self._get(
            "/system/v1/whoami" if self._client._base_url_overridden else "https://api.mux.com/system/v1/whoami",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[UtilityWhoamiResponse]._unwrapper,
            ),
            cast_to=cast(Type[UtilityWhoamiResponse], DataWrapper[UtilityWhoamiResponse]),
        )


class UtilitiesResourceWithRawResponse:
    def __init__(self, utilities: UtilitiesResource) -> None:
        self._utilities = utilities

        self.whoami = to_raw_response_wrapper(
            utilities.whoami,
        )


class AsyncUtilitiesResourceWithRawResponse:
    def __init__(self, utilities: AsyncUtilitiesResource) -> None:
        self._utilities = utilities

        self.whoami = async_to_raw_response_wrapper(
            utilities.whoami,
        )


class UtilitiesResourceWithStreamingResponse:
    def __init__(self, utilities: UtilitiesResource) -> None:
        self._utilities = utilities

        self.whoami = to_streamed_response_wrapper(
            utilities.whoami,
        )


class AsyncUtilitiesResourceWithStreamingResponse:
    def __init__(self, utilities: AsyncUtilitiesResource) -> None:
        self._utilities = utilities

        self.whoami = async_to_streamed_response_wrapper(
            utilities.whoami,
        )
