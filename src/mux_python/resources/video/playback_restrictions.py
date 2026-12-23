# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast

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
from ...types.video import (
    playback_restriction_list_params,
    playback_restriction_create_params,
    playback_restriction_update_referrer_params,
    playback_restriction_update_user_agent_params,
)
from ..._base_client import AsyncPaginator, make_request_options
from ...types.video.playback_restriction import PlaybackRestriction

__all__ = ["PlaybackRestrictionsResource", "AsyncPlaybackRestrictionsResource"]


class PlaybackRestrictionsResource(SyncAPIResource):
    """Playback Restrictions allows you to set additional rules for playing videos.

    You can set the domains/hostnames allowed to play your videos. For instance, viewers can play videos embedded on the `https://example.com` website when you set the Playback Restrictions with `example.com` as an allowed domain. Any Video requests from other websites are denied. Additionally, you can set rules for what user agents to allow. Please see [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation) for more details on this feature.
    """

    @cached_property
    def with_raw_response(self) -> PlaybackRestrictionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return PlaybackRestrictionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PlaybackRestrictionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return PlaybackRestrictionsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        referrer: playback_restriction_create_params.Referrer,
        user_agent: playback_restriction_create_params.UserAgent,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackRestriction:
        """
        Create a new Playback Restriction.

        Args:
          referrer: A list of domains allowed to play your videos.

          user_agent: Rules that control what user agents are allowed to play your videos. Please see
              [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation)
              for more details on this feature.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/video/v1/playback-restrictions"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/playback-restrictions",
            body=maybe_transform(
                {
                    "referrer": referrer,
                    "user_agent": user_agent,
                },
                playback_restriction_create_params.PlaybackRestrictionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackRestriction]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackRestriction], DataWrapper[PlaybackRestriction]),
        )

    def retrieve(
        self,
        playback_restriction_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackRestriction:
        """
        Retrieves a Playback Restriction associated with the unique identifier.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_restriction_id:
            raise ValueError(
                f"Expected a non-empty value for `playback_restriction_id` but received {playback_restriction_id!r}"
            )
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/playback-restrictions/{playback_restriction_id}",
                playback_restriction_id=playback_restriction_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackRestriction]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackRestriction], DataWrapper[PlaybackRestriction]),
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
    ) -> SyncBasePage[PlaybackRestriction]:
        """
        Returns a list of all Playback Restrictions.

        Args:
          limit: Number of items to include in the response

          page: Offset by this many pages, of the size of `limit`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/video/v1/playback-restrictions"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/playback-restrictions",
            page=SyncBasePage[PlaybackRestriction],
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
                    playback_restriction_list_params.PlaybackRestrictionListParams,
                ),
            ),
            model=PlaybackRestriction,
        )

    def delete(
        self,
        playback_restriction_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes a single Playback Restriction.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_restriction_id:
            raise ValueError(
                f"Expected a non-empty value for `playback_restriction_id` but received {playback_restriction_id!r}"
            )
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/playback-restrictions/{playback_restriction_id}",
                playback_restriction_id=playback_restriction_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def update_referrer(
        self,
        playback_restriction_id: str,
        *,
        allowed_domains: SequenceNotStr[str],
        allow_no_referrer: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackRestriction:
        """
        Allows you to modify the list of domains or change how Mux validates playback
        requests without the `Referer` HTTP header. The Referrer restriction fully
        replaces the old list with this new list of domains.

        Args:
          allowed_domains: List of domains allowed to play videos. Possible values are

              - `[]` Empty Array indicates deny video playback requests for all domains
              - `["*"]` A Single Wildcard `*` entry means allow video playback requests from
                any domain
              - `["*.example.com", "foo.com"]` A list of up to 10 domains or valid dns-style
                wildcards

          allow_no_referrer: A boolean to determine whether to allow or deny HTTP requests without `Referer`
              HTTP request header. Playback requests coming from non-web/native applications
              like iOS, Android or smart TVs will not have a `Referer` HTTP header. Set this
              value to `true` to allow these playback requests.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_restriction_id:
            raise ValueError(
                f"Expected a non-empty value for `playback_restriction_id` but received {playback_restriction_id!r}"
            )
        return self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/playback-restrictions/{playback_restriction_id}/referrer",
                playback_restriction_id=playback_restriction_id,
            ),
            body=maybe_transform(
                {
                    "allowed_domains": allowed_domains,
                    "allow_no_referrer": allow_no_referrer,
                },
                playback_restriction_update_referrer_params.PlaybackRestrictionUpdateReferrerParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackRestriction]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackRestriction], DataWrapper[PlaybackRestriction]),
        )

    def update_user_agent(
        self,
        playback_restriction_id: str,
        *,
        allow_high_risk_user_agent: bool,
        allow_no_user_agent: bool,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackRestriction:
        """
        Allows you to modify how Mux validates playback requests with different user
        agents. Please see
        [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation)
        for more details on this feature.

        Args:
          allow_high_risk_user_agent: Whether or not to allow high risk user agents. The high risk user agents are
              defined by Mux.

          allow_no_user_agent: Whether or not to allow views without a `User-Agent` HTTP request header.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_restriction_id:
            raise ValueError(
                f"Expected a non-empty value for `playback_restriction_id` but received {playback_restriction_id!r}"
            )
        return self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/playback-restrictions/{playback_restriction_id}/user_agent",
                playback_restriction_id=playback_restriction_id,
            ),
            body=maybe_transform(
                {
                    "allow_high_risk_user_agent": allow_high_risk_user_agent,
                    "allow_no_user_agent": allow_no_user_agent,
                },
                playback_restriction_update_user_agent_params.PlaybackRestrictionUpdateUserAgentParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackRestriction]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackRestriction], DataWrapper[PlaybackRestriction]),
        )


class AsyncPlaybackRestrictionsResource(AsyncAPIResource):
    """Playback Restrictions allows you to set additional rules for playing videos.

    You can set the domains/hostnames allowed to play your videos. For instance, viewers can play videos embedded on the `https://example.com` website when you set the Playback Restrictions with `example.com` as an allowed domain. Any Video requests from other websites are denied. Additionally, you can set rules for what user agents to allow. Please see [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation) for more details on this feature.
    """

    @cached_property
    def with_raw_response(self) -> AsyncPlaybackRestrictionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncPlaybackRestrictionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPlaybackRestrictionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncPlaybackRestrictionsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        referrer: playback_restriction_create_params.Referrer,
        user_agent: playback_restriction_create_params.UserAgent,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackRestriction:
        """
        Create a new Playback Restriction.

        Args:
          referrer: A list of domains allowed to play your videos.

          user_agent: Rules that control what user agents are allowed to play your videos. Please see
              [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation)
              for more details on this feature.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/video/v1/playback-restrictions"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/playback-restrictions",
            body=await async_maybe_transform(
                {
                    "referrer": referrer,
                    "user_agent": user_agent,
                },
                playback_restriction_create_params.PlaybackRestrictionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackRestriction]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackRestriction], DataWrapper[PlaybackRestriction]),
        )

    async def retrieve(
        self,
        playback_restriction_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackRestriction:
        """
        Retrieves a Playback Restriction associated with the unique identifier.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_restriction_id:
            raise ValueError(
                f"Expected a non-empty value for `playback_restriction_id` but received {playback_restriction_id!r}"
            )
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/playback-restrictions/{playback_restriction_id}",
                playback_restriction_id=playback_restriction_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackRestriction]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackRestriction], DataWrapper[PlaybackRestriction]),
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
    ) -> AsyncPaginator[PlaybackRestriction, AsyncBasePage[PlaybackRestriction]]:
        """
        Returns a list of all Playback Restrictions.

        Args:
          limit: Number of items to include in the response

          page: Offset by this many pages, of the size of `limit`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/video/v1/playback-restrictions"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/playback-restrictions",
            page=AsyncBasePage[PlaybackRestriction],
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
                    playback_restriction_list_params.PlaybackRestrictionListParams,
                ),
            ),
            model=PlaybackRestriction,
        )

    async def delete(
        self,
        playback_restriction_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes a single Playback Restriction.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_restriction_id:
            raise ValueError(
                f"Expected a non-empty value for `playback_restriction_id` but received {playback_restriction_id!r}"
            )
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/playback-restrictions/{playback_restriction_id}",
                playback_restriction_id=playback_restriction_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def update_referrer(
        self,
        playback_restriction_id: str,
        *,
        allowed_domains: SequenceNotStr[str],
        allow_no_referrer: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackRestriction:
        """
        Allows you to modify the list of domains or change how Mux validates playback
        requests without the `Referer` HTTP header. The Referrer restriction fully
        replaces the old list with this new list of domains.

        Args:
          allowed_domains: List of domains allowed to play videos. Possible values are

              - `[]` Empty Array indicates deny video playback requests for all domains
              - `["*"]` A Single Wildcard `*` entry means allow video playback requests from
                any domain
              - `["*.example.com", "foo.com"]` A list of up to 10 domains or valid dns-style
                wildcards

          allow_no_referrer: A boolean to determine whether to allow or deny HTTP requests without `Referer`
              HTTP request header. Playback requests coming from non-web/native applications
              like iOS, Android or smart TVs will not have a `Referer` HTTP header. Set this
              value to `true` to allow these playback requests.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_restriction_id:
            raise ValueError(
                f"Expected a non-empty value for `playback_restriction_id` but received {playback_restriction_id!r}"
            )
        return await self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/playback-restrictions/{playback_restriction_id}/referrer",
                playback_restriction_id=playback_restriction_id,
            ),
            body=await async_maybe_transform(
                {
                    "allowed_domains": allowed_domains,
                    "allow_no_referrer": allow_no_referrer,
                },
                playback_restriction_update_referrer_params.PlaybackRestrictionUpdateReferrerParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackRestriction]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackRestriction], DataWrapper[PlaybackRestriction]),
        )

    async def update_user_agent(
        self,
        playback_restriction_id: str,
        *,
        allow_high_risk_user_agent: bool,
        allow_no_user_agent: bool,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackRestriction:
        """
        Allows you to modify how Mux validates playback requests with different user
        agents. Please see
        [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation)
        for more details on this feature.

        Args:
          allow_high_risk_user_agent: Whether or not to allow high risk user agents. The high risk user agents are
              defined by Mux.

          allow_no_user_agent: Whether or not to allow views without a `User-Agent` HTTP request header.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_restriction_id:
            raise ValueError(
                f"Expected a non-empty value for `playback_restriction_id` but received {playback_restriction_id!r}"
            )
        return await self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/playback-restrictions/{playback_restriction_id}/user_agent",
                playback_restriction_id=playback_restriction_id,
            ),
            body=await async_maybe_transform(
                {
                    "allow_high_risk_user_agent": allow_high_risk_user_agent,
                    "allow_no_user_agent": allow_no_user_agent,
                },
                playback_restriction_update_user_agent_params.PlaybackRestrictionUpdateUserAgentParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackRestriction]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackRestriction], DataWrapper[PlaybackRestriction]),
        )


class PlaybackRestrictionsResourceWithRawResponse:
    def __init__(self, playback_restrictions: PlaybackRestrictionsResource) -> None:
        self._playback_restrictions = playback_restrictions

        self.create = to_raw_response_wrapper(
            playback_restrictions.create,
        )
        self.retrieve = to_raw_response_wrapper(
            playback_restrictions.retrieve,
        )
        self.list = to_raw_response_wrapper(
            playback_restrictions.list,
        )
        self.delete = to_raw_response_wrapper(
            playback_restrictions.delete,
        )
        self.update_referrer = to_raw_response_wrapper(
            playback_restrictions.update_referrer,
        )
        self.update_user_agent = to_raw_response_wrapper(
            playback_restrictions.update_user_agent,
        )


class AsyncPlaybackRestrictionsResourceWithRawResponse:
    def __init__(self, playback_restrictions: AsyncPlaybackRestrictionsResource) -> None:
        self._playback_restrictions = playback_restrictions

        self.create = async_to_raw_response_wrapper(
            playback_restrictions.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            playback_restrictions.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            playback_restrictions.list,
        )
        self.delete = async_to_raw_response_wrapper(
            playback_restrictions.delete,
        )
        self.update_referrer = async_to_raw_response_wrapper(
            playback_restrictions.update_referrer,
        )
        self.update_user_agent = async_to_raw_response_wrapper(
            playback_restrictions.update_user_agent,
        )


class PlaybackRestrictionsResourceWithStreamingResponse:
    def __init__(self, playback_restrictions: PlaybackRestrictionsResource) -> None:
        self._playback_restrictions = playback_restrictions

        self.create = to_streamed_response_wrapper(
            playback_restrictions.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            playback_restrictions.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            playback_restrictions.list,
        )
        self.delete = to_streamed_response_wrapper(
            playback_restrictions.delete,
        )
        self.update_referrer = to_streamed_response_wrapper(
            playback_restrictions.update_referrer,
        )
        self.update_user_agent = to_streamed_response_wrapper(
            playback_restrictions.update_user_agent,
        )


class AsyncPlaybackRestrictionsResourceWithStreamingResponse:
    def __init__(self, playback_restrictions: AsyncPlaybackRestrictionsResource) -> None:
        self._playback_restrictions = playback_restrictions

        self.create = async_to_streamed_response_wrapper(
            playback_restrictions.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            playback_restrictions.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            playback_restrictions.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            playback_restrictions.delete,
        )
        self.update_referrer = async_to_streamed_response_wrapper(
            playback_restrictions.update_referrer,
        )
        self.update_user_agent = async_to_streamed_response_wrapper(
            playback_restrictions.update_user_agent,
        )
