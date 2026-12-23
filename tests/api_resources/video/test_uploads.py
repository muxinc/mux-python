# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.video import Upload

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestUploads:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Mux) -> None:
        upload = client.video.uploads.create(
            cors_origin="https://example.com/",
        )
        assert_matches_type(Upload, upload, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Mux) -> None:
        upload = client.video.uploads.create(
            cors_origin="https://example.com/",
            new_asset_settings={
                "advanced_playback_policies": [
                    {
                        "drm_configuration_id": "drm_configuration_id",
                        "policy": "public",
                    }
                ],
                "copy_overlays": True,
                "delivery_profile": "hls_podcast",
                "directives": [{"id": "id"}],
                "encoding_tier": "smart",
                "generate_shots": True,
                "input": [
                    {
                        "closed_captions": True,
                        "end_time": 0,
                        "generated_subtitles": [
                            {
                                "language_code": "en",
                                "name": "name",
                                "passthrough": "passthrough",
                            }
                        ],
                        "language_code": "language_code",
                        "name": "name",
                        "overlay_settings": {
                            "height": "height",
                            "horizontal_align": "left",
                            "horizontal_margin": "horizontal_margin",
                            "opacity": "opacity",
                            "vertical_align": "top",
                            "vertical_margin": "vertical_margin",
                            "width": "width",
                        },
                        "passthrough": "passthrough",
                        "start_time": 0,
                        "text_type": "subtitles",
                        "type": "video",
                        "url": "url",
                    }
                ],
                "inputs": [
                    {
                        "closed_captions": True,
                        "end_time": 0,
                        "generated_subtitles": [
                            {
                                "language_code": "en",
                                "name": "name",
                                "passthrough": "passthrough",
                            }
                        ],
                        "language_code": "language_code",
                        "name": "name",
                        "overlay_settings": {
                            "height": "height",
                            "horizontal_align": "left",
                            "horizontal_margin": "horizontal_margin",
                            "opacity": "opacity",
                            "vertical_align": "top",
                            "vertical_margin": "vertical_margin",
                            "width": "width",
                        },
                        "passthrough": "passthrough",
                        "start_time": 0,
                        "text_type": "subtitles",
                        "type": "video",
                        "url": "url",
                    }
                ],
                "master_access": "none",
                "max_resolution_tier": "1080p",
                "meta": {
                    "creator_id": "creator_id",
                    "external_id": "external_id",
                    "title": "title",
                },
                "mp4_support": "none",
                "normalize_audio": True,
                "passthrough": "passthrough",
                "playback_policies": ["public"],
                "playback_policy": ["public"],
                "static_renditions": [
                    {
                        "resolution": "highest",
                        "passthrough": "passthrough",
                    }
                ],
                "test": True,
                "video_quality": "basic",
            },
            test=True,
            url_timeout=60,
        )
        assert_matches_type(Upload, upload, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Mux) -> None:

        response = client.video.uploads.with_raw_response.create(
            cors_origin="https://example.com/",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = response.parse()
        assert_matches_type(Upload, upload, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Mux) -> None:
        with client.video.uploads.with_streaming_response.create(
            cors_origin="https://example.com/",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = response.parse()
            assert_matches_type(Upload, upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        upload = client.video.uploads.retrieve(
            "abcd1234",
        )
        assert_matches_type(Upload, upload, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.video.uploads.with_raw_response.retrieve(
            "abcd1234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = response.parse()
        assert_matches_type(Upload, upload, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.video.uploads.with_streaming_response.retrieve(
            "abcd1234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = response.parse()
            assert_matches_type(Upload, upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `upload_id` but received ''"):
            client.video.uploads.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        upload = client.video.uploads.list()
        assert_matches_type(SyncBasePage[Upload], upload, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        upload = client.video.uploads.list(
            limit=0,
            page=0,
        )
        assert_matches_type(SyncBasePage[Upload], upload, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.video.uploads.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = response.parse()
        assert_matches_type(SyncBasePage[Upload], upload, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.video.uploads.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = response.parse()
            assert_matches_type(SyncBasePage[Upload], upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_cancel(self, client: Mux) -> None:
        upload = client.video.uploads.cancel(
            "abcd1234",
        )
        assert_matches_type(Upload, upload, path=["response"])

    @parametrize
    def test_raw_response_cancel(self, client: Mux) -> None:

        response = client.video.uploads.with_raw_response.cancel(
            "abcd1234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = response.parse()
        assert_matches_type(Upload, upload, path=["response"])

    @parametrize
    def test_streaming_response_cancel(self, client: Mux) -> None:
        with client.video.uploads.with_streaming_response.cancel(
            "abcd1234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = response.parse()
            assert_matches_type(Upload, upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_cancel(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `upload_id` but received ''"):
            client.video.uploads.with_raw_response.cancel(
                "",
            )


class TestAsyncUploads:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncMux) -> None:
        upload = await async_client.video.uploads.create(
            cors_origin="https://example.com/",
        )
        assert_matches_type(Upload, upload, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncMux) -> None:
        upload = await async_client.video.uploads.create(
            cors_origin="https://example.com/",
            new_asset_settings={
                "advanced_playback_policies": [
                    {
                        "drm_configuration_id": "drm_configuration_id",
                        "policy": "public",
                    }
                ],
                "copy_overlays": True,
                "delivery_profile": "hls_podcast",
                "directives": [{"id": "id"}],
                "encoding_tier": "smart",
                "generate_shots": True,
                "input": [
                    {
                        "closed_captions": True,
                        "end_time": 0,
                        "generated_subtitles": [
                            {
                                "language_code": "en",
                                "name": "name",
                                "passthrough": "passthrough",
                            }
                        ],
                        "language_code": "language_code",
                        "name": "name",
                        "overlay_settings": {
                            "height": "height",
                            "horizontal_align": "left",
                            "horizontal_margin": "horizontal_margin",
                            "opacity": "opacity",
                            "vertical_align": "top",
                            "vertical_margin": "vertical_margin",
                            "width": "width",
                        },
                        "passthrough": "passthrough",
                        "start_time": 0,
                        "text_type": "subtitles",
                        "type": "video",
                        "url": "url",
                    }
                ],
                "inputs": [
                    {
                        "closed_captions": True,
                        "end_time": 0,
                        "generated_subtitles": [
                            {
                                "language_code": "en",
                                "name": "name",
                                "passthrough": "passthrough",
                            }
                        ],
                        "language_code": "language_code",
                        "name": "name",
                        "overlay_settings": {
                            "height": "height",
                            "horizontal_align": "left",
                            "horizontal_margin": "horizontal_margin",
                            "opacity": "opacity",
                            "vertical_align": "top",
                            "vertical_margin": "vertical_margin",
                            "width": "width",
                        },
                        "passthrough": "passthrough",
                        "start_time": 0,
                        "text_type": "subtitles",
                        "type": "video",
                        "url": "url",
                    }
                ],
                "master_access": "none",
                "max_resolution_tier": "1080p",
                "meta": {
                    "creator_id": "creator_id",
                    "external_id": "external_id",
                    "title": "title",
                },
                "mp4_support": "none",
                "normalize_audio": True,
                "passthrough": "passthrough",
                "playback_policies": ["public"],
                "playback_policy": ["public"],
                "static_renditions": [
                    {
                        "resolution": "highest",
                        "passthrough": "passthrough",
                    }
                ],
                "test": True,
                "video_quality": "basic",
            },
            test=True,
            url_timeout=60,
        )
        assert_matches_type(Upload, upload, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMux) -> None:

        response = await async_client.video.uploads.with_raw_response.create(
            cors_origin="https://example.com/",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = await response.parse()
        assert_matches_type(Upload, upload, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMux) -> None:
        async with async_client.video.uploads.with_streaming_response.create(
            cors_origin="https://example.com/",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = await response.parse()
            assert_matches_type(Upload, upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        upload = await async_client.video.uploads.retrieve(
            "abcd1234",
        )
        assert_matches_type(Upload, upload, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.video.uploads.with_raw_response.retrieve(
            "abcd1234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = await response.parse()
        assert_matches_type(Upload, upload, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.video.uploads.with_streaming_response.retrieve(
            "abcd1234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = await response.parse()
            assert_matches_type(Upload, upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `upload_id` but received ''"):
            await async_client.video.uploads.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        upload = await async_client.video.uploads.list()
        assert_matches_type(AsyncBasePage[Upload], upload, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        upload = await async_client.video.uploads.list(
            limit=0,
            page=0,
        )
        assert_matches_type(AsyncBasePage[Upload], upload, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.video.uploads.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = await response.parse()
        assert_matches_type(AsyncBasePage[Upload], upload, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.video.uploads.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = await response.parse()
            assert_matches_type(AsyncBasePage[Upload], upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_cancel(self, async_client: AsyncMux) -> None:
        upload = await async_client.video.uploads.cancel(
            "abcd1234",
        )
        assert_matches_type(Upload, upload, path=["response"])

    @parametrize
    async def test_raw_response_cancel(self, async_client: AsyncMux) -> None:

        response = await async_client.video.uploads.with_raw_response.cancel(
            "abcd1234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = await response.parse()
        assert_matches_type(Upload, upload, path=["response"])

    @parametrize
    async def test_streaming_response_cancel(self, async_client: AsyncMux) -> None:
        async with async_client.video.uploads.with_streaming_response.cancel(
            "abcd1234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = await response.parse()
            assert_matches_type(Upload, upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_cancel(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `upload_id` but received ''"):
            await async_client.video.uploads.with_raw_response.cancel(
                "",
            )
