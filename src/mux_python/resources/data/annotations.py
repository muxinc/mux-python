# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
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
from ...types.data import annotation_list_params, annotation_create_params, annotation_update_params
from ..._base_client import AsyncPaginator, make_request_options
from ...types.data.annotation import Annotation

__all__ = ["AnnotationsResource", "AsyncAnnotationsResource"]


class AnnotationsResource(SyncAPIResource):
    """
    Annotations allow you to add notes at a specific datetime to view in the Mux Data dashboard.
    """

    @cached_property
    def with_raw_response(self) -> AnnotationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AnnotationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AnnotationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AnnotationsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        date: int,
        note: str,
        sub_property_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Annotation:
        """
        Creates a new annotation.

        Args:
          date: Datetime when the annotation applies (Unix timestamp)

          note: The annotation note content

          sub_property_id: Customer-defined sub-property identifier

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/data/v1/annotations" if self._client._base_url_overridden else "https://api.mux.com/data/v1/annotations",
            body=maybe_transform(
                {
                    "date": date,
                    "note": note,
                    "sub_property_id": sub_property_id,
                },
                annotation_create_params.AnnotationCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Annotation]._unwrapper,
            ),
            cast_to=cast(Type[Annotation], DataWrapper[Annotation]),
        )

    def retrieve(
        self,
        annotation_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Annotation:
        """
        Returns the details of a specific annotation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not annotation_id:
            raise ValueError(f"Expected a non-empty value for `annotation_id` but received {annotation_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/annotations/{annotation_id}", annotation_id=annotation_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Annotation]._unwrapper,
            ),
            cast_to=cast(Type[Annotation], DataWrapper[Annotation]),
        )

    def update(
        self,
        annotation_id: str,
        *,
        date: int,
        note: str,
        sub_property_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Annotation:
        """
        Updates an existing annotation.

        Args:
          date: Datetime when the annotation applies (Unix timestamp)

          note: The annotation note content

          sub_property_id: Customer-defined sub-property identifier

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not annotation_id:
            raise ValueError(f"Expected a non-empty value for `annotation_id` but received {annotation_id!r}")
        return self._patch(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/annotations/{annotation_id}", annotation_id=annotation_id),
            body=maybe_transform(
                {
                    "date": date,
                    "note": note,
                    "sub_property_id": sub_property_id,
                },
                annotation_update_params.AnnotationUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Annotation]._unwrapper,
            ),
            cast_to=cast(Type[Annotation], DataWrapper[Annotation]),
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncBasePage[Annotation]:
        """
        Returns a list of annotations.

        Args:
          limit: Number of items to include in the response

          order_direction: Sort order.

          page: Offset by this many pages, of the size of `limit`

          timeframe: Timeframe window to limit results by. Must be provided as an array query string
              parameter (e.g. timeframe[]=).

              Accepted formats are...

              - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
              - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/data/v1/annotations" if self._client._base_url_overridden else "https://api.mux.com/data/v1/annotations",
            page=SyncBasePage[Annotation],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "order_direction": order_direction,
                        "page": page,
                        "timeframe": timeframe,
                    },
                    annotation_list_params.AnnotationListParams,
                ),
            ),
            model=Annotation,
        )

    def delete(
        self,
        annotation_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes an annotation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not annotation_id:
            raise ValueError(f"Expected a non-empty value for `annotation_id` but received {annotation_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/annotations/{annotation_id}", annotation_id=annotation_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncAnnotationsResource(AsyncAPIResource):
    """
    Annotations allow you to add notes at a specific datetime to view in the Mux Data dashboard.
    """

    @cached_property
    def with_raw_response(self) -> AsyncAnnotationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAnnotationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAnnotationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncAnnotationsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        date: int,
        note: str,
        sub_property_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Annotation:
        """
        Creates a new annotation.

        Args:
          date: Datetime when the annotation applies (Unix timestamp)

          note: The annotation note content

          sub_property_id: Customer-defined sub-property identifier

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/data/v1/annotations" if self._client._base_url_overridden else "https://api.mux.com/data/v1/annotations",
            body=await async_maybe_transform(
                {
                    "date": date,
                    "note": note,
                    "sub_property_id": sub_property_id,
                },
                annotation_create_params.AnnotationCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Annotation]._unwrapper,
            ),
            cast_to=cast(Type[Annotation], DataWrapper[Annotation]),
        )

    async def retrieve(
        self,
        annotation_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Annotation:
        """
        Returns the details of a specific annotation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not annotation_id:
            raise ValueError(f"Expected a non-empty value for `annotation_id` but received {annotation_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/annotations/{annotation_id}", annotation_id=annotation_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Annotation]._unwrapper,
            ),
            cast_to=cast(Type[Annotation], DataWrapper[Annotation]),
        )

    async def update(
        self,
        annotation_id: str,
        *,
        date: int,
        note: str,
        sub_property_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Annotation:
        """
        Updates an existing annotation.

        Args:
          date: Datetime when the annotation applies (Unix timestamp)

          note: The annotation note content

          sub_property_id: Customer-defined sub-property identifier

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not annotation_id:
            raise ValueError(f"Expected a non-empty value for `annotation_id` but received {annotation_id!r}")
        return await self._patch(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/annotations/{annotation_id}", annotation_id=annotation_id),
            body=await async_maybe_transform(
                {
                    "date": date,
                    "note": note,
                    "sub_property_id": sub_property_id,
                },
                annotation_update_params.AnnotationUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Annotation]._unwrapper,
            ),
            cast_to=cast(Type[Annotation], DataWrapper[Annotation]),
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Annotation, AsyncBasePage[Annotation]]:
        """
        Returns a list of annotations.

        Args:
          limit: Number of items to include in the response

          order_direction: Sort order.

          page: Offset by this many pages, of the size of `limit`

          timeframe: Timeframe window to limit results by. Must be provided as an array query string
              parameter (e.g. timeframe[]=).

              Accepted formats are...

              - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
              - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/data/v1/annotations" if self._client._base_url_overridden else "https://api.mux.com/data/v1/annotations",
            page=AsyncBasePage[Annotation],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "order_direction": order_direction,
                        "page": page,
                        "timeframe": timeframe,
                    },
                    annotation_list_params.AnnotationListParams,
                ),
            ),
            model=Annotation,
        )

    async def delete(
        self,
        annotation_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes an annotation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not annotation_id:
            raise ValueError(f"Expected a non-empty value for `annotation_id` but received {annotation_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/annotations/{annotation_id}", annotation_id=annotation_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AnnotationsResourceWithRawResponse:
    def __init__(self, annotations: AnnotationsResource) -> None:
        self._annotations = annotations

        self.create = to_raw_response_wrapper(
            annotations.create,
        )
        self.retrieve = to_raw_response_wrapper(
            annotations.retrieve,
        )
        self.update = to_raw_response_wrapper(
            annotations.update,
        )
        self.list = to_raw_response_wrapper(
            annotations.list,
        )
        self.delete = to_raw_response_wrapper(
            annotations.delete,
        )


class AsyncAnnotationsResourceWithRawResponse:
    def __init__(self, annotations: AsyncAnnotationsResource) -> None:
        self._annotations = annotations

        self.create = async_to_raw_response_wrapper(
            annotations.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            annotations.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            annotations.update,
        )
        self.list = async_to_raw_response_wrapper(
            annotations.list,
        )
        self.delete = async_to_raw_response_wrapper(
            annotations.delete,
        )


class AnnotationsResourceWithStreamingResponse:
    def __init__(self, annotations: AnnotationsResource) -> None:
        self._annotations = annotations

        self.create = to_streamed_response_wrapper(
            annotations.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            annotations.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            annotations.update,
        )
        self.list = to_streamed_response_wrapper(
            annotations.list,
        )
        self.delete = to_streamed_response_wrapper(
            annotations.delete,
        )


class AsyncAnnotationsResourceWithStreamingResponse:
    def __init__(self, annotations: AsyncAnnotationsResource) -> None:
        self._annotations = annotations

        self.create = async_to_streamed_response_wrapper(
            annotations.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            annotations.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            annotations.update,
        )
        self.list = async_to_streamed_response_wrapper(
            annotations.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            annotations.delete,
        )
