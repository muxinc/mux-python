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
from ...._base_client import make_request_options
from ....types.robots.jobs import find_best_thumbnail_create_params
from ....types.robots.jobs.find_best_thumbnails_job import FindBestThumbnailsJob
from ....types.robots.jobs.find_best_thumbnails_job_parameters_param import FindBestThumbnailsJobParametersParam

__all__ = ["FindBestThumbnailsResource", "AsyncFindBestThumbnailsResource"]


class FindBestThumbnailsResource(SyncAPIResource):
    """
    Sample thumbnails from a Mux Video asset, score them with AI, and select the best thumbnail candidates.
    """

    @cached_property
    def with_raw_response(self) -> FindBestThumbnailsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return FindBestThumbnailsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> FindBestThumbnailsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return FindBestThumbnailsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        parameters: FindBestThumbnailsJobParametersParam,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FindBestThumbnailsJob:
        """
        Creates a new job that samples thumbnails from a Mux Video asset, scores them
        with AI, and selects the best thumbnail candidates. Optional
        output_steering.scope hard-limits sampling to a time window expressed in seconds
        while returned timestamps stay absolute to the asset timeline. Other output
        steering can guide scoring strategy, explicit user intent, audience, and
        campaign style without changing the response schema.

        Args:
          passthrough: Arbitrary string stored with the job and returned in responses. Useful for
              correlating jobs with your own systems.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/robots/v1/jobs/find-best-thumbnails"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/jobs/find-best-thumbnails",
            body=maybe_transform(
                {
                    "parameters": parameters,
                    "passthrough": passthrough,
                },
                find_best_thumbnail_create_params.FindBestThumbnailCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[FindBestThumbnailsJob]._unwrapper,
            ),
            cast_to=cast(Type[FindBestThumbnailsJob], DataWrapper[FindBestThumbnailsJob]),
        )

    def retrieve(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FindBestThumbnailsJob:
        """Retrieves the current status and results of a 'find-best-thumbnails' job.

        Jobs
        are automatically deleted after 30 days.

        Args:
          job_id: Robots job ID returned by job creation or listing (rjob\\__...).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/robots/v1/jobs/find-best-thumbnails/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[FindBestThumbnailsJob]._unwrapper,
            ),
            cast_to=cast(Type[FindBestThumbnailsJob], DataWrapper[FindBestThumbnailsJob]),
        )


class AsyncFindBestThumbnailsResource(AsyncAPIResource):
    """
    Sample thumbnails from a Mux Video asset, score them with AI, and select the best thumbnail candidates.
    """

    @cached_property
    def with_raw_response(self) -> AsyncFindBestThumbnailsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncFindBestThumbnailsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncFindBestThumbnailsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncFindBestThumbnailsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        parameters: FindBestThumbnailsJobParametersParam,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FindBestThumbnailsJob:
        """
        Creates a new job that samples thumbnails from a Mux Video asset, scores them
        with AI, and selects the best thumbnail candidates. Optional
        output_steering.scope hard-limits sampling to a time window expressed in seconds
        while returned timestamps stay absolute to the asset timeline. Other output
        steering can guide scoring strategy, explicit user intent, audience, and
        campaign style without changing the response schema.

        Args:
          passthrough: Arbitrary string stored with the job and returned in responses. Useful for
              correlating jobs with your own systems.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/robots/v1/jobs/find-best-thumbnails"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/jobs/find-best-thumbnails",
            body=await async_maybe_transform(
                {
                    "parameters": parameters,
                    "passthrough": passthrough,
                },
                find_best_thumbnail_create_params.FindBestThumbnailCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[FindBestThumbnailsJob]._unwrapper,
            ),
            cast_to=cast(Type[FindBestThumbnailsJob], DataWrapper[FindBestThumbnailsJob]),
        )

    async def retrieve(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FindBestThumbnailsJob:
        """Retrieves the current status and results of a 'find-best-thumbnails' job.

        Jobs
        are automatically deleted after 30 days.

        Args:
          job_id: Robots job ID returned by job creation or listing (rjob\\__...).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/robots/v1/jobs/find-best-thumbnails/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[FindBestThumbnailsJob]._unwrapper,
            ),
            cast_to=cast(Type[FindBestThumbnailsJob], DataWrapper[FindBestThumbnailsJob]),
        )


class FindBestThumbnailsResourceWithRawResponse:
    def __init__(self, find_best_thumbnails: FindBestThumbnailsResource) -> None:
        self._find_best_thumbnails = find_best_thumbnails

        self.create = to_raw_response_wrapper(
            find_best_thumbnails.create,
        )
        self.retrieve = to_raw_response_wrapper(
            find_best_thumbnails.retrieve,
        )


class AsyncFindBestThumbnailsResourceWithRawResponse:
    def __init__(self, find_best_thumbnails: AsyncFindBestThumbnailsResource) -> None:
        self._find_best_thumbnails = find_best_thumbnails

        self.create = async_to_raw_response_wrapper(
            find_best_thumbnails.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            find_best_thumbnails.retrieve,
        )


class FindBestThumbnailsResourceWithStreamingResponse:
    def __init__(self, find_best_thumbnails: FindBestThumbnailsResource) -> None:
        self._find_best_thumbnails = find_best_thumbnails

        self.create = to_streamed_response_wrapper(
            find_best_thumbnails.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            find_best_thumbnails.retrieve,
        )


class AsyncFindBestThumbnailsResourceWithStreamingResponse:
    def __init__(self, find_best_thumbnails: AsyncFindBestThumbnailsResource) -> None:
        self._find_best_thumbnails = find_best_thumbnails

        self.create = async_to_streamed_response_wrapper(
            find_best_thumbnails.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            find_best_thumbnails.retrieve,
        )
