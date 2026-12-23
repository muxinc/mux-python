# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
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
from ..._base_client import AsyncPaginator, make_request_options
from ...types.system import signing_key_list_params
from ...types.system.signing_key import SigningKey

__all__ = ["SigningKeysResource", "AsyncSigningKeysResource"]


class SigningKeysResource(SyncAPIResource):
    """
    Signing keys are used to sign JSON Web Tokens (JWTs) for securing certain requests, such as secure playback URLs and access to real-time viewer counts in Mux Data. **One signing key can be used to sign multiple requests - you probably only need one active at a time.** However, you can create multiple signing keys to enable key rotation, creating a new key and deleting the old only after any existing signed requests have expired.
    """

    @cached_property
    def with_raw_response(self) -> SigningKeysResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return SigningKeysResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SigningKeysResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return SigningKeysResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SigningKey:
        """Creates a new signing key pair.

        When creating a new signing key, the API will
        generate a 2048-bit RSA key-pair and return the private key and a generated
        key-id; the public key will be stored at Mux to validate signed tokens.
        """
        return self._post(
            "/system/v1/signing-keys"
            if self._client._base_url_overridden
            else "https://api.mux.com/system/v1/signing-keys",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[SigningKey]._unwrapper,
            ),
            cast_to=cast(Type[SigningKey], DataWrapper[SigningKey]),
        )

    def retrieve(
        self,
        signing_key_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SigningKey:
        """Retrieves the details of a signing key that has previously been created.

        Supply
        the unique signing key ID that was returned from your previous request, and Mux
        will return the corresponding signing key information. **The private key is not
        returned in this response.**

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not signing_key_id:
            raise ValueError(f"Expected a non-empty value for `signing_key_id` but received {signing_key_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/system/v1/signing-keys/{signing_key_id}", signing_key_id=signing_key_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[SigningKey]._unwrapper,
            ),
            cast_to=cast(Type[SigningKey], DataWrapper[SigningKey]),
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
    ) -> SyncBasePage[SigningKey]:
        """
        Returns a list of signing keys.

        Args:
          limit: Number of items to include in the response

          page: Offset by this many pages, of the size of `limit`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/system/v1/signing-keys"
            if self._client._base_url_overridden
            else "https://api.mux.com/system/v1/signing-keys",
            page=SyncBasePage[SigningKey],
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
                    signing_key_list_params.SigningKeyListParams,
                ),
            ),
            model=SigningKey,
        )

    def delete(
        self,
        signing_key_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes an existing signing key.

        Use with caution, as this will invalidate any
        existing signatures and no JWTs can be signed using the key again.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not signing_key_id:
            raise ValueError(f"Expected a non-empty value for `signing_key_id` but received {signing_key_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/system/v1/signing-keys/{signing_key_id}", signing_key_id=signing_key_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncSigningKeysResource(AsyncAPIResource):
    """
    Signing keys are used to sign JSON Web Tokens (JWTs) for securing certain requests, such as secure playback URLs and access to real-time viewer counts in Mux Data. **One signing key can be used to sign multiple requests - you probably only need one active at a time.** However, you can create multiple signing keys to enable key rotation, creating a new key and deleting the old only after any existing signed requests have expired.
    """

    @cached_property
    def with_raw_response(self) -> AsyncSigningKeysResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSigningKeysResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSigningKeysResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncSigningKeysResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SigningKey:
        """Creates a new signing key pair.

        When creating a new signing key, the API will
        generate a 2048-bit RSA key-pair and return the private key and a generated
        key-id; the public key will be stored at Mux to validate signed tokens.
        """
        return await self._post(
            "/system/v1/signing-keys"
            if self._client._base_url_overridden
            else "https://api.mux.com/system/v1/signing-keys",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[SigningKey]._unwrapper,
            ),
            cast_to=cast(Type[SigningKey], DataWrapper[SigningKey]),
        )

    async def retrieve(
        self,
        signing_key_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SigningKey:
        """Retrieves the details of a signing key that has previously been created.

        Supply
        the unique signing key ID that was returned from your previous request, and Mux
        will return the corresponding signing key information. **The private key is not
        returned in this response.**

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not signing_key_id:
            raise ValueError(f"Expected a non-empty value for `signing_key_id` but received {signing_key_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/system/v1/signing-keys/{signing_key_id}", signing_key_id=signing_key_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[SigningKey]._unwrapper,
            ),
            cast_to=cast(Type[SigningKey], DataWrapper[SigningKey]),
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
    ) -> AsyncPaginator[SigningKey, AsyncBasePage[SigningKey]]:
        """
        Returns a list of signing keys.

        Args:
          limit: Number of items to include in the response

          page: Offset by this many pages, of the size of `limit`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/system/v1/signing-keys"
            if self._client._base_url_overridden
            else "https://api.mux.com/system/v1/signing-keys",
            page=AsyncBasePage[SigningKey],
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
                    signing_key_list_params.SigningKeyListParams,
                ),
            ),
            model=SigningKey,
        )

    async def delete(
        self,
        signing_key_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes an existing signing key.

        Use with caution, as this will invalidate any
        existing signatures and no JWTs can be signed using the key again.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not signing_key_id:
            raise ValueError(f"Expected a non-empty value for `signing_key_id` but received {signing_key_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/system/v1/signing-keys/{signing_key_id}", signing_key_id=signing_key_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class SigningKeysResourceWithRawResponse:
    def __init__(self, signing_keys: SigningKeysResource) -> None:
        self._signing_keys = signing_keys

        self.create = to_raw_response_wrapper(
            signing_keys.create,
        )
        self.retrieve = to_raw_response_wrapper(
            signing_keys.retrieve,
        )
        self.list = to_raw_response_wrapper(
            signing_keys.list,
        )
        self.delete = to_raw_response_wrapper(
            signing_keys.delete,
        )


class AsyncSigningKeysResourceWithRawResponse:
    def __init__(self, signing_keys: AsyncSigningKeysResource) -> None:
        self._signing_keys = signing_keys

        self.create = async_to_raw_response_wrapper(
            signing_keys.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            signing_keys.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            signing_keys.list,
        )
        self.delete = async_to_raw_response_wrapper(
            signing_keys.delete,
        )


class SigningKeysResourceWithStreamingResponse:
    def __init__(self, signing_keys: SigningKeysResource) -> None:
        self._signing_keys = signing_keys

        self.create = to_streamed_response_wrapper(
            signing_keys.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            signing_keys.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            signing_keys.list,
        )
        self.delete = to_streamed_response_wrapper(
            signing_keys.delete,
        )


class AsyncSigningKeysResourceWithStreamingResponse:
    def __init__(self, signing_keys: AsyncSigningKeysResource) -> None:
        self._signing_keys = signing_keys

        self.create = async_to_streamed_response_wrapper(
            signing_keys.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            signing_keys.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            signing_keys.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            signing_keys.delete,
        )
