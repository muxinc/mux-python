# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, Optional, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.system import Webhook

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestWebhooks:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Mux) -> None:
        webhook = client.system.webhooks.create(
            address="https://example.com/webhook",
        )
        assert_matches_type(Optional[Webhook], webhook, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Mux) -> None:

        response = client.system.webhooks.with_raw_response.create(
            address="https://example.com/webhook",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = response.parse()
        assert_matches_type(Optional[Webhook], webhook, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Mux) -> None:
        with client.system.webhooks.with_streaming_response.create(
            address="https://example.com/webhook",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = response.parse()
            assert_matches_type(Optional[Webhook], webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        webhook = client.system.webhooks.retrieve(
            "WEBHOOK_ID",
        )
        assert_matches_type(Optional[Webhook], webhook, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.system.webhooks.with_raw_response.retrieve(
            "WEBHOOK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = response.parse()
        assert_matches_type(Optional[Webhook], webhook, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.system.webhooks.with_streaming_response.retrieve(
            "WEBHOOK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = response.parse()
            assert_matches_type(Optional[Webhook], webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `webhook_id` but received ''"):
            client.system.webhooks.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_update(self, client: Mux) -> None:
        webhook = client.system.webhooks.update(
            webhook_id="WEBHOOK_ID",
        )
        assert_matches_type(Optional[Webhook], webhook, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Mux) -> None:
        webhook = client.system.webhooks.update(
            webhook_id="WEBHOOK_ID",
            address="https://example.com/new-webhook",
            enabled=False,
        )
        assert_matches_type(Optional[Webhook], webhook, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Mux) -> None:

        response = client.system.webhooks.with_raw_response.update(
            webhook_id="WEBHOOK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = response.parse()
        assert_matches_type(Optional[Webhook], webhook, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Mux) -> None:
        with client.system.webhooks.with_streaming_response.update(
            webhook_id="WEBHOOK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = response.parse()
            assert_matches_type(Optional[Webhook], webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `webhook_id` but received ''"):
            client.system.webhooks.with_raw_response.update(
                webhook_id="",
            )

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        webhook = client.system.webhooks.list()
        assert_matches_type(SyncBasePage[Webhook], webhook, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        webhook = client.system.webhooks.list(
            limit=0,
            page=0,
        )
        assert_matches_type(SyncBasePage[Webhook], webhook, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.system.webhooks.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = response.parse()
        assert_matches_type(SyncBasePage[Webhook], webhook, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.system.webhooks.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = response.parse()
            assert_matches_type(SyncBasePage[Webhook], webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Mux) -> None:
        webhook = client.system.webhooks.delete(
            "WEBHOOK_ID",
        )
        assert webhook is None

    @parametrize
    def test_raw_response_delete(self, client: Mux) -> None:

        response = client.system.webhooks.with_raw_response.delete(
            "WEBHOOK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = response.parse()
        assert webhook is None

    @parametrize
    def test_streaming_response_delete(self, client: Mux) -> None:
        with client.system.webhooks.with_streaming_response.delete(
            "WEBHOOK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = response.parse()
            assert webhook is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `webhook_id` but received ''"):
            client.system.webhooks.with_raw_response.delete(
                "",
            )


class TestAsyncWebhooks:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncMux) -> None:
        webhook = await async_client.system.webhooks.create(
            address="https://example.com/webhook",
        )
        assert_matches_type(Optional[Webhook], webhook, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMux) -> None:

        response = await async_client.system.webhooks.with_raw_response.create(
            address="https://example.com/webhook",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = await response.parse()
        assert_matches_type(Optional[Webhook], webhook, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMux) -> None:
        async with async_client.system.webhooks.with_streaming_response.create(
            address="https://example.com/webhook",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = await response.parse()
            assert_matches_type(Optional[Webhook], webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        webhook = await async_client.system.webhooks.retrieve(
            "WEBHOOK_ID",
        )
        assert_matches_type(Optional[Webhook], webhook, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.system.webhooks.with_raw_response.retrieve(
            "WEBHOOK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = await response.parse()
        assert_matches_type(Optional[Webhook], webhook, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.system.webhooks.with_streaming_response.retrieve(
            "WEBHOOK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = await response.parse()
            assert_matches_type(Optional[Webhook], webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `webhook_id` but received ''"):
            await async_client.system.webhooks.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncMux) -> None:
        webhook = await async_client.system.webhooks.update(
            webhook_id="WEBHOOK_ID",
        )
        assert_matches_type(Optional[Webhook], webhook, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncMux) -> None:
        webhook = await async_client.system.webhooks.update(
            webhook_id="WEBHOOK_ID",
            address="https://example.com/new-webhook",
            enabled=False,
        )
        assert_matches_type(Optional[Webhook], webhook, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncMux) -> None:

        response = await async_client.system.webhooks.with_raw_response.update(
            webhook_id="WEBHOOK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = await response.parse()
        assert_matches_type(Optional[Webhook], webhook, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncMux) -> None:
        async with async_client.system.webhooks.with_streaming_response.update(
            webhook_id="WEBHOOK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = await response.parse()
            assert_matches_type(Optional[Webhook], webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `webhook_id` but received ''"):
            await async_client.system.webhooks.with_raw_response.update(
                webhook_id="",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        webhook = await async_client.system.webhooks.list()
        assert_matches_type(AsyncBasePage[Webhook], webhook, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        webhook = await async_client.system.webhooks.list(
            limit=0,
            page=0,
        )
        assert_matches_type(AsyncBasePage[Webhook], webhook, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.system.webhooks.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = await response.parse()
        assert_matches_type(AsyncBasePage[Webhook], webhook, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.system.webhooks.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = await response.parse()
            assert_matches_type(AsyncBasePage[Webhook], webhook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncMux) -> None:
        webhook = await async_client.system.webhooks.delete(
            "WEBHOOK_ID",
        )
        assert webhook is None

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncMux) -> None:

        response = await async_client.system.webhooks.with_raw_response.delete(
            "WEBHOOK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        webhook = await response.parse()
        assert webhook is None

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncMux) -> None:
        async with async_client.system.webhooks.with_streaming_response.delete(
            "WEBHOOK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            webhook = await response.parse()
            assert webhook is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `webhook_id` but received ''"):
            await async_client.system.webhooks.with_raw_response.delete(
                "",
            )
