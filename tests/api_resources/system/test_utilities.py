# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.types.system import UtilityWhoamiResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestUtilities:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_whoami(self, client: Mux) -> None:
        utility = client.system.utilities.whoami()
        assert_matches_type(UtilityWhoamiResponse, utility, path=["response"])

    @parametrize
    def test_raw_response_whoami(self, client: Mux) -> None:

        response = client.system.utilities.with_raw_response.whoami()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        utility = response.parse()
        assert_matches_type(UtilityWhoamiResponse, utility, path=["response"])

    @parametrize
    def test_streaming_response_whoami(self, client: Mux) -> None:
        with client.system.utilities.with_streaming_response.whoami() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            utility = response.parse()
            assert_matches_type(UtilityWhoamiResponse, utility, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncUtilities:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_whoami(self, async_client: AsyncMux) -> None:
        utility = await async_client.system.utilities.whoami()
        assert_matches_type(UtilityWhoamiResponse, utility, path=["response"])

    @parametrize
    async def test_raw_response_whoami(self, async_client: AsyncMux) -> None:

        response = await async_client.system.utilities.with_raw_response.whoami()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        utility = await response.parse()
        assert_matches_type(UtilityWhoamiResponse, utility, path=["response"])

    @parametrize
    async def test_streaming_response_whoami(self, async_client: AsyncMux) -> None:
        async with async_client.system.utilities.with_streaming_response.whoami() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            utility = await response.parse()
            assert_matches_type(UtilityWhoamiResponse, utility, path=["response"])

        assert cast(Any, response.is_closed) is True
