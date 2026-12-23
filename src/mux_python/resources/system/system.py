# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .webhooks import (
    WebhooksResource,
    AsyncWebhooksResource,
    WebhooksResourceWithRawResponse,
    AsyncWebhooksResourceWithRawResponse,
    WebhooksResourceWithStreamingResponse,
    AsyncWebhooksResourceWithStreamingResponse,
)
from ..._compat import cached_property
from .utilities import (
    UtilitiesResource,
    AsyncUtilitiesResource,
    UtilitiesResourceWithRawResponse,
    AsyncUtilitiesResourceWithRawResponse,
    UtilitiesResourceWithStreamingResponse,
    AsyncUtilitiesResourceWithStreamingResponse,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from .signing_keys import (
    SigningKeysResource,
    AsyncSigningKeysResource,
    SigningKeysResourceWithRawResponse,
    AsyncSigningKeysResourceWithRawResponse,
    SigningKeysResourceWithStreamingResponse,
    AsyncSigningKeysResourceWithStreamingResponse,
)
from .usage_exports import (
    UsageExportsResource,
    AsyncUsageExportsResource,
    UsageExportsResourceWithRawResponse,
    AsyncUsageExportsResourceWithRawResponse,
    UsageExportsResourceWithStreamingResponse,
    AsyncUsageExportsResourceWithStreamingResponse,
)

__all__ = ["SystemResource", "AsyncSystemResource"]


class SystemResource(SyncAPIResource):
    @cached_property
    def signing_keys(self) -> SigningKeysResource:
        """
        Signing keys are used to sign JSON Web Tokens (JWTs) for securing certain requests, such as secure playback URLs and access to real-time viewer counts in Mux Data. **One signing key can be used to sign multiple requests - you probably only need one active at a time.** However, you can create multiple signing keys to enable key rotation, creating a new key and deleting the old only after any existing signed requests have expired.
        """
        return SigningKeysResource(self._client)

    @cached_property
    def utilities(self) -> UtilitiesResource:
        """Collection of utility methods for using Mux APIs.

        There's only one thing in here right now, maybe there will be more later.
        """
        return UtilitiesResource(self._client)

    @cached_property
    def usage_exports(self) -> UsageExportsResource:
        """
        Usage Exports provide programmatic access to your organization's billing usage data. The Usage Exports feature must be enabled for your organization in the Mux Dashboard under **Usage > Exports**.
        """
        return UsageExportsResource(self._client)

    @cached_property
    def webhooks(self) -> WebhooksResource:
        """
        Webhook endpoints allow you to configure URLs where Mux will send notifications about events in your environment (e.g. asset ready, live stream active). Requires an access token with `system:read` and/or `system:write` permissions.
        """
        return WebhooksResource(self._client)

    @cached_property
    def with_raw_response(self) -> SystemResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return SystemResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SystemResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return SystemResourceWithStreamingResponse(self)


class AsyncSystemResource(AsyncAPIResource):
    @cached_property
    def signing_keys(self) -> AsyncSigningKeysResource:
        """
        Signing keys are used to sign JSON Web Tokens (JWTs) for securing certain requests, such as secure playback URLs and access to real-time viewer counts in Mux Data. **One signing key can be used to sign multiple requests - you probably only need one active at a time.** However, you can create multiple signing keys to enable key rotation, creating a new key and deleting the old only after any existing signed requests have expired.
        """
        return AsyncSigningKeysResource(self._client)

    @cached_property
    def utilities(self) -> AsyncUtilitiesResource:
        """Collection of utility methods for using Mux APIs.

        There's only one thing in here right now, maybe there will be more later.
        """
        return AsyncUtilitiesResource(self._client)

    @cached_property
    def usage_exports(self) -> AsyncUsageExportsResource:
        """
        Usage Exports provide programmatic access to your organization's billing usage data. The Usage Exports feature must be enabled for your organization in the Mux Dashboard under **Usage > Exports**.
        """
        return AsyncUsageExportsResource(self._client)

    @cached_property
    def webhooks(self) -> AsyncWebhooksResource:
        """
        Webhook endpoints allow you to configure URLs where Mux will send notifications about events in your environment (e.g. asset ready, live stream active). Requires an access token with `system:read` and/or `system:write` permissions.
        """
        return AsyncWebhooksResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncSystemResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSystemResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSystemResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncSystemResourceWithStreamingResponse(self)


class SystemResourceWithRawResponse:
    def __init__(self, system: SystemResource) -> None:
        self._system = system

    @cached_property
    def signing_keys(self) -> SigningKeysResourceWithRawResponse:
        """
        Signing keys are used to sign JSON Web Tokens (JWTs) for securing certain requests, such as secure playback URLs and access to real-time viewer counts in Mux Data. **One signing key can be used to sign multiple requests - you probably only need one active at a time.** However, you can create multiple signing keys to enable key rotation, creating a new key and deleting the old only after any existing signed requests have expired.
        """
        return SigningKeysResourceWithRawResponse(self._system.signing_keys)

    @cached_property
    def utilities(self) -> UtilitiesResourceWithRawResponse:
        """Collection of utility methods for using Mux APIs.

        There's only one thing in here right now, maybe there will be more later.
        """
        return UtilitiesResourceWithRawResponse(self._system.utilities)

    @cached_property
    def usage_exports(self) -> UsageExportsResourceWithRawResponse:
        """
        Usage Exports provide programmatic access to your organization's billing usage data. The Usage Exports feature must be enabled for your organization in the Mux Dashboard under **Usage > Exports**.
        """
        return UsageExportsResourceWithRawResponse(self._system.usage_exports)

    @cached_property
    def webhooks(self) -> WebhooksResourceWithRawResponse:
        """
        Webhook endpoints allow you to configure URLs where Mux will send notifications about events in your environment (e.g. asset ready, live stream active). Requires an access token with `system:read` and/or `system:write` permissions.
        """
        return WebhooksResourceWithRawResponse(self._system.webhooks)


class AsyncSystemResourceWithRawResponse:
    def __init__(self, system: AsyncSystemResource) -> None:
        self._system = system

    @cached_property
    def signing_keys(self) -> AsyncSigningKeysResourceWithRawResponse:
        """
        Signing keys are used to sign JSON Web Tokens (JWTs) for securing certain requests, such as secure playback URLs and access to real-time viewer counts in Mux Data. **One signing key can be used to sign multiple requests - you probably only need one active at a time.** However, you can create multiple signing keys to enable key rotation, creating a new key and deleting the old only after any existing signed requests have expired.
        """
        return AsyncSigningKeysResourceWithRawResponse(self._system.signing_keys)

    @cached_property
    def utilities(self) -> AsyncUtilitiesResourceWithRawResponse:
        """Collection of utility methods for using Mux APIs.

        There's only one thing in here right now, maybe there will be more later.
        """
        return AsyncUtilitiesResourceWithRawResponse(self._system.utilities)

    @cached_property
    def usage_exports(self) -> AsyncUsageExportsResourceWithRawResponse:
        """
        Usage Exports provide programmatic access to your organization's billing usage data. The Usage Exports feature must be enabled for your organization in the Mux Dashboard under **Usage > Exports**.
        """
        return AsyncUsageExportsResourceWithRawResponse(self._system.usage_exports)

    @cached_property
    def webhooks(self) -> AsyncWebhooksResourceWithRawResponse:
        """
        Webhook endpoints allow you to configure URLs where Mux will send notifications about events in your environment (e.g. asset ready, live stream active). Requires an access token with `system:read` and/or `system:write` permissions.
        """
        return AsyncWebhooksResourceWithRawResponse(self._system.webhooks)


class SystemResourceWithStreamingResponse:
    def __init__(self, system: SystemResource) -> None:
        self._system = system

    @cached_property
    def signing_keys(self) -> SigningKeysResourceWithStreamingResponse:
        """
        Signing keys are used to sign JSON Web Tokens (JWTs) for securing certain requests, such as secure playback URLs and access to real-time viewer counts in Mux Data. **One signing key can be used to sign multiple requests - you probably only need one active at a time.** However, you can create multiple signing keys to enable key rotation, creating a new key and deleting the old only after any existing signed requests have expired.
        """
        return SigningKeysResourceWithStreamingResponse(self._system.signing_keys)

    @cached_property
    def utilities(self) -> UtilitiesResourceWithStreamingResponse:
        """Collection of utility methods for using Mux APIs.

        There's only one thing in here right now, maybe there will be more later.
        """
        return UtilitiesResourceWithStreamingResponse(self._system.utilities)

    @cached_property
    def usage_exports(self) -> UsageExportsResourceWithStreamingResponse:
        """
        Usage Exports provide programmatic access to your organization's billing usage data. The Usage Exports feature must be enabled for your organization in the Mux Dashboard under **Usage > Exports**.
        """
        return UsageExportsResourceWithStreamingResponse(self._system.usage_exports)

    @cached_property
    def webhooks(self) -> WebhooksResourceWithStreamingResponse:
        """
        Webhook endpoints allow you to configure URLs where Mux will send notifications about events in your environment (e.g. asset ready, live stream active). Requires an access token with `system:read` and/or `system:write` permissions.
        """
        return WebhooksResourceWithStreamingResponse(self._system.webhooks)


class AsyncSystemResourceWithStreamingResponse:
    def __init__(self, system: AsyncSystemResource) -> None:
        self._system = system

    @cached_property
    def signing_keys(self) -> AsyncSigningKeysResourceWithStreamingResponse:
        """
        Signing keys are used to sign JSON Web Tokens (JWTs) for securing certain requests, such as secure playback URLs and access to real-time viewer counts in Mux Data. **One signing key can be used to sign multiple requests - you probably only need one active at a time.** However, you can create multiple signing keys to enable key rotation, creating a new key and deleting the old only after any existing signed requests have expired.
        """
        return AsyncSigningKeysResourceWithStreamingResponse(self._system.signing_keys)

    @cached_property
    def utilities(self) -> AsyncUtilitiesResourceWithStreamingResponse:
        """Collection of utility methods for using Mux APIs.

        There's only one thing in here right now, maybe there will be more later.
        """
        return AsyncUtilitiesResourceWithStreamingResponse(self._system.utilities)

    @cached_property
    def usage_exports(self) -> AsyncUsageExportsResourceWithStreamingResponse:
        """
        Usage Exports provide programmatic access to your organization's billing usage data. The Usage Exports feature must be enabled for your organization in the Mux Dashboard under **Usage > Exports**.
        """
        return AsyncUsageExportsResourceWithStreamingResponse(self._system.usage_exports)

    @cached_property
    def webhooks(self) -> AsyncWebhooksResourceWithStreamingResponse:
        """
        Webhook endpoints allow you to configure URLs where Mux will send notifications about events in your environment (e.g. asset ready, live stream active). Requires an access token with `system:read` and/or `system:write` permissions.
        """
        return AsyncWebhooksResourceWithStreamingResponse(self._system.webhooks)
