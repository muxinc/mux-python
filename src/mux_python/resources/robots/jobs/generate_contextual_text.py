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
from ....types.robots.jobs import generate_contextual_text_create_params
from ....types.robots.jobs.generate_contextual_text_job import GenerateContextualTextJob
from ....types.robots.jobs.generate_contextual_text_job_parameters_param import GenerateContextualTextJobParametersParam

__all__ = ["GenerateContextualTextResource", "AsyncGenerateContextualTextResource"]


class GenerateContextualTextResource(SyncAPIResource):
    """
    Generate text, such as social posts and blog posts, grounded in a video or audio asset.
    """

    @cached_property
    def with_raw_response(self) -> GenerateContextualTextResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return GenerateContextualTextResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> GenerateContextualTextResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return GenerateContextualTextResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        parameters: GenerateContextualTextJobParametersParam,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GenerateContextualTextJob:
        """
        Generates customizable text, such as social posts, blog posts, and newsletter
        entries, from a Mux video or audio asset. Describe each piece of text you want
        as an artifact, and request named variants to get several versions of the whole
        set. Optional output steering limits the time range used and guides audience,
        voice, call to action, and brand terminology.

        Args:
          passthrough: Arbitrary string stored with the job and returned in responses. Useful for
              correlating jobs with your own systems.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/robots/v1/jobs/generate-contextual-text"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/jobs/generate-contextual-text",
            body=maybe_transform(
                {
                    "parameters": parameters,
                    "passthrough": passthrough,
                },
                generate_contextual_text_create_params.GenerateContextualTextCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateContextualTextJob]._unwrapper,
            ),
            cast_to=cast(Type[GenerateContextualTextJob], DataWrapper[GenerateContextualTextJob]),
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
    ) -> GenerateContextualTextJob:
        """Retrieves the current status and generated text artifacts.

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
            + path_template("/robots/v1/jobs/generate-contextual-text/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateContextualTextJob]._unwrapper,
            ),
            cast_to=cast(Type[GenerateContextualTextJob], DataWrapper[GenerateContextualTextJob]),
        )


class AsyncGenerateContextualTextResource(AsyncAPIResource):
    """
    Generate text, such as social posts and blog posts, grounded in a video or audio asset.
    """

    @cached_property
    def with_raw_response(self) -> AsyncGenerateContextualTextResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncGenerateContextualTextResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncGenerateContextualTextResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncGenerateContextualTextResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        parameters: GenerateContextualTextJobParametersParam,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GenerateContextualTextJob:
        """
        Generates customizable text, such as social posts, blog posts, and newsletter
        entries, from a Mux video or audio asset. Describe each piece of text you want
        as an artifact, and request named variants to get several versions of the whole
        set. Optional output steering limits the time range used and guides audience,
        voice, call to action, and brand terminology.

        Args:
          passthrough: Arbitrary string stored with the job and returned in responses. Useful for
              correlating jobs with your own systems.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/robots/v1/jobs/generate-contextual-text"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/jobs/generate-contextual-text",
            body=await async_maybe_transform(
                {
                    "parameters": parameters,
                    "passthrough": passthrough,
                },
                generate_contextual_text_create_params.GenerateContextualTextCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateContextualTextJob]._unwrapper,
            ),
            cast_to=cast(Type[GenerateContextualTextJob], DataWrapper[GenerateContextualTextJob]),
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
    ) -> GenerateContextualTextJob:
        """Retrieves the current status and generated text artifacts.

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
            + path_template("/robots/v1/jobs/generate-contextual-text/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[GenerateContextualTextJob]._unwrapper,
            ),
            cast_to=cast(Type[GenerateContextualTextJob], DataWrapper[GenerateContextualTextJob]),
        )


class GenerateContextualTextResourceWithRawResponse:
    def __init__(self, generate_contextual_text: GenerateContextualTextResource) -> None:
        self._generate_contextual_text = generate_contextual_text

        self.create = to_raw_response_wrapper(
            generate_contextual_text.create,
        )
        self.retrieve = to_raw_response_wrapper(
            generate_contextual_text.retrieve,
        )


class AsyncGenerateContextualTextResourceWithRawResponse:
    def __init__(self, generate_contextual_text: AsyncGenerateContextualTextResource) -> None:
        self._generate_contextual_text = generate_contextual_text

        self.create = async_to_raw_response_wrapper(
            generate_contextual_text.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            generate_contextual_text.retrieve,
        )


class GenerateContextualTextResourceWithStreamingResponse:
    def __init__(self, generate_contextual_text: GenerateContextualTextResource) -> None:
        self._generate_contextual_text = generate_contextual_text

        self.create = to_streamed_response_wrapper(
            generate_contextual_text.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            generate_contextual_text.retrieve,
        )


class AsyncGenerateContextualTextResourceWithStreamingResponse:
    def __init__(self, generate_contextual_text: AsyncGenerateContextualTextResource) -> None:
        self._generate_contextual_text = generate_contextual_text

        self.create = async_to_streamed_response_wrapper(
            generate_contextual_text.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            generate_contextual_text.retrieve,
        )
