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
from ....types.robots.jobs import generate_engagement_insight_create_params
from ....types.robots.jobs.generate_engagement_insights_job import GenerateEngagementInsightsJob
from ....types.robots.jobs.generate_engagement_insights_job_parameters_param import (
    GenerateEngagementInsightsJobParametersParam,
)

__all__ = ["GenerateEngagementInsightsResource", "AsyncGenerateEngagementInsightsResource"]


class GenerateEngagementInsightsResource(SyncAPIResource):
    """
    Analyze viewer engagement patterns to identify high and low engagement moments with AI-powered insights.
    """

    @cached_property
    def with_raw_response(self) -> GenerateEngagementInsightsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return GenerateEngagementInsightsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> GenerateEngagementInsightsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return GenerateEngagementInsightsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        parameters: GenerateEngagementInsightsJobParametersParam,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GenerateEngagementInsightsJob:
        """
        Creates a new job that uses AI to analyze viewer engagement patterns and
        generate insights for a Mux Video asset. Uses the first ready subtitle in asset
        track order without English preference. Audio-only assets with one ready text
        track lacking subtitle metadata can use that legacy transcript. Caption evidence
        is optional, including for audio-only assets without captions.

        Args:
          passthrough: Arbitrary string stored with the job and returned in responses. Useful for
              correlating jobs with your own systems.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/robots/v1/jobs/generate-engagement-insights"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/jobs/generate-engagement-insights",
            body=maybe_transform(
                {
                    "parameters": parameters,
                    "passthrough": passthrough,
                },
                generate_engagement_insight_create_params.GenerateEngagementInsightCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateEngagementInsightsJob]._unwrapper,
            ),
            cast_to=cast(Type[GenerateEngagementInsightsJob], DataWrapper[GenerateEngagementInsightsJob]),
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
    ) -> GenerateEngagementInsightsJob:
        """Retrieves the current status and results of a 'generate-engagement-insights'
        job.

        Jobs are automatically deleted after 30 days.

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
            + path_template("/robots/v1/jobs/generate-engagement-insights/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateEngagementInsightsJob]._unwrapper,
            ),
            cast_to=cast(Type[GenerateEngagementInsightsJob], DataWrapper[GenerateEngagementInsightsJob]),
        )


class AsyncGenerateEngagementInsightsResource(AsyncAPIResource):
    """
    Analyze viewer engagement patterns to identify high and low engagement moments with AI-powered insights.
    """

    @cached_property
    def with_raw_response(self) -> AsyncGenerateEngagementInsightsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncGenerateEngagementInsightsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncGenerateEngagementInsightsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncGenerateEngagementInsightsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        parameters: GenerateEngagementInsightsJobParametersParam,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GenerateEngagementInsightsJob:
        """
        Creates a new job that uses AI to analyze viewer engagement patterns and
        generate insights for a Mux Video asset. Uses the first ready subtitle in asset
        track order without English preference. Audio-only assets with one ready text
        track lacking subtitle metadata can use that legacy transcript. Caption evidence
        is optional, including for audio-only assets without captions.

        Args:
          passthrough: Arbitrary string stored with the job and returned in responses. Useful for
              correlating jobs with your own systems.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/robots/v1/jobs/generate-engagement-insights"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/jobs/generate-engagement-insights",
            body=await async_maybe_transform(
                {
                    "parameters": parameters,
                    "passthrough": passthrough,
                },
                generate_engagement_insight_create_params.GenerateEngagementInsightCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateEngagementInsightsJob]._unwrapper,
            ),
            cast_to=cast(Type[GenerateEngagementInsightsJob], DataWrapper[GenerateEngagementInsightsJob]),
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
    ) -> GenerateEngagementInsightsJob:
        """Retrieves the current status and results of a 'generate-engagement-insights'
        job.

        Jobs are automatically deleted after 30 days.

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
            + path_template("/robots/v1/jobs/generate-engagement-insights/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateEngagementInsightsJob]._unwrapper,
            ),
            cast_to=cast(Type[GenerateEngagementInsightsJob], DataWrapper[GenerateEngagementInsightsJob]),
        )


class GenerateEngagementInsightsResourceWithRawResponse:
    def __init__(self, generate_engagement_insights: GenerateEngagementInsightsResource) -> None:
        self._generate_engagement_insights = generate_engagement_insights

        self.create = to_raw_response_wrapper(
            generate_engagement_insights.create,
        )
        self.retrieve = to_raw_response_wrapper(
            generate_engagement_insights.retrieve,
        )


class AsyncGenerateEngagementInsightsResourceWithRawResponse:
    def __init__(self, generate_engagement_insights: AsyncGenerateEngagementInsightsResource) -> None:
        self._generate_engagement_insights = generate_engagement_insights

        self.create = async_to_raw_response_wrapper(
            generate_engagement_insights.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            generate_engagement_insights.retrieve,
        )


class GenerateEngagementInsightsResourceWithStreamingResponse:
    def __init__(self, generate_engagement_insights: GenerateEngagementInsightsResource) -> None:
        self._generate_engagement_insights = generate_engagement_insights

        self.create = to_streamed_response_wrapper(
            generate_engagement_insights.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            generate_engagement_insights.retrieve,
        )


class AsyncGenerateEngagementInsightsResourceWithStreamingResponse:
    def __init__(self, generate_engagement_insights: AsyncGenerateEngagementInsightsResource) -> None:
        self._generate_engagement_insights = generate_engagement_insights

        self.create = async_to_streamed_response_wrapper(
            generate_engagement_insights.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            generate_engagement_insights.retrieve,
        )
