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
from ....types.robots.jobs import find_key_moment_create_params
from ....types.robots.jobs.find_key_moments_job import FindKeyMomentsJob
from ....types.robots.jobs.find_key_moments_job_parameters_param import FindKeyMomentsJobParametersParam

__all__ = ["FindKeyMomentsResource", "AsyncFindKeyMomentsResource"]


class FindKeyMomentsResource(SyncAPIResource):
    """Identify key moments in a video."""

    @cached_property
    def with_raw_response(self) -> FindKeyMomentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return FindKeyMomentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> FindKeyMomentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return FindKeyMomentsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        parameters: FindKeyMomentsJobParametersParam,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FindKeyMomentsJob:
        """Creates a new job that uses AI to identify key moments in a Mux Video asset.

        Set
        use_shots to true to automatically generate or reuse Mux shots and use visual
        evidence during selection, with transcript evidence incorporated when available;
        otherwise selection uses transcript evidence and the asset must have a caption
        track. Audio-only assets always use transcript evidence and require a caption
        track. Optional output steering can restrict execution to a time scope in
        seconds and guide selection strategy, title style, audience, topic taxonomy, and
        scoring priorities without changing the response schema. Scoped results retain
        absolute timestamps on the original asset timeline. Uses the first ready
        subtitle in asset track order without English preference. Audio-only assets with
        one ready text track lacking subtitle metadata can use that legacy transcript.
        Audio-only analysis requires a caption source; video analysis can proceed
        without automatic captions when the selected mode permits it.

        Args:
          passthrough: Arbitrary string stored with the job and returned in responses. Useful for
              correlating jobs with your own systems.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/robots/v1/jobs/find-key-moments"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/jobs/find-key-moments",
            body=maybe_transform(
                {
                    "parameters": parameters,
                    "passthrough": passthrough,
                },
                find_key_moment_create_params.FindKeyMomentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[FindKeyMomentsJob]._unwrapper,
            ),
            cast_to=cast(Type[FindKeyMomentsJob], DataWrapper[FindKeyMomentsJob]),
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
    ) -> FindKeyMomentsJob:
        """Retrieves the current status and results of a 'find-key-moments' job.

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
            + path_template("/robots/v1/jobs/find-key-moments/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[FindKeyMomentsJob]._unwrapper,
            ),
            cast_to=cast(Type[FindKeyMomentsJob], DataWrapper[FindKeyMomentsJob]),
        )


class AsyncFindKeyMomentsResource(AsyncAPIResource):
    """Identify key moments in a video."""

    @cached_property
    def with_raw_response(self) -> AsyncFindKeyMomentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncFindKeyMomentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncFindKeyMomentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncFindKeyMomentsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        parameters: FindKeyMomentsJobParametersParam,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FindKeyMomentsJob:
        """Creates a new job that uses AI to identify key moments in a Mux Video asset.

        Set
        use_shots to true to automatically generate or reuse Mux shots and use visual
        evidence during selection, with transcript evidence incorporated when available;
        otherwise selection uses transcript evidence and the asset must have a caption
        track. Audio-only assets always use transcript evidence and require a caption
        track. Optional output steering can restrict execution to a time scope in
        seconds and guide selection strategy, title style, audience, topic taxonomy, and
        scoring priorities without changing the response schema. Scoped results retain
        absolute timestamps on the original asset timeline. Uses the first ready
        subtitle in asset track order without English preference. Audio-only assets with
        one ready text track lacking subtitle metadata can use that legacy transcript.
        Audio-only analysis requires a caption source; video analysis can proceed
        without automatic captions when the selected mode permits it.

        Args:
          passthrough: Arbitrary string stored with the job and returned in responses. Useful for
              correlating jobs with your own systems.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/robots/v1/jobs/find-key-moments"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/jobs/find-key-moments",
            body=await async_maybe_transform(
                {
                    "parameters": parameters,
                    "passthrough": passthrough,
                },
                find_key_moment_create_params.FindKeyMomentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[FindKeyMomentsJob]._unwrapper,
            ),
            cast_to=cast(Type[FindKeyMomentsJob], DataWrapper[FindKeyMomentsJob]),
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
    ) -> FindKeyMomentsJob:
        """Retrieves the current status and results of a 'find-key-moments' job.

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
            + path_template("/robots/v1/jobs/find-key-moments/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[FindKeyMomentsJob]._unwrapper,
            ),
            cast_to=cast(Type[FindKeyMomentsJob], DataWrapper[FindKeyMomentsJob]),
        )


class FindKeyMomentsResourceWithRawResponse:
    def __init__(self, find_key_moments: FindKeyMomentsResource) -> None:
        self._find_key_moments = find_key_moments

        self.create = to_raw_response_wrapper(
            find_key_moments.create,
        )
        self.retrieve = to_raw_response_wrapper(
            find_key_moments.retrieve,
        )


class AsyncFindKeyMomentsResourceWithRawResponse:
    def __init__(self, find_key_moments: AsyncFindKeyMomentsResource) -> None:
        self._find_key_moments = find_key_moments

        self.create = async_to_raw_response_wrapper(
            find_key_moments.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            find_key_moments.retrieve,
        )


class FindKeyMomentsResourceWithStreamingResponse:
    def __init__(self, find_key_moments: FindKeyMomentsResource) -> None:
        self._find_key_moments = find_key_moments

        self.create = to_streamed_response_wrapper(
            find_key_moments.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            find_key_moments.retrieve,
        )


class AsyncFindKeyMomentsResourceWithStreamingResponse:
    def __init__(self, find_key_moments: AsyncFindKeyMomentsResource) -> None:
        self._find_key_moments = find_key_moments

        self.create = async_to_streamed_response_wrapper(
            find_key_moments.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            find_key_moments.retrieve,
        )
