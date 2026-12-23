# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, Iterable, cast

import httpx

from .runs import (
    RunsResource,
    AsyncRunsResource,
    RunsResourceWithRawResponse,
    AsyncRunsResourceWithRawResponse,
    RunsResourceWithStreamingResponse,
    AsyncRunsResourceWithStreamingResponse,
)
from ...._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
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
from ....pagination import SyncBasePage, AsyncBasePage
from ...._base_client import AsyncPaginator, make_request_options
from ....types.robots import directive_list_params, directive_create_params, directive_update_params
from ....types.robots.directive import Directive
from ....types.robots.directive_binding_param import DirectiveBindingParam
from ....types.robots.directive_list_response import DirectiveListResponse
from ....types.robots.directive_subject_param import DirectiveSubjectParam

__all__ = ["DirectivesResource", "AsyncDirectivesResource"]


class DirectivesResource(SyncAPIResource):
    """
    Define which Robots workflows should run against Mux assets, and under what conditions.
    """

    @cached_property
    def runs(self) -> RunsResource:
        """
        Define which Robots workflows should run against Mux assets, and under what conditions.
        """
        return RunsResource(self._client)

    @cached_property
    def with_raw_response(self) -> DirectivesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return DirectivesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DirectivesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return DirectivesResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        bindings: Iterable[DirectiveBindingParam],
        name: str,
        subject: DirectiveSubjectParam,
        automation: directive_create_params.Automation | Omit = omit,
        resources: Iterable[directive_create_params.Resource] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Directive:
        """
        Creates a new directive that defines which Robots workflows should run against
        Mux assets, and under what resource conditions. Automation is optional and
        disabled by default. When enabled, automation starts this Directive for eligible
        new assets when they become ready. Enabling automation does not scan or backfill
        the existing asset library. Allow up to one minute for automation changes to
        take effect. Disabling automation preserves its conditions. Runs already started
        continue and use billable Robots units at the normal workflow rates. Manual
        starts and explicit asset attachments are independent of these conditions.

        Args:
          name: Human-readable directive name.

          subject: Mux asset lifecycle subject. Live streams are not supported.

          automation: Optional automation settings for a v1 Directive. Omitted settings default to
              enabled=false and conditions=null. Null conditions select all eligible new
              assets when automation is enabled.

          resources: Resources required by dependent workflow bindings.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/robots/v1/directives"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/directives",
            body=maybe_transform(
                {
                    "bindings": bindings,
                    "name": name,
                    "subject": subject,
                    "automation": automation,
                    "resources": resources,
                },
                directive_create_params.DirectiveCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Directive]._unwrapper,
            ),
            cast_to=cast(Type[Directive], DataWrapper[Directive]),
        )

    def retrieve(
        self,
        directive_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Directive:
        """Returns a v1 directive.

        A directive owned by v0 returns 404.

        Args:
          directive_id: Directive ID returned by directive creation or listing (drv\\__...).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not directive_id:
            raise ValueError(f"Expected a non-empty value for `directive_id` but received {directive_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/robots/v1/directives/{directive_id}", directive_id=directive_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Directive]._unwrapper,
            ),
            cast_to=cast(Type[Directive], DataWrapper[Directive]),
        )

    def update(
        self,
        directive_id: str,
        *,
        automation: directive_update_params.Automation | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Directive:
        """Update a v1 Directive name and/or automation atomically.

        Omitted fields are
        preserved, including omitted fields inside automation. Conditions are replaced
        as a complete expression; null clears them. Only name and automation are
        editable; subject, resources and bindings cannot be edited. Empty update objects
        are successful no-ops. Returns the complete Directive. When enabled, automation
        starts this Directive for eligible new assets when they become ready. Enabling
        automation does not scan or backfill the existing asset library. Allow up to one
        minute for automation changes to take effect. Disabling automation preserves its
        conditions. Runs already started continue and use billable Robots units at the
        normal workflow rates. Manual starts and explicit asset attachments are
        independent of these conditions.

        Args:
          directive_id: Directive ID returned by directive creation or listing (drv\\__...).

          automation: Partial automation settings. Omit enabled or conditions to preserve the
              corresponding saved value. A supplied condition object replaces the entire
              expression; null clears filtering and selects all eligible new assets. Disabling
              preserves the saved conditions.

          name: Human-readable directive name.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not directive_id:
            raise ValueError(f"Expected a non-empty value for `directive_id` but received {directive_id!r}")
        return self._patch(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/robots/v1/directives/{directive_id}", directive_id=directive_id),
            body=maybe_transform(
                {
                    "automation": automation,
                    "name": name,
                },
                directive_update_params.DirectiveUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Directive]._unwrapper,
            ),
            cast_to=cast(Type[Directive], DataWrapper[Directive]),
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
    ) -> SyncBasePage[DirectiveListResponse]:
        """Returns active v0 and v1 Directive summaries, newest first.

        Entries include
        automation settings for v1 Directives and null for v0 Directives. Follow each
        self link to retrieve the configuration through its owning API version.

        Args:
          limit: Maximum number of results to return (default 25, max 100).

          page: Page number, 1-indexed (default 1).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/robots/v1/directives"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/directives",
            page=SyncBasePage[DirectiveListResponse],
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
                    directive_list_params.DirectiveListParams,
                ),
            ),
            model=DirectiveListResponse,
        )

    def delete(
        self,
        directive_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes a directive.

        After this call, subsequent GET and LIST requests will no
        longer return it and new directive runs cannot be triggered for it. In-flight
        runs that have already read the directive config continue to completion.
        Deleting a Directive stops future automatic starts. Runs already started
        continue and use billable Robots units.

        Args:
          directive_id: Directive ID returned by directive creation or listing (drv\\__...).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not directive_id:
            raise ValueError(f"Expected a non-empty value for `directive_id` but received {directive_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/robots/v1/directives/{directive_id}", directive_id=directive_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncDirectivesResource(AsyncAPIResource):
    """
    Define which Robots workflows should run against Mux assets, and under what conditions.
    """

    @cached_property
    def runs(self) -> AsyncRunsResource:
        """
        Define which Robots workflows should run against Mux assets, and under what conditions.
        """
        return AsyncRunsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncDirectivesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncDirectivesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDirectivesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncDirectivesResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        bindings: Iterable[DirectiveBindingParam],
        name: str,
        subject: DirectiveSubjectParam,
        automation: directive_create_params.Automation | Omit = omit,
        resources: Iterable[directive_create_params.Resource] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Directive:
        """
        Creates a new directive that defines which Robots workflows should run against
        Mux assets, and under what resource conditions. Automation is optional and
        disabled by default. When enabled, automation starts this Directive for eligible
        new assets when they become ready. Enabling automation does not scan or backfill
        the existing asset library. Allow up to one minute for automation changes to
        take effect. Disabling automation preserves its conditions. Runs already started
        continue and use billable Robots units at the normal workflow rates. Manual
        starts and explicit asset attachments are independent of these conditions.

        Args:
          name: Human-readable directive name.

          subject: Mux asset lifecycle subject. Live streams are not supported.

          automation: Optional automation settings for a v1 Directive. Omitted settings default to
              enabled=false and conditions=null. Null conditions select all eligible new
              assets when automation is enabled.

          resources: Resources required by dependent workflow bindings.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/robots/v1/directives"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/directives",
            body=await async_maybe_transform(
                {
                    "bindings": bindings,
                    "name": name,
                    "subject": subject,
                    "automation": automation,
                    "resources": resources,
                },
                directive_create_params.DirectiveCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Directive]._unwrapper,
            ),
            cast_to=cast(Type[Directive], DataWrapper[Directive]),
        )

    async def retrieve(
        self,
        directive_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Directive:
        """Returns a v1 directive.

        A directive owned by v0 returns 404.

        Args:
          directive_id: Directive ID returned by directive creation or listing (drv\\__...).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not directive_id:
            raise ValueError(f"Expected a non-empty value for `directive_id` but received {directive_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/robots/v1/directives/{directive_id}", directive_id=directive_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Directive]._unwrapper,
            ),
            cast_to=cast(Type[Directive], DataWrapper[Directive]),
        )

    async def update(
        self,
        directive_id: str,
        *,
        automation: directive_update_params.Automation | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Directive:
        """Update a v1 Directive name and/or automation atomically.

        Omitted fields are
        preserved, including omitted fields inside automation. Conditions are replaced
        as a complete expression; null clears them. Only name and automation are
        editable; subject, resources and bindings cannot be edited. Empty update objects
        are successful no-ops. Returns the complete Directive. When enabled, automation
        starts this Directive for eligible new assets when they become ready. Enabling
        automation does not scan or backfill the existing asset library. Allow up to one
        minute for automation changes to take effect. Disabling automation preserves its
        conditions. Runs already started continue and use billable Robots units at the
        normal workflow rates. Manual starts and explicit asset attachments are
        independent of these conditions.

        Args:
          directive_id: Directive ID returned by directive creation or listing (drv\\__...).

          automation: Partial automation settings. Omit enabled or conditions to preserve the
              corresponding saved value. A supplied condition object replaces the entire
              expression; null clears filtering and selects all eligible new assets. Disabling
              preserves the saved conditions.

          name: Human-readable directive name.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not directive_id:
            raise ValueError(f"Expected a non-empty value for `directive_id` but received {directive_id!r}")
        return await self._patch(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/robots/v1/directives/{directive_id}", directive_id=directive_id),
            body=await async_maybe_transform(
                {
                    "automation": automation,
                    "name": name,
                },
                directive_update_params.DirectiveUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[Directive]._unwrapper,
            ),
            cast_to=cast(Type[Directive], DataWrapper[Directive]),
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
    ) -> AsyncPaginator[DirectiveListResponse, AsyncBasePage[DirectiveListResponse]]:
        """Returns active v0 and v1 Directive summaries, newest first.

        Entries include
        automation settings for v1 Directives and null for v0 Directives. Follow each
        self link to retrieve the configuration through its owning API version.

        Args:
          limit: Maximum number of results to return (default 25, max 100).

          page: Page number, 1-indexed (default 1).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/robots/v1/directives"
            if self._client._base_url_overridden
            else "https://api.mux.com/robots/v1/directives",
            page=AsyncBasePage[DirectiveListResponse],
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
                    directive_list_params.DirectiveListParams,
                ),
            ),
            model=DirectiveListResponse,
        )

    async def delete(
        self,
        directive_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes a directive.

        After this call, subsequent GET and LIST requests will no
        longer return it and new directive runs cannot be triggered for it. In-flight
        runs that have already read the directive config continue to completion.
        Deleting a Directive stops future automatic starts. Runs already started
        continue and use billable Robots units.

        Args:
          directive_id: Directive ID returned by directive creation or listing (drv\\__...).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not directive_id:
            raise ValueError(f"Expected a non-empty value for `directive_id` but received {directive_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/robots/v1/directives/{directive_id}", directive_id=directive_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class DirectivesResourceWithRawResponse:
    def __init__(self, directives: DirectivesResource) -> None:
        self._directives = directives

        self.create = to_raw_response_wrapper(
            directives.create,
        )
        self.retrieve = to_raw_response_wrapper(
            directives.retrieve,
        )
        self.update = to_raw_response_wrapper(
            directives.update,
        )
        self.list = to_raw_response_wrapper(
            directives.list,
        )
        self.delete = to_raw_response_wrapper(
            directives.delete,
        )

    @cached_property
    def runs(self) -> RunsResourceWithRawResponse:
        """
        Define which Robots workflows should run against Mux assets, and under what conditions.
        """
        return RunsResourceWithRawResponse(self._directives.runs)


class AsyncDirectivesResourceWithRawResponse:
    def __init__(self, directives: AsyncDirectivesResource) -> None:
        self._directives = directives

        self.create = async_to_raw_response_wrapper(
            directives.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            directives.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            directives.update,
        )
        self.list = async_to_raw_response_wrapper(
            directives.list,
        )
        self.delete = async_to_raw_response_wrapper(
            directives.delete,
        )

    @cached_property
    def runs(self) -> AsyncRunsResourceWithRawResponse:
        """
        Define which Robots workflows should run against Mux assets, and under what conditions.
        """
        return AsyncRunsResourceWithRawResponse(self._directives.runs)


class DirectivesResourceWithStreamingResponse:
    def __init__(self, directives: DirectivesResource) -> None:
        self._directives = directives

        self.create = to_streamed_response_wrapper(
            directives.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            directives.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            directives.update,
        )
        self.list = to_streamed_response_wrapper(
            directives.list,
        )
        self.delete = to_streamed_response_wrapper(
            directives.delete,
        )

    @cached_property
    def runs(self) -> RunsResourceWithStreamingResponse:
        """
        Define which Robots workflows should run against Mux assets, and under what conditions.
        """
        return RunsResourceWithStreamingResponse(self._directives.runs)


class AsyncDirectivesResourceWithStreamingResponse:
    def __init__(self, directives: AsyncDirectivesResource) -> None:
        self._directives = directives

        self.create = async_to_streamed_response_wrapper(
            directives.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            directives.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            directives.update,
        )
        self.list = async_to_streamed_response_wrapper(
            directives.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            directives.delete,
        )

    @cached_property
    def runs(self) -> AsyncRunsResourceWithStreamingResponse:
        """
        Define which Robots workflows should run against Mux assets, and under what conditions.
        """
        return AsyncRunsResourceWithStreamingResponse(self._directives.runs)
