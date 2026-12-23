# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.system import SigningKey

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSigningKeys:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Mux) -> None:
        signing_key = client.system.signing_keys.create()
        assert_matches_type(SigningKey, signing_key, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Mux) -> None:

        response = client.system.signing_keys.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        signing_key = response.parse()
        assert_matches_type(SigningKey, signing_key, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Mux) -> None:
        with client.system.signing_keys.with_streaming_response.create() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            signing_key = response.parse()
            assert_matches_type(SigningKey, signing_key, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        signing_key = client.system.signing_keys.retrieve(
            "SIGNING_KEY_ID",
        )
        assert_matches_type(SigningKey, signing_key, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.system.signing_keys.with_raw_response.retrieve(
            "SIGNING_KEY_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        signing_key = response.parse()
        assert_matches_type(SigningKey, signing_key, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.system.signing_keys.with_streaming_response.retrieve(
            "SIGNING_KEY_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            signing_key = response.parse()
            assert_matches_type(SigningKey, signing_key, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `signing_key_id` but received ''"):
            client.system.signing_keys.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        signing_key = client.system.signing_keys.list()
        assert_matches_type(SyncBasePage[SigningKey], signing_key, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        signing_key = client.system.signing_keys.list(
            limit=0,
            page=0,
        )
        assert_matches_type(SyncBasePage[SigningKey], signing_key, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.system.signing_keys.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        signing_key = response.parse()
        assert_matches_type(SyncBasePage[SigningKey], signing_key, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.system.signing_keys.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            signing_key = response.parse()
            assert_matches_type(SyncBasePage[SigningKey], signing_key, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Mux) -> None:
        signing_key = client.system.signing_keys.delete(
            "SIGNING_KEY_ID",
        )
        assert signing_key is None

    @parametrize
    def test_raw_response_delete(self, client: Mux) -> None:

        response = client.system.signing_keys.with_raw_response.delete(
            "SIGNING_KEY_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        signing_key = response.parse()
        assert signing_key is None

    @parametrize
    def test_streaming_response_delete(self, client: Mux) -> None:
        with client.system.signing_keys.with_streaming_response.delete(
            "SIGNING_KEY_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            signing_key = response.parse()
            assert signing_key is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `signing_key_id` but received ''"):
            client.system.signing_keys.with_raw_response.delete(
                "",
            )


class TestAsyncSigningKeys:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncMux) -> None:
        signing_key = await async_client.system.signing_keys.create()
        assert_matches_type(SigningKey, signing_key, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMux) -> None:

        response = await async_client.system.signing_keys.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        signing_key = await response.parse()
        assert_matches_type(SigningKey, signing_key, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMux) -> None:
        async with async_client.system.signing_keys.with_streaming_response.create() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            signing_key = await response.parse()
            assert_matches_type(SigningKey, signing_key, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        signing_key = await async_client.system.signing_keys.retrieve(
            "SIGNING_KEY_ID",
        )
        assert_matches_type(SigningKey, signing_key, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.system.signing_keys.with_raw_response.retrieve(
            "SIGNING_KEY_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        signing_key = await response.parse()
        assert_matches_type(SigningKey, signing_key, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.system.signing_keys.with_streaming_response.retrieve(
            "SIGNING_KEY_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            signing_key = await response.parse()
            assert_matches_type(SigningKey, signing_key, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `signing_key_id` but received ''"):
            await async_client.system.signing_keys.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        signing_key = await async_client.system.signing_keys.list()
        assert_matches_type(AsyncBasePage[SigningKey], signing_key, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        signing_key = await async_client.system.signing_keys.list(
            limit=0,
            page=0,
        )
        assert_matches_type(AsyncBasePage[SigningKey], signing_key, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.system.signing_keys.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        signing_key = await response.parse()
        assert_matches_type(AsyncBasePage[SigningKey], signing_key, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.system.signing_keys.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            signing_key = await response.parse()
            assert_matches_type(AsyncBasePage[SigningKey], signing_key, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncMux) -> None:
        signing_key = await async_client.system.signing_keys.delete(
            "SIGNING_KEY_ID",
        )
        assert signing_key is None

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncMux) -> None:

        response = await async_client.system.signing_keys.with_raw_response.delete(
            "SIGNING_KEY_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        signing_key = await response.parse()
        assert signing_key is None

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncMux) -> None:
        async with async_client.system.signing_keys.with_streaming_response.delete(
            "SIGNING_KEY_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            signing_key = await response.parse()
            assert signing_key is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `signing_key_id` but received ''"):
            await async_client.system.signing_keys.with_raw_response.delete(
                "",
            )
