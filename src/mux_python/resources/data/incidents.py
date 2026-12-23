# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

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
from ...pagination import SyncBasePage, AsyncBasePage
from ...types.data import incident_list_params, incident_list_related_params
from ..._base_client import AsyncPaginator, make_request_options
from ...types.data.incident import Incident
from ...types.data.incident_response import IncidentResponse

__all__ = ["IncidentsResource", "AsyncIncidentsResource"]


class IncidentsResource(SyncAPIResource):
    """Incidents occur when an anomaly alert is triggered in Mux Data.

    The Incidents API provides operations related to the raising and managing of alerting incidents.
    """

    @cached_property
    def with_raw_response(self) -> IncidentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return IncidentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> IncidentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return IncidentsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        incident_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IncidentResponse:
        """
        Returns the details of an incident.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not incident_id:
            raise ValueError(f"Expected a non-empty value for `incident_id` but received {incident_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/incidents/{incident_id}", incident_id=incident_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IncidentResponse,
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        order_by: Literal["negative_impact", "value", "views", "field"] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        severity: Literal["warning", "alert"] | Omit = omit,
        status: Literal["open", "closed", "expired"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncBasePage[Incident]:
        """
        Returns a list of incidents.

        Args:
          limit: Number of items to include in the response

          order_by: Value to order the results by

          order_direction: Sort order.

          page: Offset by this many pages, of the size of `limit`

          severity: Severity to filter incidents by

          status: Status to filter incidents by

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/data/v1/incidents" if self._client._base_url_overridden else "https://api.mux.com/data/v1/incidents",
            page=SyncBasePage[Incident],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "order_by": order_by,
                        "order_direction": order_direction,
                        "page": page,
                        "severity": severity,
                        "status": status,
                    },
                    incident_list_params.IncidentListParams,
                ),
            ),
            model=Incident,
        )

    def list_related(
        self,
        incident_id: str,
        *,
        limit: int | Omit = omit,
        order_by: Literal["negative_impact", "value", "views", "field"] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncBasePage[Incident]:
        """
        Returns all the incidents that seem related to a specific incident.

        Args:
          limit: Number of items to include in the response

          order_by: Value to order the results by

          order_direction: Sort order.

          page: Offset by this many pages, of the size of `limit`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not incident_id:
            raise ValueError(f"Expected a non-empty value for `incident_id` but received {incident_id!r}")
        return self._get_api_list(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/incidents/{incident_id}/related", incident_id=incident_id),
            page=SyncBasePage[Incident],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "order_by": order_by,
                        "order_direction": order_direction,
                        "page": page,
                    },
                    incident_list_related_params.IncidentListRelatedParams,
                ),
            ),
            model=Incident,
        )


class AsyncIncidentsResource(AsyncAPIResource):
    """Incidents occur when an anomaly alert is triggered in Mux Data.

    The Incidents API provides operations related to the raising and managing of alerting incidents.
    """

    @cached_property
    def with_raw_response(self) -> AsyncIncidentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncIncidentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncIncidentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncIncidentsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        incident_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IncidentResponse:
        """
        Returns the details of an incident.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not incident_id:
            raise ValueError(f"Expected a non-empty value for `incident_id` but received {incident_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/incidents/{incident_id}", incident_id=incident_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IncidentResponse,
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        order_by: Literal["negative_impact", "value", "views", "field"] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        severity: Literal["warning", "alert"] | Omit = omit,
        status: Literal["open", "closed", "expired"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Incident, AsyncBasePage[Incident]]:
        """
        Returns a list of incidents.

        Args:
          limit: Number of items to include in the response

          order_by: Value to order the results by

          order_direction: Sort order.

          page: Offset by this many pages, of the size of `limit`

          severity: Severity to filter incidents by

          status: Status to filter incidents by

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/data/v1/incidents" if self._client._base_url_overridden else "https://api.mux.com/data/v1/incidents",
            page=AsyncBasePage[Incident],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "order_by": order_by,
                        "order_direction": order_direction,
                        "page": page,
                        "severity": severity,
                        "status": status,
                    },
                    incident_list_params.IncidentListParams,
                ),
            ),
            model=Incident,
        )

    def list_related(
        self,
        incident_id: str,
        *,
        limit: int | Omit = omit,
        order_by: Literal["negative_impact", "value", "views", "field"] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Incident, AsyncBasePage[Incident]]:
        """
        Returns all the incidents that seem related to a specific incident.

        Args:
          limit: Number of items to include in the response

          order_by: Value to order the results by

          order_direction: Sort order.

          page: Offset by this many pages, of the size of `limit`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not incident_id:
            raise ValueError(f"Expected a non-empty value for `incident_id` but received {incident_id!r}")
        return self._get_api_list(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/incidents/{incident_id}/related", incident_id=incident_id),
            page=AsyncBasePage[Incident],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "order_by": order_by,
                        "order_direction": order_direction,
                        "page": page,
                    },
                    incident_list_related_params.IncidentListRelatedParams,
                ),
            ),
            model=Incident,
        )


class IncidentsResourceWithRawResponse:
    def __init__(self, incidents: IncidentsResource) -> None:
        self._incidents = incidents

        self.retrieve = to_raw_response_wrapper(
            incidents.retrieve,
        )
        self.list = to_raw_response_wrapper(
            incidents.list,
        )
        self.list_related = to_raw_response_wrapper(
            incidents.list_related,
        )


class AsyncIncidentsResourceWithRawResponse:
    def __init__(self, incidents: AsyncIncidentsResource) -> None:
        self._incidents = incidents

        self.retrieve = async_to_raw_response_wrapper(
            incidents.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            incidents.list,
        )
        self.list_related = async_to_raw_response_wrapper(
            incidents.list_related,
        )


class IncidentsResourceWithStreamingResponse:
    def __init__(self, incidents: IncidentsResource) -> None:
        self._incidents = incidents

        self.retrieve = to_streamed_response_wrapper(
            incidents.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            incidents.list,
        )
        self.list_related = to_streamed_response_wrapper(
            incidents.list_related,
        )


class AsyncIncidentsResourceWithStreamingResponse:
    def __init__(self, incidents: AsyncIncidentsResource) -> None:
        self._incidents = incidents

        self.retrieve = async_to_streamed_response_wrapper(
            incidents.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            incidents.list,
        )
        self.list_related = async_to_streamed_response_wrapper(
            incidents.list_related,
        )
