# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncCursorPage, AsyncCursorPage
from mux_python.types.video import (
    Asset,
    Track,
    AssetShots,
    StaticRendition,
    AssetGenerateSubtitlesResponse,
    AssetRetrieveInputInfoResponse,
)
from mux_python.types.shared import PlaybackId

# pyright: reportDeprecated=false

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAssets:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Mux) -> None:
        asset = client.video.assets.create(
            inputs=[{}],
        )
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Mux) -> None:
        asset = client.video.assets.create(
            inputs=[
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
                    "url": "https://muxed.s3.amazonaws.com/leds.mp4",
                }
            ],
            advanced_playback_policies=[
                {
                    "drm_configuration_id": "drm_configuration_id",
                    "policy": "public",
                }
            ],
            copy_overlays=True,
            delivery_profile="hls_podcast",
            directives=[{"id": "id"}],
            encoding_tier="smart",
            generate_shots=True,
            input=[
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
            master_access="none",
            max_resolution_tier="1080p",
            meta={
                "creator_id": "creator_id",
                "external_id": "external_id",
                "title": "title",
            },
            mp4_support="none",
            normalize_audio=True,
            passthrough="passthrough",
            playback_policies=["public"],
            playback_policy=["public"],
            static_renditions=[
                {
                    "resolution": "highest",
                    "passthrough": "passthrough",
                }
            ],
            test=True,
            video_quality="basic",
        )
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.create(
            inputs=[{}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.create(
            inputs=[{}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(Asset, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        asset = client.video.assets.retrieve(
            "ASSET_ID",
        )
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.retrieve(
            "ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.retrieve(
            "ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(Asset, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_update(self, client: Mux) -> None:
        asset = client.video.assets.update(
            asset_id="ASSET_ID",
        )
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Mux) -> None:
        asset = client.video.assets.update(
            asset_id="ASSET_ID",
            meta={
                "creator_id": "creator_id",
                "external_id": "external_id",
                "title": "title",
            },
            passthrough="Example",
            thumbnail_time=0,
        )
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.update(
            asset_id="ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.update(
            asset_id="ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(Asset, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.update(
                asset_id="",
            )

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        asset = client.video.assets.list()
        assert_matches_type(SyncCursorPage[Asset], asset, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        asset = client.video.assets.list(
            cursor="cursor",
            limit=0,
            live_stream_id="live_stream_id",
            page=0,
            upload_id="upload_id",
        )
        assert_matches_type(SyncCursorPage[Asset], asset, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(SyncCursorPage[Asset], asset, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(SyncCursorPage[Asset], asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Mux) -> None:
        asset = client.video.assets.delete(
            "ASSET_ID",
        )
        assert asset is None

    @parametrize
    def test_raw_response_delete(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.delete(
            "ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert asset is None

    @parametrize
    def test_streaming_response_delete(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.delete(
            "ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert asset is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.delete(
                "",
            )

    @parametrize
    def test_method_create_playback_id(self, client: Mux) -> None:
        asset = client.video.assets.create_playback_id(
            asset_id="ASSET_ID",
        )
        assert_matches_type(PlaybackId, asset, path=["response"])

    @parametrize
    def test_method_create_playback_id_with_all_params(self, client: Mux) -> None:
        asset = client.video.assets.create_playback_id(
            asset_id="ASSET_ID",
            drm_configuration_id="drm_configuration_id",
            policy="public",
        )
        assert_matches_type(PlaybackId, asset, path=["response"])

    @parametrize
    def test_raw_response_create_playback_id(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.create_playback_id(
            asset_id="ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(PlaybackId, asset, path=["response"])

    @parametrize
    def test_streaming_response_create_playback_id(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.create_playback_id(
            asset_id="ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(PlaybackId, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create_playback_id(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.create_playback_id(
                asset_id="",
            )

    @parametrize
    def test_method_create_static_rendition(self, client: Mux) -> None:
        asset = client.video.assets.create_static_rendition(
            asset_id="ASSET_ID",
            resolution="highest",
        )
        assert_matches_type(StaticRendition, asset, path=["response"])

    @parametrize
    def test_method_create_static_rendition_with_all_params(self, client: Mux) -> None:
        asset = client.video.assets.create_static_rendition(
            asset_id="ASSET_ID",
            resolution="highest",
            passthrough="passthrough",
        )
        assert_matches_type(StaticRendition, asset, path=["response"])

    @parametrize
    def test_raw_response_create_static_rendition(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.create_static_rendition(
            asset_id="ASSET_ID",
            resolution="highest",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(StaticRendition, asset, path=["response"])

    @parametrize
    def test_streaming_response_create_static_rendition(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.create_static_rendition(
            asset_id="ASSET_ID",
            resolution="highest",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(StaticRendition, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create_static_rendition(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.create_static_rendition(
                asset_id="",
                resolution="highest",
            )

    @parametrize
    def test_method_create_track(self, client: Mux) -> None:
        asset = client.video.assets.create_track(
            asset_id="ASSET_ID",
            language_code="en-US",
            type="text",
            url="https://example.com/my-video-en.srt",
        )
        assert_matches_type(Track, asset, path=["response"])

    @parametrize
    def test_method_create_track_with_all_params(self, client: Mux) -> None:
        asset = client.video.assets.create_track(
            asset_id="ASSET_ID",
            language_code="en-US",
            type="text",
            url="https://example.com/my-video-en.srt",
            closed_captions=True,
            name="English",
            passthrough="English",
            text_type="subtitles",
        )
        assert_matches_type(Track, asset, path=["response"])

    @parametrize
    def test_raw_response_create_track(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.create_track(
            asset_id="ASSET_ID",
            language_code="en-US",
            type="text",
            url="https://example.com/my-video-en.srt",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(Track, asset, path=["response"])

    @parametrize
    def test_streaming_response_create_track(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.create_track(
            asset_id="ASSET_ID",
            language_code="en-US",
            type="text",
            url="https://example.com/my-video-en.srt",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(Track, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create_track(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.create_track(
                asset_id="",
                language_code="en-US",
                type="text",
                url="https://example.com/my-video-en.srt",
            )

    @parametrize
    def test_method_delete_playback_id(self, client: Mux) -> None:
        asset = client.video.assets.delete_playback_id(
            asset_id="ASSET_ID",
            playback_id="PLAYBACK_ID",
        )
        assert asset is None

    @parametrize
    def test_raw_response_delete_playback_id(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.delete_playback_id(
            asset_id="ASSET_ID",
            playback_id="PLAYBACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert asset is None

    @parametrize
    def test_streaming_response_delete_playback_id(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.delete_playback_id(
            asset_id="ASSET_ID",
            playback_id="PLAYBACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert asset is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete_playback_id(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.delete_playback_id(
                asset_id="",
                playback_id="PLAYBACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.video.assets.with_raw_response.delete_playback_id(
                asset_id="ASSET_ID",
                playback_id="",
            )

    @parametrize
    def test_method_delete_shots(self, client: Mux) -> None:
        asset = client.video.assets.delete_shots(
            "ASSET_ID",
        )
        assert asset is None

    @parametrize
    def test_raw_response_delete_shots(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.delete_shots(
            "ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert asset is None

    @parametrize
    def test_streaming_response_delete_shots(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.delete_shots(
            "ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert asset is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete_shots(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.delete_shots(
                "",
            )

    @parametrize
    def test_method_delete_static_rendition(self, client: Mux) -> None:
        asset = client.video.assets.delete_static_rendition(
            asset_id="ASSET_ID",
            static_rendition_id="STATIC_RENDITION_ID",
        )
        assert asset is None

    @parametrize
    def test_raw_response_delete_static_rendition(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.delete_static_rendition(
            asset_id="ASSET_ID",
            static_rendition_id="STATIC_RENDITION_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert asset is None

    @parametrize
    def test_streaming_response_delete_static_rendition(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.delete_static_rendition(
            asset_id="ASSET_ID",
            static_rendition_id="STATIC_RENDITION_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert asset is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete_static_rendition(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.delete_static_rendition(
                asset_id="",
                static_rendition_id="STATIC_RENDITION_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `static_rendition_id` but received ''"):
            client.video.assets.with_raw_response.delete_static_rendition(
                asset_id="ASSET_ID",
                static_rendition_id="",
            )

    @parametrize
    def test_method_delete_thumbnail_time(self, client: Mux) -> None:
        asset = client.video.assets.delete_thumbnail_time(
            "ASSET_ID",
        )
        assert asset is None

    @parametrize
    def test_raw_response_delete_thumbnail_time(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.delete_thumbnail_time(
            "ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert asset is None

    @parametrize
    def test_streaming_response_delete_thumbnail_time(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.delete_thumbnail_time(
            "ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert asset is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete_thumbnail_time(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.delete_thumbnail_time(
                "",
            )

    @parametrize
    def test_method_delete_track(self, client: Mux) -> None:
        asset = client.video.assets.delete_track(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
        )
        assert asset is None

    @parametrize
    def test_raw_response_delete_track(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.delete_track(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert asset is None

    @parametrize
    def test_streaming_response_delete_track(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.delete_track(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert asset is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete_track(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.delete_track(
                asset_id="",
                track_id="TRACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `track_id` but received ''"):
            client.video.assets.with_raw_response.delete_track(
                asset_id="ASSET_ID",
                track_id="",
            )

    @parametrize
    def test_method_generate_shots(self, client: Mux) -> None:
        asset = client.video.assets.generate_shots(
            "ASSET_ID",
        )
        assert_matches_type(AssetShots, asset, path=["response"])

    @parametrize
    def test_raw_response_generate_shots(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.generate_shots(
            "ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(AssetShots, asset, path=["response"])

    @parametrize
    def test_streaming_response_generate_shots(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.generate_shots(
            "ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(AssetShots, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_generate_shots(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.generate_shots(
                "",
            )

    @parametrize
    def test_method_generate_subtitles(self, client: Mux) -> None:
        asset = client.video.assets.generate_subtitles(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
            generated_subtitles=[{}],
        )
        assert_matches_type(AssetGenerateSubtitlesResponse, asset, path=["response"])

    @parametrize
    def test_raw_response_generate_subtitles(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.generate_subtitles(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
            generated_subtitles=[{}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(AssetGenerateSubtitlesResponse, asset, path=["response"])

    @parametrize
    def test_streaming_response_generate_subtitles(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.generate_subtitles(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
            generated_subtitles=[{}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(AssetGenerateSubtitlesResponse, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_generate_subtitles(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.generate_subtitles(
                asset_id="",
                track_id="TRACK_ID",
                generated_subtitles=[{}],
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `track_id` but received ''"):
            client.video.assets.with_raw_response.generate_subtitles(
                asset_id="ASSET_ID",
                track_id="",
                generated_subtitles=[{}],
            )

    @parametrize
    def test_method_retrieve_input_info(self, client: Mux) -> None:
        asset = client.video.assets.retrieve_input_info(
            "ASSET_ID",
        )
        assert_matches_type(AssetRetrieveInputInfoResponse, asset, path=["response"])

    @parametrize
    def test_raw_response_retrieve_input_info(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.retrieve_input_info(
            "ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(AssetRetrieveInputInfoResponse, asset, path=["response"])

    @parametrize
    def test_streaming_response_retrieve_input_info(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.retrieve_input_info(
            "ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(AssetRetrieveInputInfoResponse, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve_input_info(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.retrieve_input_info(
                "",
            )

    @parametrize
    def test_method_retrieve_playback_id(self, client: Mux) -> None:
        asset = client.video.assets.retrieve_playback_id(
            asset_id="ASSET_ID",
            playback_id="PLAYBACK_ID",
        )
        assert_matches_type(PlaybackId, asset, path=["response"])

    @parametrize
    def test_raw_response_retrieve_playback_id(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.retrieve_playback_id(
            asset_id="ASSET_ID",
            playback_id="PLAYBACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(PlaybackId, asset, path=["response"])

    @parametrize
    def test_streaming_response_retrieve_playback_id(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.retrieve_playback_id(
            asset_id="ASSET_ID",
            playback_id="PLAYBACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(PlaybackId, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve_playback_id(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.retrieve_playback_id(
                asset_id="",
                playback_id="PLAYBACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.video.assets.with_raw_response.retrieve_playback_id(
                asset_id="ASSET_ID",
                playback_id="",
            )

    @parametrize
    def test_method_retrieve_shots(self, client: Mux) -> None:
        asset = client.video.assets.retrieve_shots(
            "ASSET_ID",
        )
        assert_matches_type(AssetShots, asset, path=["response"])

    @parametrize
    def test_raw_response_retrieve_shots(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.retrieve_shots(
            "ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(AssetShots, asset, path=["response"])

    @parametrize
    def test_streaming_response_retrieve_shots(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.retrieve_shots(
            "ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(AssetShots, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve_shots(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.retrieve_shots(
                "",
            )

    @parametrize
    def test_method_update_master_access(self, client: Mux) -> None:
        asset = client.video.assets.update_master_access(
            asset_id="ASSET_ID",
            master_access="temporary",
        )
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    def test_raw_response_update_master_access(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.update_master_access(
            asset_id="ASSET_ID",
            master_access="temporary",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    def test_streaming_response_update_master_access(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.update_master_access(
            asset_id="ASSET_ID",
            master_access="temporary",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(Asset, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_master_access(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.update_master_access(
                asset_id="",
                master_access="temporary",
            )

    @parametrize
    def test_method_update_mp4_support(self, client: Mux) -> None:
        with pytest.warns(DeprecationWarning):
            asset = client.video.assets.update_mp4_support(
                asset_id="ASSET_ID",
                mp4_support="capped-1080p",
            )

        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    def test_raw_response_update_mp4_support(self, client: Mux) -> None:

        with pytest.warns(DeprecationWarning):
            response = client.video.assets.with_raw_response.update_mp4_support(
                asset_id="ASSET_ID",
                mp4_support="capped-1080p",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    def test_streaming_response_update_mp4_support(self, client: Mux) -> None:
        with pytest.warns(DeprecationWarning):
            with client.video.assets.with_streaming_response.update_mp4_support(
                asset_id="ASSET_ID",
                mp4_support="capped-1080p",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                asset = response.parse()
                assert_matches_type(Asset, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_mp4_support(self, client: Mux) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
                client.video.assets.with_raw_response.update_mp4_support(
                    asset_id="",
                    mp4_support="capped-1080p",
                )

    @parametrize
    def test_method_update_track(self, client: Mux) -> None:
        asset = client.video.assets.update_track(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
        )
        assert_matches_type(Track, asset, path=["response"])

    @parametrize
    def test_method_update_track_with_all_params(self, client: Mux) -> None:
        asset = client.video.assets.update_track(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
            closed_captions=True,
            language_code="en-US",
            name="English",
            passthrough="passthrough",
        )
        assert_matches_type(Track, asset, path=["response"])

    @parametrize
    def test_raw_response_update_track(self, client: Mux) -> None:

        response = client.video.assets.with_raw_response.update_track(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(Track, asset, path=["response"])

    @parametrize
    def test_streaming_response_update_track(self, client: Mux) -> None:
        with client.video.assets.with_streaming_response.update_track(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(Track, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_track(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.video.assets.with_raw_response.update_track(
                asset_id="",
                track_id="TRACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `track_id` but received ''"):
            client.video.assets.with_raw_response.update_track(
                asset_id="ASSET_ID",
                track_id="",
            )


class TestAsyncAssets:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.create(
            inputs=[{}],
        )
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.create(
            inputs=[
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
                    "url": "https://muxed.s3.amazonaws.com/leds.mp4",
                }
            ],
            advanced_playback_policies=[
                {
                    "drm_configuration_id": "drm_configuration_id",
                    "policy": "public",
                }
            ],
            copy_overlays=True,
            delivery_profile="hls_podcast",
            directives=[{"id": "id"}],
            encoding_tier="smart",
            generate_shots=True,
            input=[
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
            master_access="none",
            max_resolution_tier="1080p",
            meta={
                "creator_id": "creator_id",
                "external_id": "external_id",
                "title": "title",
            },
            mp4_support="none",
            normalize_audio=True,
            passthrough="passthrough",
            playback_policies=["public"],
            playback_policy=["public"],
            static_renditions=[
                {
                    "resolution": "highest",
                    "passthrough": "passthrough",
                }
            ],
            test=True,
            video_quality="basic",
        )
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.create(
            inputs=[{}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.create(
            inputs=[{}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(Asset, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.retrieve(
            "ASSET_ID",
        )
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.retrieve(
            "ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.retrieve(
            "ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(Asset, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.update(
            asset_id="ASSET_ID",
        )
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.update(
            asset_id="ASSET_ID",
            meta={
                "creator_id": "creator_id",
                "external_id": "external_id",
                "title": "title",
            },
            passthrough="Example",
            thumbnail_time=0,
        )
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.update(
            asset_id="ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.update(
            asset_id="ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(Asset, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.update(
                asset_id="",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.list()
        assert_matches_type(AsyncCursorPage[Asset], asset, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.list(
            cursor="cursor",
            limit=0,
            live_stream_id="live_stream_id",
            page=0,
            upload_id="upload_id",
        )
        assert_matches_type(AsyncCursorPage[Asset], asset, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(AsyncCursorPage[Asset], asset, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(AsyncCursorPage[Asset], asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.delete(
            "ASSET_ID",
        )
        assert asset is None

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.delete(
            "ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert asset is None

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.delete(
            "ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert asset is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.delete(
                "",
            )

    @parametrize
    async def test_method_create_playback_id(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.create_playback_id(
            asset_id="ASSET_ID",
        )
        assert_matches_type(PlaybackId, asset, path=["response"])

    @parametrize
    async def test_method_create_playback_id_with_all_params(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.create_playback_id(
            asset_id="ASSET_ID",
            drm_configuration_id="drm_configuration_id",
            policy="public",
        )
        assert_matches_type(PlaybackId, asset, path=["response"])

    @parametrize
    async def test_raw_response_create_playback_id(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.create_playback_id(
            asset_id="ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(PlaybackId, asset, path=["response"])

    @parametrize
    async def test_streaming_response_create_playback_id(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.create_playback_id(
            asset_id="ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(PlaybackId, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create_playback_id(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.create_playback_id(
                asset_id="",
            )

    @parametrize
    async def test_method_create_static_rendition(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.create_static_rendition(
            asset_id="ASSET_ID",
            resolution="highest",
        )
        assert_matches_type(StaticRendition, asset, path=["response"])

    @parametrize
    async def test_method_create_static_rendition_with_all_params(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.create_static_rendition(
            asset_id="ASSET_ID",
            resolution="highest",
            passthrough="passthrough",
        )
        assert_matches_type(StaticRendition, asset, path=["response"])

    @parametrize
    async def test_raw_response_create_static_rendition(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.create_static_rendition(
            asset_id="ASSET_ID",
            resolution="highest",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(StaticRendition, asset, path=["response"])

    @parametrize
    async def test_streaming_response_create_static_rendition(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.create_static_rendition(
            asset_id="ASSET_ID",
            resolution="highest",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(StaticRendition, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create_static_rendition(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.create_static_rendition(
                asset_id="",
                resolution="highest",
            )

    @parametrize
    async def test_method_create_track(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.create_track(
            asset_id="ASSET_ID",
            language_code="en-US",
            type="text",
            url="https://example.com/my-video-en.srt",
        )
        assert_matches_type(Track, asset, path=["response"])

    @parametrize
    async def test_method_create_track_with_all_params(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.create_track(
            asset_id="ASSET_ID",
            language_code="en-US",
            type="text",
            url="https://example.com/my-video-en.srt",
            closed_captions=True,
            name="English",
            passthrough="English",
            text_type="subtitles",
        )
        assert_matches_type(Track, asset, path=["response"])

    @parametrize
    async def test_raw_response_create_track(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.create_track(
            asset_id="ASSET_ID",
            language_code="en-US",
            type="text",
            url="https://example.com/my-video-en.srt",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(Track, asset, path=["response"])

    @parametrize
    async def test_streaming_response_create_track(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.create_track(
            asset_id="ASSET_ID",
            language_code="en-US",
            type="text",
            url="https://example.com/my-video-en.srt",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(Track, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create_track(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.create_track(
                asset_id="",
                language_code="en-US",
                type="text",
                url="https://example.com/my-video-en.srt",
            )

    @parametrize
    async def test_method_delete_playback_id(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.delete_playback_id(
            asset_id="ASSET_ID",
            playback_id="PLAYBACK_ID",
        )
        assert asset is None

    @parametrize
    async def test_raw_response_delete_playback_id(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.delete_playback_id(
            asset_id="ASSET_ID",
            playback_id="PLAYBACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert asset is None

    @parametrize
    async def test_streaming_response_delete_playback_id(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.delete_playback_id(
            asset_id="ASSET_ID",
            playback_id="PLAYBACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert asset is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete_playback_id(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.delete_playback_id(
                asset_id="",
                playback_id="PLAYBACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.video.assets.with_raw_response.delete_playback_id(
                asset_id="ASSET_ID",
                playback_id="",
            )

    @parametrize
    async def test_method_delete_shots(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.delete_shots(
            "ASSET_ID",
        )
        assert asset is None

    @parametrize
    async def test_raw_response_delete_shots(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.delete_shots(
            "ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert asset is None

    @parametrize
    async def test_streaming_response_delete_shots(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.delete_shots(
            "ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert asset is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete_shots(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.delete_shots(
                "",
            )

    @parametrize
    async def test_method_delete_static_rendition(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.delete_static_rendition(
            asset_id="ASSET_ID",
            static_rendition_id="STATIC_RENDITION_ID",
        )
        assert asset is None

    @parametrize
    async def test_raw_response_delete_static_rendition(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.delete_static_rendition(
            asset_id="ASSET_ID",
            static_rendition_id="STATIC_RENDITION_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert asset is None

    @parametrize
    async def test_streaming_response_delete_static_rendition(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.delete_static_rendition(
            asset_id="ASSET_ID",
            static_rendition_id="STATIC_RENDITION_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert asset is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete_static_rendition(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.delete_static_rendition(
                asset_id="",
                static_rendition_id="STATIC_RENDITION_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `static_rendition_id` but received ''"):
            await async_client.video.assets.with_raw_response.delete_static_rendition(
                asset_id="ASSET_ID",
                static_rendition_id="",
            )

    @parametrize
    async def test_method_delete_thumbnail_time(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.delete_thumbnail_time(
            "ASSET_ID",
        )
        assert asset is None

    @parametrize
    async def test_raw_response_delete_thumbnail_time(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.delete_thumbnail_time(
            "ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert asset is None

    @parametrize
    async def test_streaming_response_delete_thumbnail_time(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.delete_thumbnail_time(
            "ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert asset is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete_thumbnail_time(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.delete_thumbnail_time(
                "",
            )

    @parametrize
    async def test_method_delete_track(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.delete_track(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
        )
        assert asset is None

    @parametrize
    async def test_raw_response_delete_track(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.delete_track(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert asset is None

    @parametrize
    async def test_streaming_response_delete_track(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.delete_track(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert asset is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete_track(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.delete_track(
                asset_id="",
                track_id="TRACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `track_id` but received ''"):
            await async_client.video.assets.with_raw_response.delete_track(
                asset_id="ASSET_ID",
                track_id="",
            )

    @parametrize
    async def test_method_generate_shots(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.generate_shots(
            "ASSET_ID",
        )
        assert_matches_type(AssetShots, asset, path=["response"])

    @parametrize
    async def test_raw_response_generate_shots(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.generate_shots(
            "ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(AssetShots, asset, path=["response"])

    @parametrize
    async def test_streaming_response_generate_shots(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.generate_shots(
            "ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(AssetShots, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_generate_shots(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.generate_shots(
                "",
            )

    @parametrize
    async def test_method_generate_subtitles(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.generate_subtitles(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
            generated_subtitles=[{}],
        )
        assert_matches_type(AssetGenerateSubtitlesResponse, asset, path=["response"])

    @parametrize
    async def test_raw_response_generate_subtitles(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.generate_subtitles(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
            generated_subtitles=[{}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(AssetGenerateSubtitlesResponse, asset, path=["response"])

    @parametrize
    async def test_streaming_response_generate_subtitles(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.generate_subtitles(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
            generated_subtitles=[{}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(AssetGenerateSubtitlesResponse, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_generate_subtitles(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.generate_subtitles(
                asset_id="",
                track_id="TRACK_ID",
                generated_subtitles=[{}],
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `track_id` but received ''"):
            await async_client.video.assets.with_raw_response.generate_subtitles(
                asset_id="ASSET_ID",
                track_id="",
                generated_subtitles=[{}],
            )

    @parametrize
    async def test_method_retrieve_input_info(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.retrieve_input_info(
            "ASSET_ID",
        )
        assert_matches_type(AssetRetrieveInputInfoResponse, asset, path=["response"])

    @parametrize
    async def test_raw_response_retrieve_input_info(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.retrieve_input_info(
            "ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(AssetRetrieveInputInfoResponse, asset, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve_input_info(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.retrieve_input_info(
            "ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(AssetRetrieveInputInfoResponse, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve_input_info(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.retrieve_input_info(
                "",
            )

    @parametrize
    async def test_method_retrieve_playback_id(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.retrieve_playback_id(
            asset_id="ASSET_ID",
            playback_id="PLAYBACK_ID",
        )
        assert_matches_type(PlaybackId, asset, path=["response"])

    @parametrize
    async def test_raw_response_retrieve_playback_id(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.retrieve_playback_id(
            asset_id="ASSET_ID",
            playback_id="PLAYBACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(PlaybackId, asset, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve_playback_id(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.retrieve_playback_id(
            asset_id="ASSET_ID",
            playback_id="PLAYBACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(PlaybackId, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve_playback_id(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.retrieve_playback_id(
                asset_id="",
                playback_id="PLAYBACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.video.assets.with_raw_response.retrieve_playback_id(
                asset_id="ASSET_ID",
                playback_id="",
            )

    @parametrize
    async def test_method_retrieve_shots(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.retrieve_shots(
            "ASSET_ID",
        )
        assert_matches_type(AssetShots, asset, path=["response"])

    @parametrize
    async def test_raw_response_retrieve_shots(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.retrieve_shots(
            "ASSET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(AssetShots, asset, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve_shots(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.retrieve_shots(
            "ASSET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(AssetShots, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve_shots(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.retrieve_shots(
                "",
            )

    @parametrize
    async def test_method_update_master_access(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.update_master_access(
            asset_id="ASSET_ID",
            master_access="temporary",
        )
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    async def test_raw_response_update_master_access(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.update_master_access(
            asset_id="ASSET_ID",
            master_access="temporary",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    async def test_streaming_response_update_master_access(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.update_master_access(
            asset_id="ASSET_ID",
            master_access="temporary",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(Asset, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_master_access(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.update_master_access(
                asset_id="",
                master_access="temporary",
            )

    @parametrize
    async def test_method_update_mp4_support(self, async_client: AsyncMux) -> None:
        with pytest.warns(DeprecationWarning):
            asset = await async_client.video.assets.update_mp4_support(
                asset_id="ASSET_ID",
                mp4_support="capped-1080p",
            )

        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    async def test_raw_response_update_mp4_support(self, async_client: AsyncMux) -> None:

        with pytest.warns(DeprecationWarning):
            response = await async_client.video.assets.with_raw_response.update_mp4_support(
                asset_id="ASSET_ID",
                mp4_support="capped-1080p",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(Asset, asset, path=["response"])

    @parametrize
    async def test_streaming_response_update_mp4_support(self, async_client: AsyncMux) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.video.assets.with_streaming_response.update_mp4_support(
                asset_id="ASSET_ID",
                mp4_support="capped-1080p",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                asset = await response.parse()
                assert_matches_type(Asset, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_mp4_support(self, async_client: AsyncMux) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
                await async_client.video.assets.with_raw_response.update_mp4_support(
                    asset_id="",
                    mp4_support="capped-1080p",
                )

    @parametrize
    async def test_method_update_track(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.update_track(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
        )
        assert_matches_type(Track, asset, path=["response"])

    @parametrize
    async def test_method_update_track_with_all_params(self, async_client: AsyncMux) -> None:
        asset = await async_client.video.assets.update_track(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
            closed_captions=True,
            language_code="en-US",
            name="English",
            passthrough="passthrough",
        )
        assert_matches_type(Track, asset, path=["response"])

    @parametrize
    async def test_raw_response_update_track(self, async_client: AsyncMux) -> None:

        response = await async_client.video.assets.with_raw_response.update_track(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(Track, asset, path=["response"])

    @parametrize
    async def test_streaming_response_update_track(self, async_client: AsyncMux) -> None:
        async with async_client.video.assets.with_streaming_response.update_track(
            asset_id="ASSET_ID",
            track_id="TRACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(Track, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_track(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.video.assets.with_raw_response.update_track(
                asset_id="",
                track_id="TRACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `track_id` but received ''"):
            await async_client.video.assets.with_raw_response.update_track(
                asset_id="ASSET_ID",
                track_id="",
            )
