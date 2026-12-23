# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._wrappers import DataWrapper
from ...pagination import SyncBasePage, AsyncBasePage
from ...types.video import drm_configuration_list_params
from ..._base_client import AsyncPaginator, make_request_options
from ...types.video.drm_configuration import DRMConfiguration

__all__ = ["DRMConfigurationsResource", "AsyncDRMConfigurationsResource"]


class DRMConfigurationsResource(SyncAPIResource):
    """
    DRM Configurations allow you to adjust the security level of content delivered through Mux Video's Digital Rights Management (DRM) feature.
    """

    @cached_property
    def with_raw_response(self) -> DRMConfigurationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return DRMConfigurationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DRMConfigurationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return DRMConfigurationsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        drm_configuration_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DRMConfiguration:
        """
        Retrieves a single DRM Configuration.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not drm_configuration_id:
            raise ValueError(
                f"Expected a non-empty value for `drm_configuration_id` but received {drm_configuration_id!r}"
            )
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/drm-configurations/{drm_configuration_id}", drm_configuration_id=drm_configuration_id
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[DRMConfiguration]._unwrapper,
            ),
            cast_to=cast(Type[DRMConfiguration], DataWrapper[DRMConfiguration]),
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncBasePage[DRMConfiguration]:
        """
        Returns a list of DRM Configurations

        Args:
          limit: Number of items to include in the response

          page: Offset by this many pages, of the size of `limit`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/video/v1/drm-configurations"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/drm-configurations",
            page=SyncBasePage[DRMConfiguration],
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
                    drm_configuration_list_params.DRMConfigurationListParams,
                ),
            ),
            model=DRMConfiguration,
        )


class AsyncDRMConfigurationsResource(AsyncAPIResource):
    """
    DRM Configurations allow you to adjust the security level of content delivered through Mux Video's Digital Rights Management (DRM) feature.
    """

    @cached_property
    def with_raw_response(self) -> AsyncDRMConfigurationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncDRMConfigurationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDRMConfigurationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncDRMConfigurationsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        drm_configuration_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DRMConfiguration:
        """
        Retrieves a single DRM Configuration.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not drm_configuration_id:
            raise ValueError(
                f"Expected a non-empty value for `drm_configuration_id` but received {drm_configuration_id!r}"
            )
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/drm-configurations/{drm_configuration_id}", drm_configuration_id=drm_configuration_id
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[DRMConfiguration]._unwrapper,
            ),
            cast_to=cast(Type[DRMConfiguration], DataWrapper[DRMConfiguration]),
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[DRMConfiguration, AsyncBasePage[DRMConfiguration]]:
        """
        Returns a list of DRM Configurations

        Args:
          limit: Number of items to include in the response

          page: Offset by this many pages, of the size of `limit`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/video/v1/drm-configurations"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/drm-configurations",
            page=AsyncBasePage[DRMConfiguration],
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
                    drm_configuration_list_params.DRMConfigurationListParams,
                ),
            ),
            model=DRMConfiguration,
        )


class DRMConfigurationsResourceWithRawResponse:
    def __init__(self, drm_configurations: DRMConfigurationsResource) -> None:
        self._drm_configurations = drm_configurations

        self.retrieve = to_raw_response_wrapper(
            drm_configurations.retrieve,
        )
        self.list = to_raw_response_wrapper(
            drm_configurations.list,
        )


class AsyncDRMConfigurationsResourceWithRawResponse:
    def __init__(self, drm_configurations: AsyncDRMConfigurationsResource) -> None:
        self._drm_configurations = drm_configurations

        self.retrieve = async_to_raw_response_wrapper(
            drm_configurations.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            drm_configurations.list,
        )


class DRMConfigurationsResourceWithStreamingResponse:
    def __init__(self, drm_configurations: DRMConfigurationsResource) -> None:
        self._drm_configurations = drm_configurations

        self.retrieve = to_streamed_response_wrapper(
            drm_configurations.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            drm_configurations.list,
        )


class AsyncDRMConfigurationsResourceWithStreamingResponse:
    def __init__(self, drm_configurations: AsyncDRMConfigurationsResource) -> None:
        self._drm_configurations = drm_configurations

        self.retrieve = async_to_streamed_response_wrapper(
            drm_configurations.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            drm_configurations.list,
        )
