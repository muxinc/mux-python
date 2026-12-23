# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
import base64
from typing import TYPE_CHECKING, Any, Mapping
from typing_extensions import Self, override

import httpx

from . import _exceptions
from ._qs import Querystring
from ._types import (
    Omit,
    Timeout,
    NotGiven,
    Transport,
    ProxiesTypes,
    RequestOptions,
    not_given,
)
from ._utils import (
    is_given,
    is_mapping_t,
    get_async_library,
)
from ._compat import cached_property
from ._models import SecurityOptions
from ._version import __version__
from ._streaming import Stream as Stream, AsyncStream as AsyncStream
from ._exceptions import APIStatusError
from ._base_client import (
    DEFAULT_MAX_RETRIES,
    SyncAPIClient,
    AsyncAPIClient,
)

if TYPE_CHECKING:
    from .resources import data, video, robots, system
    from .resources.jwt import JwtResource, AsyncJwtResource
    from .resources.data.data import DataResource, AsyncDataResource
    from .resources.video.video import VideoResource, AsyncVideoResource
    from .resources.robots.robots import RobotsResource, AsyncRobotsResource
    from .resources.system.system import SystemResource, AsyncSystemResource
    from .resources.webhooks.webhooks import WebhooksResource, AsyncWebhooksResource

__all__ = ["Timeout", "Transport", "ProxiesTypes", "RequestOptions", "Mux", "AsyncMux", "Client", "AsyncClient"]


class Mux(SyncAPIClient):
    # client options
    token_id: str | None
    token_secret: str | None
    webhook_secret: str | None
    jwt_signing_key: str | None
    jwt_private_key: str | None
    authorization_token: str | None

    def __init__(
        self,
        *,
        token_id: str | None = None,
        token_secret: str | None = None,
        webhook_secret: str | None = None,
        jwt_signing_key: str | None = None,
        jwt_private_key: str | None = None,
        authorization_token: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultHttpxClient` class that you can pass to retain the default values we use for `limits`, `timeout` & `follow_redirects`.
        # See the [httpx documentation](https://www.python-httpx.org/api/#client) for more details.
        http_client: httpx.Client | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new synchronous Mux client instance.

        This automatically infers the following arguments from their corresponding environment variables if they are not provided:
        - `token_id` from `MUX_TOKEN_ID`
        - `token_secret` from `MUX_TOKEN_SECRET`
        - `webhook_secret` from `MUX_WEBHOOK_SECRET`
        - `jwt_signing_key` from `MUX_SIGNING_KEY`
        - `jwt_private_key` from `MUX_PRIVATE_KEY`
        - `authorization_token` from `MUX_AUTHORIZATION_TOKEN`
        """
        if token_id is None:
            token_id = os.environ.get("MUX_TOKEN_ID")
        self.token_id = token_id

        if token_secret is None:
            token_secret = os.environ.get("MUX_TOKEN_SECRET")
        self.token_secret = token_secret

        if webhook_secret is None:
            webhook_secret = os.environ.get("MUX_WEBHOOK_SECRET")
        self.webhook_secret = webhook_secret

        if jwt_signing_key is None:
            jwt_signing_key = os.environ.get("MUX_SIGNING_KEY")
        self.jwt_signing_key = jwt_signing_key

        if jwt_private_key is None:
            jwt_private_key = os.environ.get("MUX_PRIVATE_KEY")
        self.jwt_private_key = jwt_private_key

        if authorization_token is None:
            authorization_token = os.environ.get("MUX_AUTHORIZATION_TOKEN")
        self.authorization_token = authorization_token

        if base_url is None:
            base_url = os.environ.get("MUX_BASE_URL")
        self._base_url_overridden = base_url is not None
        if base_url is None:
            base_url = f"https://api.mux.com"

        custom_headers_env = os.environ.get("MUX_CUSTOM_HEADERS")
        if custom_headers_env is not None:
            parsed: dict[str, str] = {}
            for line in custom_headers_env.split("\n"):
                colon = line.find(":")
                if colon >= 0:
                    parsed[line[:colon].strip()] = line[colon + 1 :].strip()
            default_headers = {**parsed, **(default_headers if is_mapping_t(default_headers) else {})}

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def video(self) -> VideoResource:
        from .resources.video import VideoResource

        return VideoResource(self)

    @cached_property
    def robots(self) -> RobotsResource:
        from .resources.robots import RobotsResource

        return RobotsResource(self)

    @cached_property
    def data(self) -> DataResource:
        from .resources.data import DataResource

        return DataResource(self)

    @cached_property
    def system(self) -> SystemResource:
        from .resources.system import SystemResource

        return SystemResource(self)

    @cached_property
    def webhooks(self) -> WebhooksResource:
        from .resources.webhooks import WebhooksResource

        return WebhooksResource(self)

    @cached_property
    def jwt(self) -> JwtResource:
        from .resources.jwt import JwtResource

        return JwtResource(self)

    @cached_property
    def with_raw_response(self) -> MuxWithRawResponse:
        return MuxWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MuxWithStreamedResponse:
        return MuxWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="brackets")

    @override
    def _auth_headers(self, security: SecurityOptions) -> dict[str, str]:
        headers: dict[str, str] = {}
        if security.get("access_token", False):
            for key, value in self._access_token.items():
                headers.setdefault(key, value)
        if security.get("authorization_token", False):
            for key, value in self._authorization_token.items():
                headers.setdefault(key, value)
        return headers

    @property
    def _access_token(self) -> dict[str, str]:
        if self.token_id is None:
            return {}
        if self.token_secret is None:
            return {}
        credentials = f"{self.token_id}:{self.token_secret}".encode("ascii")
        header = f"Basic {base64.b64encode(credentials).decode('ascii')}"
        return {"Authorization": header}

    @property
    def _authorization_token(self) -> dict[str, str]:
        authorization_token = self.authorization_token
        if authorization_token is None:
            return {}
        return {"Authorization": f"Bearer {authorization_token}"}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Stainless-Async": "false",
            **self._custom_headers,
        }

    def copy(
        self,
        *,
        token_id: str | None = None,
        token_secret: str | None = None,
        webhook_secret: str | None = None,
        jwt_signing_key: str | None = None,
        jwt_private_key: str | None = None,
        authorization_token: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.Client | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        client = self.__class__(
            token_id=token_id or self.token_id,
            token_secret=token_secret or self.token_secret,
            webhook_secret=webhook_secret or self.webhook_secret,
            jwt_signing_key=jwt_signing_key or self.jwt_signing_key,
            jwt_private_key=jwt_private_key or self.jwt_private_key,
            authorization_token=authorization_token or self.authorization_token,
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )
        client._base_url_overridden = self._base_url_overridden or base_url is not None
        return client

    # Alias for `copy` for nicer inline usage, e.g.
    # client.with_options(timeout=10).foo.create(...)
    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class AsyncMux(AsyncAPIClient):
    # client options
    token_id: str | None
    token_secret: str | None
    webhook_secret: str | None
    jwt_signing_key: str | None
    jwt_private_key: str | None
    authorization_token: str | None

    def __init__(
        self,
        *,
        token_id: str | None = None,
        token_secret: str | None = None,
        webhook_secret: str | None = None,
        jwt_signing_key: str | None = None,
        jwt_private_key: str | None = None,
        authorization_token: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultAsyncHttpxClient` class that you can pass to retain the default values we use for `limits`, `timeout` & `follow_redirects`.
        # See the [httpx documentation](https://www.python-httpx.org/api/#asyncclient) for more details.
        http_client: httpx.AsyncClient | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new async AsyncMux client instance.

        This automatically infers the following arguments from their corresponding environment variables if they are not provided:
        - `token_id` from `MUX_TOKEN_ID`
        - `token_secret` from `MUX_TOKEN_SECRET`
        - `webhook_secret` from `MUX_WEBHOOK_SECRET`
        - `jwt_signing_key` from `MUX_SIGNING_KEY`
        - `jwt_private_key` from `MUX_PRIVATE_KEY`
        - `authorization_token` from `MUX_AUTHORIZATION_TOKEN`
        """
        if token_id is None:
            token_id = os.environ.get("MUX_TOKEN_ID")
        self.token_id = token_id

        if token_secret is None:
            token_secret = os.environ.get("MUX_TOKEN_SECRET")
        self.token_secret = token_secret

        if webhook_secret is None:
            webhook_secret = os.environ.get("MUX_WEBHOOK_SECRET")
        self.webhook_secret = webhook_secret

        if jwt_signing_key is None:
            jwt_signing_key = os.environ.get("MUX_SIGNING_KEY")
        self.jwt_signing_key = jwt_signing_key

        if jwt_private_key is None:
            jwt_private_key = os.environ.get("MUX_PRIVATE_KEY")
        self.jwt_private_key = jwt_private_key

        if authorization_token is None:
            authorization_token = os.environ.get("MUX_AUTHORIZATION_TOKEN")
        self.authorization_token = authorization_token

        if base_url is None:
            base_url = os.environ.get("MUX_BASE_URL")
        self._base_url_overridden = base_url is not None
        if base_url is None:
            base_url = f"https://api.mux.com"

        custom_headers_env = os.environ.get("MUX_CUSTOM_HEADERS")
        if custom_headers_env is not None:
            parsed: dict[str, str] = {}
            for line in custom_headers_env.split("\n"):
                colon = line.find(":")
                if colon >= 0:
                    parsed[line[:colon].strip()] = line[colon + 1 :].strip()
            default_headers = {**parsed, **(default_headers if is_mapping_t(default_headers) else {})}

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def video(self) -> AsyncVideoResource:
        from .resources.video import AsyncVideoResource

        return AsyncVideoResource(self)

    @cached_property
    def robots(self) -> AsyncRobotsResource:
        from .resources.robots import AsyncRobotsResource

        return AsyncRobotsResource(self)

    @cached_property
    def data(self) -> AsyncDataResource:
        from .resources.data import AsyncDataResource

        return AsyncDataResource(self)

    @cached_property
    def system(self) -> AsyncSystemResource:
        from .resources.system import AsyncSystemResource

        return AsyncSystemResource(self)

    @cached_property
    def webhooks(self) -> AsyncWebhooksResource:
        from .resources.webhooks import AsyncWebhooksResource

        return AsyncWebhooksResource(self)

    @cached_property
    def jwt(self) -> AsyncJwtResource:
        from .resources.jwt import AsyncJwtResource

        return AsyncJwtResource(self)

    @cached_property
    def with_raw_response(self) -> AsyncMuxWithRawResponse:
        return AsyncMuxWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMuxWithStreamedResponse:
        return AsyncMuxWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="brackets")

    @override
    def _auth_headers(self, security: SecurityOptions) -> dict[str, str]:
        headers: dict[str, str] = {}
        if security.get("access_token", False):
            for key, value in self._access_token.items():
                headers.setdefault(key, value)
        if security.get("authorization_token", False):
            for key, value in self._authorization_token.items():
                headers.setdefault(key, value)
        return headers

    @property
    def _access_token(self) -> dict[str, str]:
        if self.token_id is None:
            return {}
        if self.token_secret is None:
            return {}
        credentials = f"{self.token_id}:{self.token_secret}".encode("ascii")
        header = f"Basic {base64.b64encode(credentials).decode('ascii')}"
        return {"Authorization": header}

    @property
    def _authorization_token(self) -> dict[str, str]:
        authorization_token = self.authorization_token
        if authorization_token is None:
            return {}
        return {"Authorization": f"Bearer {authorization_token}"}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Stainless-Async": f"async:{get_async_library()}",
            **self._custom_headers,
        }

    def copy(
        self,
        *,
        token_id: str | None = None,
        token_secret: str | None = None,
        webhook_secret: str | None = None,
        jwt_signing_key: str | None = None,
        jwt_private_key: str | None = None,
        authorization_token: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.AsyncClient | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        client = self.__class__(
            token_id=token_id or self.token_id,
            token_secret=token_secret or self.token_secret,
            webhook_secret=webhook_secret or self.webhook_secret,
            jwt_signing_key=jwt_signing_key or self.jwt_signing_key,
            jwt_private_key=jwt_private_key or self.jwt_private_key,
            authorization_token=authorization_token or self.authorization_token,
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )
        client._base_url_overridden = self._base_url_overridden or base_url is not None
        return client

    # Alias for `copy` for nicer inline usage, e.g.
    # client.with_options(timeout=10).foo.create(...)
    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class MuxWithRawResponse:
    _client: Mux

    def __init__(self, client: Mux) -> None:
        self._client = client

    @cached_property
    def video(self) -> video.VideoResourceWithRawResponse:
        from .resources.video import VideoResourceWithRawResponse

        return VideoResourceWithRawResponse(self._client.video)

    @cached_property
    def robots(self) -> robots.RobotsResourceWithRawResponse:
        from .resources.robots import RobotsResourceWithRawResponse

        return RobotsResourceWithRawResponse(self._client.robots)

    @cached_property
    def data(self) -> data.DataResourceWithRawResponse:
        from .resources.data import DataResourceWithRawResponse

        return DataResourceWithRawResponse(self._client.data)

    @cached_property
    def system(self) -> system.SystemResourceWithRawResponse:
        from .resources.system import SystemResourceWithRawResponse

        return SystemResourceWithRawResponse(self._client.system)


class AsyncMuxWithRawResponse:
    _client: AsyncMux

    def __init__(self, client: AsyncMux) -> None:
        self._client = client

    @cached_property
    def video(self) -> video.AsyncVideoResourceWithRawResponse:
        from .resources.video import AsyncVideoResourceWithRawResponse

        return AsyncVideoResourceWithRawResponse(self._client.video)

    @cached_property
    def robots(self) -> robots.AsyncRobotsResourceWithRawResponse:
        from .resources.robots import AsyncRobotsResourceWithRawResponse

        return AsyncRobotsResourceWithRawResponse(self._client.robots)

    @cached_property
    def data(self) -> data.AsyncDataResourceWithRawResponse:
        from .resources.data import AsyncDataResourceWithRawResponse

        return AsyncDataResourceWithRawResponse(self._client.data)

    @cached_property
    def system(self) -> system.AsyncSystemResourceWithRawResponse:
        from .resources.system import AsyncSystemResourceWithRawResponse

        return AsyncSystemResourceWithRawResponse(self._client.system)


class MuxWithStreamedResponse:
    _client: Mux

    def __init__(self, client: Mux) -> None:
        self._client = client

    @cached_property
    def video(self) -> video.VideoResourceWithStreamingResponse:
        from .resources.video import VideoResourceWithStreamingResponse

        return VideoResourceWithStreamingResponse(self._client.video)

    @cached_property
    def robots(self) -> robots.RobotsResourceWithStreamingResponse:
        from .resources.robots import RobotsResourceWithStreamingResponse

        return RobotsResourceWithStreamingResponse(self._client.robots)

    @cached_property
    def data(self) -> data.DataResourceWithStreamingResponse:
        from .resources.data import DataResourceWithStreamingResponse

        return DataResourceWithStreamingResponse(self._client.data)

    @cached_property
    def system(self) -> system.SystemResourceWithStreamingResponse:
        from .resources.system import SystemResourceWithStreamingResponse

        return SystemResourceWithStreamingResponse(self._client.system)


class AsyncMuxWithStreamedResponse:
    _client: AsyncMux

    def __init__(self, client: AsyncMux) -> None:
        self._client = client

    @cached_property
    def video(self) -> video.AsyncVideoResourceWithStreamingResponse:
        from .resources.video import AsyncVideoResourceWithStreamingResponse

        return AsyncVideoResourceWithStreamingResponse(self._client.video)

    @cached_property
    def robots(self) -> robots.AsyncRobotsResourceWithStreamingResponse:
        from .resources.robots import AsyncRobotsResourceWithStreamingResponse

        return AsyncRobotsResourceWithStreamingResponse(self._client.robots)

    @cached_property
    def data(self) -> data.AsyncDataResourceWithStreamingResponse:
        from .resources.data import AsyncDataResourceWithStreamingResponse

        return AsyncDataResourceWithStreamingResponse(self._client.data)

    @cached_property
    def system(self) -> system.AsyncSystemResourceWithStreamingResponse:
        from .resources.system import AsyncSystemResourceWithStreamingResponse

        return AsyncSystemResourceWithStreamingResponse(self._client.system)


Client = Mux

AsyncClient = AsyncMux
