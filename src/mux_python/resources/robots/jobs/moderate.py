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
from ....types.robots.jobs import moderate_create_params
from ....types.robots.jobs.moderate_job import ModerateJob
from ....types.robots.jobs.moderate_job_parameters_param import ModerateJobParametersParam

__all__ = ["ModerateResource", "AsyncModerateResource"]


class ModerateResource(SyncAPIResource):
    """Analyze a video for inappropriate content."""

    @cached_property
    def with_raw_response(self) -> ModerateResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return ModerateResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ModerateResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return ModerateResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        parameters: ModerateJobParametersParam,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModerateJob:
        """
        Creates a new job that uses AI to analyze a Mux Video asset for inappropriate
        content. Optional output steering can restrict execution to a time scope in
        seconds.

        Args:
          passthrough: Arbitrary string stored with the job and returned in responses. Useful for
              correlating jobs with your own systems.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/robots/v1/jobs/moderate"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/jobs/moderate",
            body=maybe_transform(
                {
                    "parameters": parameters,
                    "passthrough": passthrough,
                },
                moderate_create_params.ModerateCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[ModerateJob]._unwrapper,
            ),
            cast_to=cast(Type[ModerateJob], DataWrapper[ModerateJob]),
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
    ) -> ModerateJob:
        """Retrieves the current status and results of a 'moderate' job.

        Jobs are
        automatically deleted after 30 days.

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
            + path_template("/robots/v1/jobs/moderate/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[ModerateJob]._unwrapper,
            ),
            cast_to=cast(Type[ModerateJob], DataWrapper[ModerateJob]),
        )


class AsyncModerateResource(AsyncAPIResource):
    """Analyze a video for inappropriate content."""

    @cached_property
    def with_raw_response(self) -> AsyncModerateResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncModerateResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncModerateResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncModerateResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        parameters: ModerateJobParametersParam,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModerateJob:
        """
        Creates a new job that uses AI to analyze a Mux Video asset for inappropriate
        content. Optional output steering can restrict execution to a time scope in
        seconds.

        Args:
          passthrough: Arbitrary string stored with the job and returned in responses. Useful for
              correlating jobs with your own systems.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/robots/v1/jobs/moderate"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/jobs/moderate",
            body=await async_maybe_transform(
                {
                    "parameters": parameters,
                    "passthrough": passthrough,
                },
                moderate_create_params.ModerateCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[ModerateJob]._unwrapper,
            ),
            cast_to=cast(Type[ModerateJob], DataWrapper[ModerateJob]),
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
    ) -> ModerateJob:
        """Retrieves the current status and results of a 'moderate' job.

        Jobs are
        automatically deleted after 30 days.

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
            + path_template("/robots/v1/jobs/moderate/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[ModerateJob]._unwrapper,
            ),
            cast_to=cast(Type[ModerateJob], DataWrapper[ModerateJob]),
        )


class ModerateResourceWithRawResponse:
    def __init__(self, moderate: ModerateResource) -> None:
        self._moderate = moderate

        self.create = to_raw_response_wrapper(
            moderate.create,
        )
        self.retrieve = to_raw_response_wrapper(
            moderate.retrieve,
        )


class AsyncModerateResourceWithRawResponse:
    def __init__(self, moderate: AsyncModerateResource) -> None:
        self._moderate = moderate

        self.create = async_to_raw_response_wrapper(
            moderate.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            moderate.retrieve,
        )


class ModerateResourceWithStreamingResponse:
    def __init__(self, moderate: ModerateResource) -> None:
        self._moderate = moderate

        self.create = to_streamed_response_wrapper(
            moderate.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            moderate.retrieve,
        )


class AsyncModerateResourceWithStreamingResponse:
    def __init__(self, moderate: AsyncModerateResource) -> None:
        self._moderate = moderate

        self.create = async_to_streamed_response_wrapper(
            moderate.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            moderate.retrieve,
        )
