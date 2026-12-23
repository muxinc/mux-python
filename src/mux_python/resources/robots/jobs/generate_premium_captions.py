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
from ....types.robots.jobs import generate_premium_caption_create_params
from ....types.robots.jobs.generate_premium_captions_job import GeneratePremiumCaptionsJob
from ....types.robots.jobs.generate_premium_captions_job_parameters_param import (
    GeneratePremiumCaptionsJobParametersParam,
)

__all__ = ["GeneratePremiumCaptionsResource", "AsyncGeneratePremiumCaptionsResource"]


class GeneratePremiumCaptionsResource(SyncAPIResource):
    """
    Generate high-quality captions for a Mux asset and upload the result as a text track.
    """

    @cached_property
    def with_raw_response(self) -> GeneratePremiumCaptionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return GeneratePremiumCaptionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> GeneratePremiumCaptionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return GeneratePremiumCaptionsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        parameters: GeneratePremiumCaptionsJobParametersParam,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GeneratePremiumCaptionsJob:
        """
        Creates a new job that generates high-quality captions for a Mux Video asset.

        Args:
          passthrough: Arbitrary string stored with the job and returned in responses. Useful for
              correlating jobs with your own systems.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/robots/v1/jobs/generate-premium-captions"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/jobs/generate-premium-captions",
            body=maybe_transform(
                {
                    "parameters": parameters,
                    "passthrough": passthrough,
                },
                generate_premium_caption_create_params.GeneratePremiumCaptionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GeneratePremiumCaptionsJob]._unwrapper,
            ),
            cast_to=cast(Type[GeneratePremiumCaptionsJob], DataWrapper[GeneratePremiumCaptionsJob]),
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
    ) -> GeneratePremiumCaptionsJob:
        """
        Retrieves the current status and results of a 'generate-premium-captions' job.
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
            + path_template("/robots/v1/jobs/generate-premium-captions/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GeneratePremiumCaptionsJob]._unwrapper,
            ),
            cast_to=cast(Type[GeneratePremiumCaptionsJob], DataWrapper[GeneratePremiumCaptionsJob]),
        )


class AsyncGeneratePremiumCaptionsResource(AsyncAPIResource):
    """
    Generate high-quality captions for a Mux asset and upload the result as a text track.
    """

    @cached_property
    def with_raw_response(self) -> AsyncGeneratePremiumCaptionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncGeneratePremiumCaptionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncGeneratePremiumCaptionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncGeneratePremiumCaptionsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        parameters: GeneratePremiumCaptionsJobParametersParam,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GeneratePremiumCaptionsJob:
        """
        Creates a new job that generates high-quality captions for a Mux Video asset.

        Args:
          passthrough: Arbitrary string stored with the job and returned in responses. Useful for
              correlating jobs with your own systems.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/robots/v1/jobs/generate-premium-captions"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/jobs/generate-premium-captions",
            body=await async_maybe_transform(
                {
                    "parameters": parameters,
                    "passthrough": passthrough,
                },
                generate_premium_caption_create_params.GeneratePremiumCaptionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GeneratePremiumCaptionsJob]._unwrapper,
            ),
            cast_to=cast(Type[GeneratePremiumCaptionsJob], DataWrapper[GeneratePremiumCaptionsJob]),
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
    ) -> GeneratePremiumCaptionsJob:
        """
        Retrieves the current status and results of a 'generate-premium-captions' job.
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
            + path_template("/robots/v1/jobs/generate-premium-captions/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GeneratePremiumCaptionsJob]._unwrapper,
            ),
            cast_to=cast(Type[GeneratePremiumCaptionsJob], DataWrapper[GeneratePremiumCaptionsJob]),
        )


class GeneratePremiumCaptionsResourceWithRawResponse:
    def __init__(self, generate_premium_captions: GeneratePremiumCaptionsResource) -> None:
        self._generate_premium_captions = generate_premium_captions

        self.create = to_raw_response_wrapper(
            generate_premium_captions.create,
        )
        self.retrieve = to_raw_response_wrapper(
            generate_premium_captions.retrieve,
        )


class AsyncGeneratePremiumCaptionsResourceWithRawResponse:
    def __init__(self, generate_premium_captions: AsyncGeneratePremiumCaptionsResource) -> None:
        self._generate_premium_captions = generate_premium_captions

        self.create = async_to_raw_response_wrapper(
            generate_premium_captions.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            generate_premium_captions.retrieve,
        )


class GeneratePremiumCaptionsResourceWithStreamingResponse:
    def __init__(self, generate_premium_captions: GeneratePremiumCaptionsResource) -> None:
        self._generate_premium_captions = generate_premium_captions

        self.create = to_streamed_response_wrapper(
            generate_premium_captions.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            generate_premium_captions.retrieve,
        )


class AsyncGeneratePremiumCaptionsResourceWithStreamingResponse:
    def __init__(self, generate_premium_captions: AsyncGeneratePremiumCaptionsResource) -> None:
        self._generate_premium_captions = generate_premium_captions

        self.create = async_to_streamed_response_wrapper(
            generate_premium_captions.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            generate_premium_captions.retrieve,
        )
