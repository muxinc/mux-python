# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.video import (
    LiveStream,
    SimulcastTarget,
)
from mux_python.types.shared import PlaybackId

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestLiveStreams:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Mux) -> None:
        live_stream = client.video.live_streams.create()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Mux) -> None:
        live_stream = client.video.live_streams.create(
            advanced_playback_policies=[
                {
                    "drm_configuration_id": "drm_configuration_id",
                    "policy": "public",
                }
            ],
            audio_only=True,
            embedded_subtitles=[
                {
                    "language_channel": "cc1",
                    "language_code": "language_code",
                    "name": "name",
                    "passthrough": "passthrough",
                }
            ],
            generated_subtitles=[
                {
                    "language_code": "en",
                    "name": "name",
                    "passthrough": "passthrough",
                    "transcription_vocabulary_ids": ["string"],
                }
            ],
            latency_mode="low",
            low_latency=True,
            max_continuous_duration=60,
            meta={"title": "title"},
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
            passthrough="passthrough",
            playback_policies=["public"],
            playback_policy=["public"],
            reconnect_slate_url="reconnect_slate_url",
            reconnect_window=0,
            reduced_latency=True,
            simulcast_targets=[
                {
                    "url": "url",
                    "passthrough": "passthrough",
                    "stream_key": "stream_key",
                }
            ],
            test=True,
            use_slate_for_standard_latency=True,
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.create() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert_matches_type(LiveStream, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        live_stream = client.video.live_streams.retrieve(
            "LIVE_STREAM_ID",
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.retrieve(
            "LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.retrieve(
            "LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert_matches_type(LiveStream, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_update(self, client: Mux) -> None:
        live_stream = client.video.live_streams.update(
            live_stream_id="LIVE_STREAM_ID",
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Mux) -> None:
        live_stream = client.video.live_streams.update(
            live_stream_id="LIVE_STREAM_ID",
            latency_mode="standard",
            max_continuous_duration=1200,
            meta={"title": "title"},
            new_asset_settings={
                "master_access": "temporary",
                "meta": {
                    "creator_id": "creator_id",
                    "external_id": "external_id",
                    "title": "title",
                },
                "mp4_support": "none",
                "video_quality": "plus",
            },
            passthrough="passthrough",
            reconnect_slate_url="reconnect_slate_url",
            reconnect_window=30,
            use_slate_for_standard_latency=True,
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.update(
            live_stream_id="LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.update(
            live_stream_id="LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert_matches_type(LiveStream, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.update(
                live_stream_id="",
            )

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        live_stream = client.video.live_streams.list()
        assert_matches_type(SyncBasePage[LiveStream], live_stream, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        live_stream = client.video.live_streams.list(
            limit=0,
            page=0,
            status="active",
            stream_key="stream_key",
        )
        assert_matches_type(SyncBasePage[LiveStream], live_stream, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert_matches_type(SyncBasePage[LiveStream], live_stream, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert_matches_type(SyncBasePage[LiveStream], live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Mux) -> None:
        live_stream = client.video.live_streams.delete(
            "LIVE_STREAM_ID",
        )
        assert live_stream is None

    @parametrize
    def test_raw_response_delete(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.delete(
            "LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert live_stream is None

    @parametrize
    def test_streaming_response_delete(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.delete(
            "LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert live_stream is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.delete(
                "",
            )

    @parametrize
    def test_method_complete(self, client: Mux) -> None:
        live_stream = client.video.live_streams.complete(
            "LIVE_STREAM_ID",
        )
        assert live_stream is None

    @parametrize
    def test_raw_response_complete(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.complete(
            "LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert live_stream is None

    @parametrize
    def test_streaming_response_complete(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.complete(
            "LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert live_stream is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_complete(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.complete(
                "",
            )

    @parametrize
    def test_method_create_playback_id(self, client: Mux) -> None:
        live_stream = client.video.live_streams.create_playback_id(
            live_stream_id="LIVE_STREAM_ID",
        )
        assert_matches_type(PlaybackId, live_stream, path=["response"])

    @parametrize
    def test_method_create_playback_id_with_all_params(self, client: Mux) -> None:
        live_stream = client.video.live_streams.create_playback_id(
            live_stream_id="LIVE_STREAM_ID",
            drm_configuration_id="drm_configuration_id",
            policy="signed",
        )
        assert_matches_type(PlaybackId, live_stream, path=["response"])

    @parametrize
    def test_raw_response_create_playback_id(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.create_playback_id(
            live_stream_id="LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert_matches_type(PlaybackId, live_stream, path=["response"])

    @parametrize
    def test_streaming_response_create_playback_id(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.create_playback_id(
            live_stream_id="LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert_matches_type(PlaybackId, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create_playback_id(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.create_playback_id(
                live_stream_id="",
            )

    @parametrize
    def test_method_create_simulcast_target(self, client: Mux) -> None:
        live_stream = client.video.live_streams.create_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            url="rtmp://live.example.com/app",
        )
        assert_matches_type(SimulcastTarget, live_stream, path=["response"])

    @parametrize
    def test_method_create_simulcast_target_with_all_params(self, client: Mux) -> None:
        live_stream = client.video.live_streams.create_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            url="rtmp://live.example.com/app",
            passthrough="Example",
            stream_key="abcdefgh",
        )
        assert_matches_type(SimulcastTarget, live_stream, path=["response"])

    @parametrize
    def test_raw_response_create_simulcast_target(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.create_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            url="rtmp://live.example.com/app",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert_matches_type(SimulcastTarget, live_stream, path=["response"])

    @parametrize
    def test_streaming_response_create_simulcast_target(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.create_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            url="rtmp://live.example.com/app",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert_matches_type(SimulcastTarget, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create_simulcast_target(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.create_simulcast_target(
                live_stream_id="",
                url="rtmp://live.example.com/app",
            )

    @parametrize
    def test_method_delete_new_asset_settings_static_renditions(self, client: Mux) -> None:
        live_stream = client.video.live_streams.delete_new_asset_settings_static_renditions(
            "LIVE_STREAM_ID",
        )
        assert live_stream is None

    @parametrize
    def test_raw_response_delete_new_asset_settings_static_renditions(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.delete_new_asset_settings_static_renditions(
            "LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert live_stream is None

    @parametrize
    def test_streaming_response_delete_new_asset_settings_static_renditions(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.delete_new_asset_settings_static_renditions(
            "LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert live_stream is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete_new_asset_settings_static_renditions(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.delete_new_asset_settings_static_renditions(
                "",
            )

    @parametrize
    def test_method_delete_playback_id(self, client: Mux) -> None:
        live_stream = client.video.live_streams.delete_playback_id(
            live_stream_id="LIVE_STREAM_ID",
            playback_id="PLAYBACK_ID",
        )
        assert live_stream is None

    @parametrize
    def test_raw_response_delete_playback_id(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.delete_playback_id(
            live_stream_id="LIVE_STREAM_ID",
            playback_id="PLAYBACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert live_stream is None

    @parametrize
    def test_streaming_response_delete_playback_id(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.delete_playback_id(
            live_stream_id="LIVE_STREAM_ID",
            playback_id="PLAYBACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert live_stream is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete_playback_id(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.delete_playback_id(
                live_stream_id="",
                playback_id="PLAYBACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.video.live_streams.with_raw_response.delete_playback_id(
                live_stream_id="LIVE_STREAM_ID",
                playback_id="",
            )

    @parametrize
    def test_method_delete_simulcast_target(self, client: Mux) -> None:
        live_stream = client.video.live_streams.delete_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            simulcast_target_id="SIMULCAST_TARGET_ID",
        )
        assert live_stream is None

    @parametrize
    def test_raw_response_delete_simulcast_target(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.delete_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            simulcast_target_id="SIMULCAST_TARGET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert live_stream is None

    @parametrize
    def test_streaming_response_delete_simulcast_target(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.delete_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            simulcast_target_id="SIMULCAST_TARGET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert live_stream is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete_simulcast_target(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.delete_simulcast_target(
                live_stream_id="",
                simulcast_target_id="SIMULCAST_TARGET_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `simulcast_target_id` but received ''"):
            client.video.live_streams.with_raw_response.delete_simulcast_target(
                live_stream_id="LIVE_STREAM_ID",
                simulcast_target_id="",
            )

    @parametrize
    def test_method_disable(self, client: Mux) -> None:
        live_stream = client.video.live_streams.disable(
            "LIVE_STREAM_ID",
        )
        assert live_stream is None

    @parametrize
    def test_raw_response_disable(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.disable(
            "LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert live_stream is None

    @parametrize
    def test_streaming_response_disable(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.disable(
            "LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert live_stream is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_disable(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.disable(
                "",
            )

    @parametrize
    def test_method_enable(self, client: Mux) -> None:
        live_stream = client.video.live_streams.enable(
            "LIVE_STREAM_ID",
        )
        assert live_stream is None

    @parametrize
    def test_raw_response_enable(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.enable(
            "LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert live_stream is None

    @parametrize
    def test_streaming_response_enable(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.enable(
            "LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert live_stream is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_enable(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.enable(
                "",
            )

    @parametrize
    def test_method_reset_stream_key(self, client: Mux) -> None:
        live_stream = client.video.live_streams.reset_stream_key(
            "LIVE_STREAM_ID",
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_raw_response_reset_stream_key(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.reset_stream_key(
            "LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_streaming_response_reset_stream_key(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.reset_stream_key(
            "LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert_matches_type(LiveStream, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_reset_stream_key(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.reset_stream_key(
                "",
            )

    @parametrize
    def test_method_retrieve_playback_id(self, client: Mux) -> None:
        live_stream = client.video.live_streams.retrieve_playback_id(
            live_stream_id="LIVE_STREAM_ID",
            playback_id="PLAYBACK_ID",
        )
        assert_matches_type(PlaybackId, live_stream, path=["response"])

    @parametrize
    def test_raw_response_retrieve_playback_id(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.retrieve_playback_id(
            live_stream_id="LIVE_STREAM_ID",
            playback_id="PLAYBACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert_matches_type(PlaybackId, live_stream, path=["response"])

    @parametrize
    def test_streaming_response_retrieve_playback_id(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.retrieve_playback_id(
            live_stream_id="LIVE_STREAM_ID",
            playback_id="PLAYBACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert_matches_type(PlaybackId, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve_playback_id(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.retrieve_playback_id(
                live_stream_id="",
                playback_id="PLAYBACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.video.live_streams.with_raw_response.retrieve_playback_id(
                live_stream_id="LIVE_STREAM_ID",
                playback_id="",
            )

    @parametrize
    def test_method_retrieve_simulcast_target(self, client: Mux) -> None:
        live_stream = client.video.live_streams.retrieve_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            simulcast_target_id="SIMULCAST_TARGET_ID",
        )
        assert_matches_type(SimulcastTarget, live_stream, path=["response"])

    @parametrize
    def test_raw_response_retrieve_simulcast_target(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.retrieve_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            simulcast_target_id="SIMULCAST_TARGET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert_matches_type(SimulcastTarget, live_stream, path=["response"])

    @parametrize
    def test_streaming_response_retrieve_simulcast_target(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.retrieve_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            simulcast_target_id="SIMULCAST_TARGET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert_matches_type(SimulcastTarget, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve_simulcast_target(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.retrieve_simulcast_target(
                live_stream_id="",
                simulcast_target_id="SIMULCAST_TARGET_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `simulcast_target_id` but received ''"):
            client.video.live_streams.with_raw_response.retrieve_simulcast_target(
                live_stream_id="LIVE_STREAM_ID",
                simulcast_target_id="",
            )

    @parametrize
    def test_method_update_embedded_subtitles(self, client: Mux) -> None:
        live_stream = client.video.live_streams.update_embedded_subtitles(
            live_stream_id="LIVE_STREAM_ID",
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_method_update_embedded_subtitles_with_all_params(self, client: Mux) -> None:
        live_stream = client.video.live_streams.update_embedded_subtitles(
            live_stream_id="LIVE_STREAM_ID",
            embedded_subtitles=[
                {
                    "language_channel": "cc1",
                    "language_code": "language_code",
                    "name": "name",
                    "passthrough": "Example",
                }
            ],
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_raw_response_update_embedded_subtitles(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.update_embedded_subtitles(
            live_stream_id="LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_streaming_response_update_embedded_subtitles(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.update_embedded_subtitles(
            live_stream_id="LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert_matches_type(LiveStream, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_embedded_subtitles(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.update_embedded_subtitles(
                live_stream_id="",
            )

    @parametrize
    def test_method_update_generated_subtitles(self, client: Mux) -> None:
        live_stream = client.video.live_streams.update_generated_subtitles(
            live_stream_id="LIVE_STREAM_ID",
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_method_update_generated_subtitles_with_all_params(self, client: Mux) -> None:
        live_stream = client.video.live_streams.update_generated_subtitles(
            live_stream_id="LIVE_STREAM_ID",
            generated_subtitles=[
                {
                    "language_code": "en",
                    "name": "English CC (ASR)",
                    "passthrough": "Example",
                    "transcription_vocabulary_ids": ["string"],
                }
            ],
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_raw_response_update_generated_subtitles(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.update_generated_subtitles(
            live_stream_id="LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_streaming_response_update_generated_subtitles(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.update_generated_subtitles(
            live_stream_id="LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert_matches_type(LiveStream, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_generated_subtitles(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.update_generated_subtitles(
                live_stream_id="",
            )

    @parametrize
    def test_method_update_new_asset_settings_static_renditions(self, client: Mux) -> None:
        live_stream = client.video.live_streams.update_new_asset_settings_static_renditions(
            live_stream_id="LIVE_STREAM_ID",
            static_renditions=[{"resolution": "audio-only"}, {"resolution": "highest"}],
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_raw_response_update_new_asset_settings_static_renditions(self, client: Mux) -> None:

        response = client.video.live_streams.with_raw_response.update_new_asset_settings_static_renditions(
            live_stream_id="LIVE_STREAM_ID",
            static_renditions=[{"resolution": "audio-only"}, {"resolution": "highest"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = response.parse()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    def test_streaming_response_update_new_asset_settings_static_renditions(self, client: Mux) -> None:
        with client.video.live_streams.with_streaming_response.update_new_asset_settings_static_renditions(
            live_stream_id="LIVE_STREAM_ID",
            static_renditions=[{"resolution": "audio-only"}, {"resolution": "highest"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = response.parse()
            assert_matches_type(LiveStream, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_new_asset_settings_static_renditions(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            client.video.live_streams.with_raw_response.update_new_asset_settings_static_renditions(
                live_stream_id="",
                static_renditions=[{"resolution": "audio-only"}, {"resolution": "highest"}],
            )


class TestAsyncLiveStreams:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.create()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.create(
            advanced_playback_policies=[
                {
                    "drm_configuration_id": "drm_configuration_id",
                    "policy": "public",
                }
            ],
            audio_only=True,
            embedded_subtitles=[
                {
                    "language_channel": "cc1",
                    "language_code": "language_code",
                    "name": "name",
                    "passthrough": "passthrough",
                }
            ],
            generated_subtitles=[
                {
                    "language_code": "en",
                    "name": "name",
                    "passthrough": "passthrough",
                    "transcription_vocabulary_ids": ["string"],
                }
            ],
            latency_mode="low",
            low_latency=True,
            max_continuous_duration=60,
            meta={"title": "title"},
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
            passthrough="passthrough",
            playback_policies=["public"],
            playback_policy=["public"],
            reconnect_slate_url="reconnect_slate_url",
            reconnect_window=0,
            reduced_latency=True,
            simulcast_targets=[
                {
                    "url": "url",
                    "passthrough": "passthrough",
                    "stream_key": "stream_key",
                }
            ],
            test=True,
            use_slate_for_standard_latency=True,
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.create() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert_matches_type(LiveStream, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.retrieve(
            "LIVE_STREAM_ID",
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.retrieve(
            "LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.retrieve(
            "LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert_matches_type(LiveStream, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.update(
            live_stream_id="LIVE_STREAM_ID",
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.update(
            live_stream_id="LIVE_STREAM_ID",
            latency_mode="standard",
            max_continuous_duration=1200,
            meta={"title": "title"},
            new_asset_settings={
                "master_access": "temporary",
                "meta": {
                    "creator_id": "creator_id",
                    "external_id": "external_id",
                    "title": "title",
                },
                "mp4_support": "none",
                "video_quality": "plus",
            },
            passthrough="passthrough",
            reconnect_slate_url="reconnect_slate_url",
            reconnect_window=30,
            use_slate_for_standard_latency=True,
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.update(
            live_stream_id="LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.update(
            live_stream_id="LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert_matches_type(LiveStream, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.update(
                live_stream_id="",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.list()
        assert_matches_type(AsyncBasePage[LiveStream], live_stream, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.list(
            limit=0,
            page=0,
            status="active",
            stream_key="stream_key",
        )
        assert_matches_type(AsyncBasePage[LiveStream], live_stream, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert_matches_type(AsyncBasePage[LiveStream], live_stream, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert_matches_type(AsyncBasePage[LiveStream], live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.delete(
            "LIVE_STREAM_ID",
        )
        assert live_stream is None

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.delete(
            "LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert live_stream is None

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.delete(
            "LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert live_stream is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.delete(
                "",
            )

    @parametrize
    async def test_method_complete(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.complete(
            "LIVE_STREAM_ID",
        )
        assert live_stream is None

    @parametrize
    async def test_raw_response_complete(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.complete(
            "LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert live_stream is None

    @parametrize
    async def test_streaming_response_complete(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.complete(
            "LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert live_stream is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_complete(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.complete(
                "",
            )

    @parametrize
    async def test_method_create_playback_id(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.create_playback_id(
            live_stream_id="LIVE_STREAM_ID",
        )
        assert_matches_type(PlaybackId, live_stream, path=["response"])

    @parametrize
    async def test_method_create_playback_id_with_all_params(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.create_playback_id(
            live_stream_id="LIVE_STREAM_ID",
            drm_configuration_id="drm_configuration_id",
            policy="signed",
        )
        assert_matches_type(PlaybackId, live_stream, path=["response"])

    @parametrize
    async def test_raw_response_create_playback_id(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.create_playback_id(
            live_stream_id="LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert_matches_type(PlaybackId, live_stream, path=["response"])

    @parametrize
    async def test_streaming_response_create_playback_id(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.create_playback_id(
            live_stream_id="LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert_matches_type(PlaybackId, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create_playback_id(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.create_playback_id(
                live_stream_id="",
            )

    @parametrize
    async def test_method_create_simulcast_target(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.create_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            url="rtmp://live.example.com/app",
        )
        assert_matches_type(SimulcastTarget, live_stream, path=["response"])

    @parametrize
    async def test_method_create_simulcast_target_with_all_params(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.create_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            url="rtmp://live.example.com/app",
            passthrough="Example",
            stream_key="abcdefgh",
        )
        assert_matches_type(SimulcastTarget, live_stream, path=["response"])

    @parametrize
    async def test_raw_response_create_simulcast_target(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.create_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            url="rtmp://live.example.com/app",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert_matches_type(SimulcastTarget, live_stream, path=["response"])

    @parametrize
    async def test_streaming_response_create_simulcast_target(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.create_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            url="rtmp://live.example.com/app",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert_matches_type(SimulcastTarget, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create_simulcast_target(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.create_simulcast_target(
                live_stream_id="",
                url="rtmp://live.example.com/app",
            )

    @parametrize
    async def test_method_delete_new_asset_settings_static_renditions(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.delete_new_asset_settings_static_renditions(
            "LIVE_STREAM_ID",
        )
        assert live_stream is None

    @parametrize
    async def test_raw_response_delete_new_asset_settings_static_renditions(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.delete_new_asset_settings_static_renditions(
            "LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert live_stream is None

    @parametrize
    async def test_streaming_response_delete_new_asset_settings_static_renditions(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.delete_new_asset_settings_static_renditions(
            "LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert live_stream is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete_new_asset_settings_static_renditions(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.delete_new_asset_settings_static_renditions(
                "",
            )

    @parametrize
    async def test_method_delete_playback_id(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.delete_playback_id(
            live_stream_id="LIVE_STREAM_ID",
            playback_id="PLAYBACK_ID",
        )
        assert live_stream is None

    @parametrize
    async def test_raw_response_delete_playback_id(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.delete_playback_id(
            live_stream_id="LIVE_STREAM_ID",
            playback_id="PLAYBACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert live_stream is None

    @parametrize
    async def test_streaming_response_delete_playback_id(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.delete_playback_id(
            live_stream_id="LIVE_STREAM_ID",
            playback_id="PLAYBACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert live_stream is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete_playback_id(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.delete_playback_id(
                live_stream_id="",
                playback_id="PLAYBACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.delete_playback_id(
                live_stream_id="LIVE_STREAM_ID",
                playback_id="",
            )

    @parametrize
    async def test_method_delete_simulcast_target(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.delete_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            simulcast_target_id="SIMULCAST_TARGET_ID",
        )
        assert live_stream is None

    @parametrize
    async def test_raw_response_delete_simulcast_target(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.delete_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            simulcast_target_id="SIMULCAST_TARGET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert live_stream is None

    @parametrize
    async def test_streaming_response_delete_simulcast_target(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.delete_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            simulcast_target_id="SIMULCAST_TARGET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert live_stream is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete_simulcast_target(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.delete_simulcast_target(
                live_stream_id="",
                simulcast_target_id="SIMULCAST_TARGET_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `simulcast_target_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.delete_simulcast_target(
                live_stream_id="LIVE_STREAM_ID",
                simulcast_target_id="",
            )

    @parametrize
    async def test_method_disable(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.disable(
            "LIVE_STREAM_ID",
        )
        assert live_stream is None

    @parametrize
    async def test_raw_response_disable(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.disable(
            "LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert live_stream is None

    @parametrize
    async def test_streaming_response_disable(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.disable(
            "LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert live_stream is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_disable(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.disable(
                "",
            )

    @parametrize
    async def test_method_enable(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.enable(
            "LIVE_STREAM_ID",
        )
        assert live_stream is None

    @parametrize
    async def test_raw_response_enable(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.enable(
            "LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert live_stream is None

    @parametrize
    async def test_streaming_response_enable(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.enable(
            "LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert live_stream is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_enable(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.enable(
                "",
            )

    @parametrize
    async def test_method_reset_stream_key(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.reset_stream_key(
            "LIVE_STREAM_ID",
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_raw_response_reset_stream_key(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.reset_stream_key(
            "LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_streaming_response_reset_stream_key(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.reset_stream_key(
            "LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert_matches_type(LiveStream, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_reset_stream_key(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.reset_stream_key(
                "",
            )

    @parametrize
    async def test_method_retrieve_playback_id(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.retrieve_playback_id(
            live_stream_id="LIVE_STREAM_ID",
            playback_id="PLAYBACK_ID",
        )
        assert_matches_type(PlaybackId, live_stream, path=["response"])

    @parametrize
    async def test_raw_response_retrieve_playback_id(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.retrieve_playback_id(
            live_stream_id="LIVE_STREAM_ID",
            playback_id="PLAYBACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert_matches_type(PlaybackId, live_stream, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve_playback_id(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.retrieve_playback_id(
            live_stream_id="LIVE_STREAM_ID",
            playback_id="PLAYBACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert_matches_type(PlaybackId, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve_playback_id(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.retrieve_playback_id(
                live_stream_id="",
                playback_id="PLAYBACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.retrieve_playback_id(
                live_stream_id="LIVE_STREAM_ID",
                playback_id="",
            )

    @parametrize
    async def test_method_retrieve_simulcast_target(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.retrieve_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            simulcast_target_id="SIMULCAST_TARGET_ID",
        )
        assert_matches_type(SimulcastTarget, live_stream, path=["response"])

    @parametrize
    async def test_raw_response_retrieve_simulcast_target(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.retrieve_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            simulcast_target_id="SIMULCAST_TARGET_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert_matches_type(SimulcastTarget, live_stream, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve_simulcast_target(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.retrieve_simulcast_target(
            live_stream_id="LIVE_STREAM_ID",
            simulcast_target_id="SIMULCAST_TARGET_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert_matches_type(SimulcastTarget, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve_simulcast_target(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.retrieve_simulcast_target(
                live_stream_id="",
                simulcast_target_id="SIMULCAST_TARGET_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `simulcast_target_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.retrieve_simulcast_target(
                live_stream_id="LIVE_STREAM_ID",
                simulcast_target_id="",
            )

    @parametrize
    async def test_method_update_embedded_subtitles(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.update_embedded_subtitles(
            live_stream_id="LIVE_STREAM_ID",
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_method_update_embedded_subtitles_with_all_params(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.update_embedded_subtitles(
            live_stream_id="LIVE_STREAM_ID",
            embedded_subtitles=[
                {
                    "language_channel": "cc1",
                    "language_code": "language_code",
                    "name": "name",
                    "passthrough": "Example",
                }
            ],
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_raw_response_update_embedded_subtitles(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.update_embedded_subtitles(
            live_stream_id="LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_streaming_response_update_embedded_subtitles(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.update_embedded_subtitles(
            live_stream_id="LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert_matches_type(LiveStream, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_embedded_subtitles(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.update_embedded_subtitles(
                live_stream_id="",
            )

    @parametrize
    async def test_method_update_generated_subtitles(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.update_generated_subtitles(
            live_stream_id="LIVE_STREAM_ID",
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_method_update_generated_subtitles_with_all_params(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.update_generated_subtitles(
            live_stream_id="LIVE_STREAM_ID",
            generated_subtitles=[
                {
                    "language_code": "en",
                    "name": "English CC (ASR)",
                    "passthrough": "Example",
                    "transcription_vocabulary_ids": ["string"],
                }
            ],
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_raw_response_update_generated_subtitles(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.update_generated_subtitles(
            live_stream_id="LIVE_STREAM_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_streaming_response_update_generated_subtitles(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.update_generated_subtitles(
            live_stream_id="LIVE_STREAM_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert_matches_type(LiveStream, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_generated_subtitles(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.update_generated_subtitles(
                live_stream_id="",
            )

    @parametrize
    async def test_method_update_new_asset_settings_static_renditions(self, async_client: AsyncMux) -> None:
        live_stream = await async_client.video.live_streams.update_new_asset_settings_static_renditions(
            live_stream_id="LIVE_STREAM_ID",
            static_renditions=[{"resolution": "audio-only"}, {"resolution": "highest"}],
        )
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_raw_response_update_new_asset_settings_static_renditions(self, async_client: AsyncMux) -> None:

        response = await async_client.video.live_streams.with_raw_response.update_new_asset_settings_static_renditions(
            live_stream_id="LIVE_STREAM_ID",
            static_renditions=[{"resolution": "audio-only"}, {"resolution": "highest"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        live_stream = await response.parse()
        assert_matches_type(LiveStream, live_stream, path=["response"])

    @parametrize
    async def test_streaming_response_update_new_asset_settings_static_renditions(self, async_client: AsyncMux) -> None:
        async with async_client.video.live_streams.with_streaming_response.update_new_asset_settings_static_renditions(
            live_stream_id="LIVE_STREAM_ID",
            static_renditions=[{"resolution": "audio-only"}, {"resolution": "highest"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            live_stream = await response.parse()
            assert_matches_type(LiveStream, live_stream, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_new_asset_settings_static_renditions(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `live_stream_id` but received ''"):
            await async_client.video.live_streams.with_raw_response.update_new_asset_settings_static_renditions(
                live_stream_id="",
                static_renditions=[{"resolution": "audio-only"}, {"resolution": "highest"}],
            )
