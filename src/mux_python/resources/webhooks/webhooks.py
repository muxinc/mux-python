# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import hmac
import json
import time
import hashlib
from typing import Mapping, cast
from typing_extensions import get_args

from ..._compat import field_outer_type, get_model_fields
from ..._models import construct_type
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._exceptions import WebhookVerificationError
from ...types.webhooks.base_webhook_event import BaseWebhookEvent
from ...types.webhooks.unwrap_webhook_event import UnwrapWebhookEvent

__all__ = ["WebhooksResource", "AsyncWebhooksResource"]


class WebhooksResource(SyncAPIResource):
    def unwrap(
        self, payload: str | bytes, *, headers: Mapping[str, str], secret: str | None = None
    ) -> UnwrapWebhookEvent:
        """
        Checks that the payload was sent by Mux, raising `WebhookVerificationError` otherwise, and returns it as a typed event.

        Pass the request body exactly as it was received, not re-serialized JSON.

        An event type this version of the library does not know is returned as a `BaseWebhookEvent`, so check `event.type` before relying on an event's class.
        """
        self.verify_signature(payload, headers=headers, secret=secret)

        data = json.loads(payload)
        event = cast(
            UnwrapWebhookEvent,
            construct_type(
                type_=UnwrapWebhookEvent,
                value=data,
            ),
        )
        # An unknown type would otherwise come back as the union's first member.
        known = get_args(field_outer_type(get_model_fields(type(event))["type"]))
        if event.type not in known:
            return cast(
                UnwrapWebhookEvent,
                construct_type(
                    type_=BaseWebhookEvent,
                    value=data,
                ),
            )
        return event

    def verify_signature(self, payload: str | bytes, *, headers: Mapping[str, str], secret: str | None = None) -> None:
        """
        Validates that the given payload was sent by Mux, raising `WebhookVerificationError` otherwise.
        """
        if secret is None:
            secret = self._client.webhook_secret
            if secret is None:
                raise ValueError(
                    "Cannot verify a webhook without a secret on either the client's webhook_secret or passed in as an argument"
                )

        if isinstance(payload, bytes):
            payload = payload.decode("utf-8")

        header = next((value for name, value in headers.items() if name.lower() == "mux-signature"), None)
        if header is None:
            raise WebhookVerificationError("Could not find a mux-signature header")

        timestamp: int | None = None
        signatures: list[str] = []
        for item in header.split(","):
            name, _, value = item.strip().partition("=")
            if name == "t" and value.isdigit():
                timestamp = int(value)
            elif name == "v1":
                signatures.append(value)

        if timestamp is None:
            raise WebhookVerificationError("Unable to extract timestamp and signatures from header")
        if not signatures:
            raise WebhookVerificationError("No v1 signatures found")

        expected = hmac.new(
            secret.encode("utf-8"), f"{timestamp}.{payload}".encode("utf-8"), hashlib.sha256
        ).hexdigest()
        if not any(
            hmac.compare_digest(expected.encode("utf-8"), signature.encode("utf-8")) for signature in signatures
        ):
            raise WebhookVerificationError("No signatures found matching the expected signature for payload")

        if int(time.time()) - timestamp > 300:
            raise WebhookVerificationError("Webhook timestamp is too old")


class AsyncWebhooksResource(AsyncAPIResource):
    def unwrap(
        self, payload: str | bytes, *, headers: Mapping[str, str], secret: str | None = None
    ) -> UnwrapWebhookEvent:
        """
        Checks that the payload was sent by Mux, raising `WebhookVerificationError` otherwise, and returns it as a typed event.

        Pass the request body exactly as it was received, not re-serialized JSON.

        An event type this version of the library does not know is returned as a `BaseWebhookEvent`, so check `event.type` before relying on an event's class.
        """
        self.verify_signature(payload, headers=headers, secret=secret)

        data = json.loads(payload)
        event = cast(
            UnwrapWebhookEvent,
            construct_type(
                type_=UnwrapWebhookEvent,
                value=data,
            ),
        )
        # An unknown type would otherwise come back as the union's first member.
        known = get_args(field_outer_type(get_model_fields(type(event))["type"]))
        if event.type not in known:
            return cast(
                UnwrapWebhookEvent,
                construct_type(
                    type_=BaseWebhookEvent,
                    value=data,
                ),
            )
        return event

    def verify_signature(self, payload: str | bytes, *, headers: Mapping[str, str], secret: str | None = None) -> None:
        """
        Validates that the given payload was sent by Mux, raising `WebhookVerificationError` otherwise.
        """
        if secret is None:
            secret = self._client.webhook_secret
            if secret is None:
                raise ValueError(
                    "Cannot verify a webhook without a secret on either the client's webhook_secret or passed in as an argument"
                )

        if isinstance(payload, bytes):
            payload = payload.decode("utf-8")

        header = next((value for name, value in headers.items() if name.lower() == "mux-signature"), None)
        if header is None:
            raise WebhookVerificationError("Could not find a mux-signature header")

        timestamp: int | None = None
        signatures: list[str] = []
        for item in header.split(","):
            name, _, value = item.strip().partition("=")
            if name == "t" and value.isdigit():
                timestamp = int(value)
            elif name == "v1":
                signatures.append(value)

        if timestamp is None:
            raise WebhookVerificationError("Unable to extract timestamp and signatures from header")
        if not signatures:
            raise WebhookVerificationError("No v1 signatures found")

        expected = hmac.new(
            secret.encode("utf-8"), f"{timestamp}.{payload}".encode("utf-8"), hashlib.sha256
        ).hexdigest()
        if not any(
            hmac.compare_digest(expected.encode("utf-8"), signature.encode("utf-8")) for signature in signatures
        ):
            raise WebhookVerificationError("No signatures found matching the expected signature for payload")

        if int(time.time()) - timestamp > 300:
            raise WebhookVerificationError("Webhook timestamp is too old")
