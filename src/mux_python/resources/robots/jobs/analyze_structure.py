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
from ....types.robots.jobs import analyze_structure_create_params
from ....types.robots.jobs.analyze_structure_job import AnalyzeStructureJob
from ....types.robots.jobs.analyze_structure_job_parameters_param import AnalyzeStructureJobParametersParam

__all__ = ["AnalyzeStructureResource", "AsyncAnalyzeStructureResource"]


class AnalyzeStructureResource(SyncAPIResource):
    """
    Generate coherent metadata, chapters, scenes, and key moments from shared asset evidence.
    """

    @cached_property
    def with_raw_response(self) -> AnalyzeStructureResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AnalyzeStructureResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AnalyzeStructureResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AnalyzeStructureResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        parameters: AnalyzeStructureJobParametersParam,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AnalyzeStructureJob:
        """
        Creates a job that generates a coherent title, summary, tags, chapters, scenes,
        and key moments from shared evidence for a Mux asset.

        Args:
          passthrough: Arbitrary string stored with the job and returned in responses. Useful for
              correlating jobs with your own systems.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/robots/v1/jobs/analyze-structure"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/jobs/analyze-structure",
            body=maybe_transform(
                {
                    "parameters": parameters,
                    "passthrough": passthrough,
                },
                analyze_structure_create_params.AnalyzeStructureCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AnalyzeStructureJob]._unwrapper,
            ),
            cast_to=cast(Type[AnalyzeStructureJob], DataWrapper[AnalyzeStructureJob]),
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
    ) -> AnalyzeStructureJob:
        """Retrieves the current status and results of an Analyze Structure job.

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
            + path_template("/robots/v1/jobs/analyze-structure/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AnalyzeStructureJob]._unwrapper,
            ),
            cast_to=cast(Type[AnalyzeStructureJob], DataWrapper[AnalyzeStructureJob]),
        )


class AsyncAnalyzeStructureResource(AsyncAPIResource):
    """
    Generate coherent metadata, chapters, scenes, and key moments from shared asset evidence.
    """

    @cached_property
    def with_raw_response(self) -> AsyncAnalyzeStructureResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAnalyzeStructureResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAnalyzeStructureResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncAnalyzeStructureResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        parameters: AnalyzeStructureJobParametersParam,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AnalyzeStructureJob:
        """
        Creates a job that generates a coherent title, summary, tags, chapters, scenes,
        and key moments from shared evidence for a Mux asset.

        Args:
          passthrough: Arbitrary string stored with the job and returned in responses. Useful for
              correlating jobs with your own systems.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/robots/v1/jobs/analyze-structure"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/jobs/analyze-structure",
            body=await async_maybe_transform(
                {
                    "parameters": parameters,
                    "passthrough": passthrough,
                },
                analyze_structure_create_params.AnalyzeStructureCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AnalyzeStructureJob]._unwrapper,
            ),
            cast_to=cast(Type[AnalyzeStructureJob], DataWrapper[AnalyzeStructureJob]),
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
    ) -> AnalyzeStructureJob:
        """Retrieves the current status and results of an Analyze Structure job.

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
            + path_template("/robots/v1/jobs/analyze-structure/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[AnalyzeStructureJob]._unwrapper,
            ),
            cast_to=cast(Type[AnalyzeStructureJob], DataWrapper[AnalyzeStructureJob]),
        )


class AnalyzeStructureResourceWithRawResponse:
    def __init__(self, analyze_structure: AnalyzeStructureResource) -> None:
        self._analyze_structure = analyze_structure

        self.create = to_raw_response_wrapper(
            analyze_structure.create,
        )
        self.retrieve = to_raw_response_wrapper(
            analyze_structure.retrieve,
        )


class AsyncAnalyzeStructureResourceWithRawResponse:
    def __init__(self, analyze_structure: AsyncAnalyzeStructureResource) -> None:
        self._analyze_structure = analyze_structure

        self.create = async_to_raw_response_wrapper(
            analyze_structure.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            analyze_structure.retrieve,
        )


class AnalyzeStructureResourceWithStreamingResponse:
    def __init__(self, analyze_structure: AnalyzeStructureResource) -> None:
        self._analyze_structure = analyze_structure

        self.create = to_streamed_response_wrapper(
            analyze_structure.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            analyze_structure.retrieve,
        )


class AsyncAnalyzeStructureResourceWithStreamingResponse:
    def __init__(self, analyze_structure: AsyncAnalyzeStructureResource) -> None:
        self._analyze_structure = analyze_structure

        self.create = async_to_streamed_response_wrapper(
            analyze_structure.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            analyze_structure.retrieve,
        )
