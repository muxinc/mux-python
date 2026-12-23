# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import path_template, maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._wrappers import DataWrapper
from ....pagination import SyncBasePage, AsyncBasePage
from ...._base_client import AsyncPaginator, make_request_options
from ....types.robots.directives import run_list_params, run_create_params
from ....types.robots.directives.directive_run import DirectiveRun

__all__ = ["RunsResource", "AsyncRunsResource"]


class RunsResource(SyncAPIResource):
    """
    Define which Robots workflows should run against Mux assets, and under what conditions.
    """

    @cached_property
    def with_raw_response(self) -> RunsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return RunsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> RunsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return RunsResourceWithStreamingResponse(self)

    def create(
        self,
        directive_id: str,
        *,
        asset_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DirectiveRun:
        """Starts a v1 run for a v1 directive.

        A directive owned by v0 returns 404.

        Args:
          directive_id: Directive ID returned by directive creation or listing (drv\\__...).

          asset_id: The bare Mux asset ID to run the directive against, as returned by the Mux Video
              API.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not directive_id:
            raise ValueError(f"Expected a non-empty value for `directive_id` but received {directive_id!r}")
        return self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/robots/v1/directives/{directive_id}/runs", directive_id=directive_id),
            body=maybe_transform({"asset_id": asset_id}, run_create_params.RunCreateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[DirectiveRun]._unwrapper,
            ),
            cast_to=cast(Type[DirectiveRun], DataWrapper[DirectiveRun]),
        )

    def retrieve(
        self,
        directive_id: str,
        run_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DirectiveRun:
        """Retrieves the status, node states, and outcome of a specific directive run.

        Runs
        are retained for 30 days.

        Args:
          directive_id: Directive ID returned by directive creation or listing (drv\\__...).

          run_id: Run ID returned by directive run creation or listing (drvrun\\__...).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not directive_id:
            raise ValueError(f"Expected a non-empty value for `directive_id` but received {directive_id!r}")
        if not run_id:
            raise ValueError(f"Expected a non-empty value for `run_id` but received {run_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/robots/v1/directives/{directive_id}/runs/{run_id}", directive_id=directive_id, run_id=run_id
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[DirectiveRun]._unwrapper,
            ),
            cast_to=cast(Type[DirectiveRun], DataWrapper[DirectiveRun]),
        )

    def list(
        self,
        directive_id: str,
        *,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncBasePage[DirectiveRun]:
        """Returns a paginated list of runs for a directive, newest first.

        Runs are
        retained for 30 days.

        Args:
          directive_id: Directive ID returned by directive creation or listing (drv\\__...).

          limit: Maximum number of results to return (default 25, max 100).

          page: Page number, 1-indexed (default 1).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not directive_id:
            raise ValueError(f"Expected a non-empty value for `directive_id` but received {directive_id!r}")
        return self._get_api_list(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/robots/v1/directives/{directive_id}/runs", directive_id=directive_id),
            page=SyncBasePage[DirectiveRun],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "page": page,
                    },
                    run_list_params.RunListParams,
                ),
            ),
            model=DirectiveRun,
        )


class AsyncRunsResource(AsyncAPIResource):
    """
    Define which Robots workflows should run against Mux assets, and under what conditions.
    """

    @cached_property
    def with_raw_response(self) -> AsyncRunsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncRunsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncRunsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncRunsResourceWithStreamingResponse(self)

    async def create(
        self,
        directive_id: str,
        *,
        asset_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DirectiveRun:
        """Starts a v1 run for a v1 directive.

        A directive owned by v0 returns 404.

        Args:
          directive_id: Directive ID returned by directive creation or listing (drv\\__...).

          asset_id: The bare Mux asset ID to run the directive against, as returned by the Mux Video
              API.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not directive_id:
            raise ValueError(f"Expected a non-empty value for `directive_id` but received {directive_id!r}")
        return await self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/robots/v1/directives/{directive_id}/runs", directive_id=directive_id),
            body=await async_maybe_transform({"asset_id": asset_id}, run_create_params.RunCreateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[DirectiveRun]._unwrapper,
            ),
            cast_to=cast(Type[DirectiveRun], DataWrapper[DirectiveRun]),
        )

    async def retrieve(
        self,
        directive_id: str,
        run_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DirectiveRun:
        """Retrieves the status, node states, and outcome of a specific directive run.

        Runs
        are retained for 30 days.

        Args:
          directive_id: Directive ID returned by directive creation or listing (drv\\__...).

          run_id: Run ID returned by directive run creation or listing (drvrun\\__...).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not directive_id:
            raise ValueError(f"Expected a non-empty value for `directive_id` but received {directive_id!r}")
        if not run_id:
            raise ValueError(f"Expected a non-empty value for `run_id` but received {run_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/robots/v1/directives/{directive_id}/runs/{run_id}", directive_id=directive_id, run_id=run_id
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[DirectiveRun]._unwrapper,
            ),
            cast_to=cast(Type[DirectiveRun], DataWrapper[DirectiveRun]),
        )

    def list(
        self,
        directive_id: str,
        *,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[DirectiveRun, AsyncBasePage[DirectiveRun]]:
        """Returns a paginated list of runs for a directive, newest first.

        Runs are
        retained for 30 days.

        Args:
          directive_id: Directive ID returned by directive creation or listing (drv\\__...).

          limit: Maximum number of results to return (default 25, max 100).

          page: Page number, 1-indexed (default 1).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not directive_id:
            raise ValueError(f"Expected a non-empty value for `directive_id` but received {directive_id!r}")
        return self._get_api_list(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/robots/v1/directives/{directive_id}/runs", directive_id=directive_id),
            page=AsyncBasePage[DirectiveRun],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "page": page,
                    },
                    run_list_params.RunListParams,
                ),
            ),
            model=DirectiveRun,
        )


class RunsResourceWithRawResponse:
    def __init__(self, runs: RunsResource) -> None:
        self._runs = runs

        self.create = to_raw_response_wrapper(
            runs.create,
        )
        self.retrieve = to_raw_response_wrapper(
            runs.retrieve,
        )
        self.list = to_raw_response_wrapper(
            runs.list,
        )


class AsyncRunsResourceWithRawResponse:
    def __init__(self, runs: AsyncRunsResource) -> None:
        self._runs = runs

        self.create = async_to_raw_response_wrapper(
            runs.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            runs.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            runs.list,
        )


class RunsResourceWithStreamingResponse:
    def __init__(self, runs: RunsResource) -> None:
        self._runs = runs

        self.create = to_streamed_response_wrapper(
            runs.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            runs.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            runs.list,
        )


class AsyncRunsResourceWithStreamingResponse:
    def __init__(self, runs: AsyncRunsResource) -> None:
        self._runs = runs

        self.create = async_to_streamed_response_wrapper(
            runs.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            runs.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            runs.list,
        )
