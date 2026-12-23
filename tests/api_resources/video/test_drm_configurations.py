# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.video import DRMConfiguration

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestDRMConfigurations:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        drm_configuration = client.video.drm_configurations.retrieve(
            "DRM_CONFIGURATION_ID",
        )
        assert_matches_type(DRMConfiguration, drm_configuration, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.video.drm_configurations.with_raw_response.retrieve(
            "DRM_CONFIGURATION_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        drm_configuration = response.parse()
        assert_matches_type(DRMConfiguration, drm_configuration, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.video.drm_configurations.with_streaming_response.retrieve(
            "DRM_CONFIGURATION_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            drm_configuration = response.parse()
            assert_matches_type(DRMConfiguration, drm_configuration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `drm_configuration_id` but received ''"):
            client.video.drm_configurations.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        drm_configuration = client.video.drm_configurations.list()
        assert_matches_type(SyncBasePage[DRMConfiguration], drm_configuration, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        drm_configuration = client.video.drm_configurations.list(
            limit=0,
            page=0,
        )
        assert_matches_type(SyncBasePage[DRMConfiguration], drm_configuration, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.video.drm_configurations.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        drm_configuration = response.parse()
        assert_matches_type(SyncBasePage[DRMConfiguration], drm_configuration, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.video.drm_configurations.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            drm_configuration = response.parse()
            assert_matches_type(SyncBasePage[DRMConfiguration], drm_configuration, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncDRMConfigurations:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        drm_configuration = await async_client.video.drm_configurations.retrieve(
            "DRM_CONFIGURATION_ID",
        )
        assert_matches_type(DRMConfiguration, drm_configuration, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.video.drm_configurations.with_raw_response.retrieve(
            "DRM_CONFIGURATION_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        drm_configuration = await response.parse()
        assert_matches_type(DRMConfiguration, drm_configuration, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.video.drm_configurations.with_streaming_response.retrieve(
            "DRM_CONFIGURATION_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            drm_configuration = await response.parse()
            assert_matches_type(DRMConfiguration, drm_configuration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `drm_configuration_id` but received ''"):
            await async_client.video.drm_configurations.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        drm_configuration = await async_client.video.drm_configurations.list()
        assert_matches_type(AsyncBasePage[DRMConfiguration], drm_configuration, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        drm_configuration = await async_client.video.drm_configurations.list(
            limit=0,
            page=0,
        )
        assert_matches_type(AsyncBasePage[DRMConfiguration], drm_configuration, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.video.drm_configurations.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        drm_configuration = await response.parse()
        assert_matches_type(AsyncBasePage[DRMConfiguration], drm_configuration, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.video.drm_configurations.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            drm_configuration = await response.parse()
            assert_matches_type(AsyncBasePage[DRMConfiguration], drm_configuration, path=["response"])

        assert cast(Any, response.is_closed) is True
