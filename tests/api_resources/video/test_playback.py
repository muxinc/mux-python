# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import httpx
import pytest
from respx import MockRouter

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python._response import (
    BinaryAPIResponse,
    AsyncBinaryAPIResponse,
    StreamedBinaryAPIResponse,
    AsyncStreamedBinaryAPIResponse,
)
from mux_python.types.video import (
    StoryboardMetadata,
    PlaybackChaptersResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestPlayback:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_animated(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/animated.gif").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = client.video.playback.animated(
            playback_id="PLAYBACK_ID",
            extension="gif",
        )
        assert playback.is_closed
        assert playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_animated_with_all_params(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/animated.gif").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = client.video.playback.animated(
            playback_id="PLAYBACK_ID",
            extension="gif",
            token="token",
            end=0,
            fps=0,
            height=0,
            start=0,
            width=0,
        )
        assert playback.is_closed
        assert playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_raw_response_animated(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/animated.gif").mock(return_value=httpx.Response(200, json={"foo": "bar"}))

        playback = client.video.playback.with_raw_response.animated(
            playback_id="PLAYBACK_ID",
            extension="gif",
        )

        assert playback.is_closed is True
        assert playback.http_request.headers.get("X-Stainless-Lang") == "python"
        assert playback.json() == {"foo": "bar"}
        assert isinstance(playback, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_streaming_response_animated(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/animated.gif").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        with client.video.playback.with_streaming_response.animated(
            playback_id="PLAYBACK_ID",
            extension="gif",
        ) as playback:
            assert not playback.is_closed
            assert playback.http_request.headers.get("X-Stainless-Lang") == "python"

            assert playback.json() == {"foo": "bar"}
            assert cast(Any, playback.is_closed) is True
            assert isinstance(playback, StreamedBinaryAPIResponse)

        assert cast(Any, playback.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_path_params_animated(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.video.playback.with_raw_response.animated(
                playback_id="",
                extension="gif",
            )

    @parametrize
    def test_method_chapters(self, client: Mux) -> None:
        playback = client.video.playback.chapters(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        )
        assert_matches_type(PlaybackChaptersResponse, playback, path=["response"])

    @parametrize
    def test_method_chapters_with_all_params(self, client: Mux) -> None:
        playback = client.video.playback.chapters(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
            token="token",
        )
        assert_matches_type(PlaybackChaptersResponse, playback, path=["response"])

    @parametrize
    def test_raw_response_chapters(self, client: Mux) -> None:

        response = client.video.playback.with_raw_response.chapters(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback = response.parse()
        assert_matches_type(PlaybackChaptersResponse, playback, path=["response"])

    @parametrize
    def test_streaming_response_chapters(self, client: Mux) -> None:
        with client.video.playback.with_streaming_response.chapters(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback = response.parse()
            assert_matches_type(PlaybackChaptersResponse, playback, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_chapters(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.video.playback.with_raw_response.chapters(
                playback_id="",
                track_id="TRACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `track_id` but received ''"):
            client.video.playback.with_raw_response.chapters(
                playback_id="PLAYBACK_ID",
                track_id="",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_hls(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID.m3u8").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = client.video.playback.hls(
            playback_id="PLAYBACK_ID",
        )
        assert playback.is_closed
        assert playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_hls_with_all_params(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID.m3u8").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = client.video.playback.hls(
            playback_id="PLAYBACK_ID",
            token="token",
            asset_end_time=0,
            asset_start_time=0,
            default_subtitles_lang="default_subtitles_lang",
            exclude_pdt=True,
            max_resolution="270p",
            min_resolution="270p",
            program_end_time=0,
            program_start_time=0,
            redundant_streams=True,
            rendition_order="desc",
            roku_trick_play=True,
        )
        assert playback.is_closed
        assert playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_raw_response_hls(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID.m3u8").mock(return_value=httpx.Response(200, json={"foo": "bar"}))

        playback = client.video.playback.with_raw_response.hls(
            playback_id="PLAYBACK_ID",
        )

        assert playback.is_closed is True
        assert playback.http_request.headers.get("X-Stainless-Lang") == "python"
        assert playback.json() == {"foo": "bar"}
        assert isinstance(playback, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_streaming_response_hls(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID.m3u8").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        with client.video.playback.with_streaming_response.hls(
            playback_id="PLAYBACK_ID",
        ) as playback:
            assert not playback.is_closed
            assert playback.http_request.headers.get("X-Stainless-Lang") == "python"

            assert playback.json() == {"foo": "bar"}
            assert cast(Any, playback.is_closed) is True
            assert isinstance(playback, StreamedBinaryAPIResponse)

        assert cast(Any, playback.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_path_params_hls(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.video.playback.with_raw_response.hls(
                playback_id="",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_static_rendition(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/capped-1080p.mp4").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = client.video.playback.static_rendition(
            playback_id="PLAYBACK_ID",
            filename="capped-1080p.mp4",
        )
        assert playback.is_closed
        assert playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_static_rendition_with_all_params(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/capped-1080p.mp4").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = client.video.playback.static_rendition(
            playback_id="PLAYBACK_ID",
            filename="capped-1080p.mp4",
            token="token",
        )
        assert playback.is_closed
        assert playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_raw_response_static_rendition(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/capped-1080p.mp4").mock(return_value=httpx.Response(200, json={"foo": "bar"}))

        playback = client.video.playback.with_raw_response.static_rendition(
            playback_id="PLAYBACK_ID",
            filename="capped-1080p.mp4",
        )

        assert playback.is_closed is True
        assert playback.http_request.headers.get("X-Stainless-Lang") == "python"
        assert playback.json() == {"foo": "bar"}
        assert isinstance(playback, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_streaming_response_static_rendition(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/capped-1080p.mp4").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        with client.video.playback.with_streaming_response.static_rendition(
            playback_id="PLAYBACK_ID",
            filename="capped-1080p.mp4",
        ) as playback:
            assert not playback.is_closed
            assert playback.http_request.headers.get("X-Stainless-Lang") == "python"

            assert playback.json() == {"foo": "bar"}
            assert cast(Any, playback.is_closed) is True
            assert isinstance(playback, StreamedBinaryAPIResponse)

        assert cast(Any, playback.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_path_params_static_rendition(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.video.playback.with_raw_response.static_rendition(
                playback_id="",
                filename="capped-1080p.mp4",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_storyboard(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/storyboard.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = client.video.playback.storyboard(
            playback_id="PLAYBACK_ID",
            extension="jpg",
        )
        assert playback.is_closed
        assert playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_storyboard_with_all_params(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/storyboard.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = client.video.playback.storyboard(
            playback_id="PLAYBACK_ID",
            extension="jpg",
            token="token",
            asset_end_time=0,
            asset_start_time=0,
            program_end_time=0,
            program_start_time=0,
        )
        assert playback.is_closed
        assert playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_raw_response_storyboard(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/storyboard.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))

        playback = client.video.playback.with_raw_response.storyboard(
            playback_id="PLAYBACK_ID",
            extension="jpg",
        )

        assert playback.is_closed is True
        assert playback.http_request.headers.get("X-Stainless-Lang") == "python"
        assert playback.json() == {"foo": "bar"}
        assert isinstance(playback, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_streaming_response_storyboard(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/storyboard.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        with client.video.playback.with_streaming_response.storyboard(
            playback_id="PLAYBACK_ID",
            extension="jpg",
        ) as playback:
            assert not playback.is_closed
            assert playback.http_request.headers.get("X-Stainless-Lang") == "python"

            assert playback.json() == {"foo": "bar"}
            assert cast(Any, playback.is_closed) is True
            assert isinstance(playback, StreamedBinaryAPIResponse)

        assert cast(Any, playback.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_path_params_storyboard(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.video.playback.with_raw_response.storyboard(
                playback_id="",
                extension="jpg",
            )

    @parametrize
    def test_method_storyboard_meta(self, client: Mux) -> None:
        playback = client.video.playback.storyboard_meta(
            playback_id="PLAYBACK_ID",
        )
        assert_matches_type(StoryboardMetadata, playback, path=["response"])

    @parametrize
    def test_method_storyboard_meta_with_all_params(self, client: Mux) -> None:
        playback = client.video.playback.storyboard_meta(
            playback_id="PLAYBACK_ID",
            token="token",
            asset_end_time=0,
            asset_start_time=0,
            format="jpg",
            program_end_time=0,
            program_start_time=0,
        )
        assert_matches_type(StoryboardMetadata, playback, path=["response"])

    @parametrize
    def test_raw_response_storyboard_meta(self, client: Mux) -> None:

        response = client.video.playback.with_raw_response.storyboard_meta(
            playback_id="PLAYBACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback = response.parse()
        assert_matches_type(StoryboardMetadata, playback, path=["response"])

    @parametrize
    def test_streaming_response_storyboard_meta(self, client: Mux) -> None:
        with client.video.playback.with_streaming_response.storyboard_meta(
            playback_id="PLAYBACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback = response.parse()
            assert_matches_type(StoryboardMetadata, playback, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_storyboard_meta(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.video.playback.with_raw_response.storyboard_meta(
                playback_id="",
            )

    @parametrize
    def test_method_storyboard_vtt(self, client: Mux) -> None:
        playback = client.video.playback.storyboard_vtt(
            playback_id="PLAYBACK_ID",
        )
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    def test_method_storyboard_vtt_with_all_params(self, client: Mux) -> None:
        playback = client.video.playback.storyboard_vtt(
            playback_id="PLAYBACK_ID",
            token="token",
            asset_end_time=0,
            asset_start_time=0,
            program_end_time=0,
            program_start_time=0,
        )
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    def test_raw_response_storyboard_vtt(self, client: Mux) -> None:

        response = client.video.playback.with_raw_response.storyboard_vtt(
            playback_id="PLAYBACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback = response.parse()
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    def test_streaming_response_storyboard_vtt(self, client: Mux) -> None:
        with client.video.playback.with_streaming_response.storyboard_vtt(
            playback_id="PLAYBACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback = response.parse()
            assert_matches_type(str, playback, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_storyboard_vtt(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.video.playback.with_raw_response.storyboard_vtt(
                playback_id="",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_thumbnail(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/thumbnail.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = client.video.playback.thumbnail(
            playback_id="PLAYBACK_ID",
            extension="jpg",
        )
        assert playback.is_closed
        assert playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_thumbnail_with_all_params(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/thumbnail.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = client.video.playback.thumbnail(
            playback_id="PLAYBACK_ID",
            extension="jpg",
            token="token",
            fit_mode="preserve",
            flip_h=True,
            flip_v=True,
            height=0,
            latest=True,
            program_time=0,
            rotate=90,
            time=0,
            width=0,
        )
        assert playback.is_closed
        assert playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_raw_response_thumbnail(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/thumbnail.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))

        playback = client.video.playback.with_raw_response.thumbnail(
            playback_id="PLAYBACK_ID",
            extension="jpg",
        )

        assert playback.is_closed is True
        assert playback.http_request.headers.get("X-Stainless-Lang") == "python"
        assert playback.json() == {"foo": "bar"}
        assert isinstance(playback, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_streaming_response_thumbnail(self, client: Mux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/thumbnail.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        with client.video.playback.with_streaming_response.thumbnail(
            playback_id="PLAYBACK_ID",
            extension="jpg",
        ) as playback:
            assert not playback.is_closed
            assert playback.http_request.headers.get("X-Stainless-Lang") == "python"

            assert playback.json() == {"foo": "bar"}
            assert cast(Any, playback.is_closed) is True
            assert isinstance(playback, StreamedBinaryAPIResponse)

        assert cast(Any, playback.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_path_params_thumbnail(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.video.playback.with_raw_response.thumbnail(
                playback_id="",
                extension="jpg",
            )

    @parametrize
    def test_method_track(self, client: Mux) -> None:
        playback = client.video.playback.track(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        )
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    def test_method_track_with_all_params(self, client: Mux) -> None:
        playback = client.video.playback.track(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
            token="token",
        )
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    def test_raw_response_track(self, client: Mux) -> None:

        response = client.video.playback.with_raw_response.track(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback = response.parse()
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    def test_streaming_response_track(self, client: Mux) -> None:
        with client.video.playback.with_streaming_response.track(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback = response.parse()
            assert_matches_type(str, playback, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_track(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.video.playback.with_raw_response.track(
                playback_id="",
                track_id="TRACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `track_id` but received ''"):
            client.video.playback.with_raw_response.track(
                playback_id="PLAYBACK_ID",
                track_id="",
            )

    @parametrize
    def test_method_transcript(self, client: Mux) -> None:
        playback = client.video.playback.transcript(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        )
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    def test_method_transcript_with_all_params(self, client: Mux) -> None:
        playback = client.video.playback.transcript(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
            token="token",
        )
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    def test_raw_response_transcript(self, client: Mux) -> None:

        response = client.video.playback.with_raw_response.transcript(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback = response.parse()
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    def test_streaming_response_transcript(self, client: Mux) -> None:
        with client.video.playback.with_streaming_response.transcript(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback = response.parse()
            assert_matches_type(str, playback, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_transcript(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.video.playback.with_raw_response.transcript(
                playback_id="",
                track_id="TRACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `track_id` but received ''"):
            client.video.playback.with_raw_response.transcript(
                playback_id="PLAYBACK_ID",
                track_id="",
            )


class TestAsyncPlayback:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_animated(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/animated.gif").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = await async_client.video.playback.animated(
            playback_id="PLAYBACK_ID",
            extension="gif",
        )
        assert playback.is_closed
        assert await playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_animated_with_all_params(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/animated.gif").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = await async_client.video.playback.animated(
            playback_id="PLAYBACK_ID",
            extension="gif",
            token="token",
            end=0,
            fps=0,
            height=0,
            start=0,
            width=0,
        )
        assert playback.is_closed
        assert await playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_raw_response_animated(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/animated.gif").mock(return_value=httpx.Response(200, json={"foo": "bar"}))

        playback = await async_client.video.playback.with_raw_response.animated(
            playback_id="PLAYBACK_ID",
            extension="gif",
        )

        assert playback.is_closed is True
        assert playback.http_request.headers.get("X-Stainless-Lang") == "python"
        assert await playback.json() == {"foo": "bar"}
        assert isinstance(playback, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_streaming_response_animated(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/animated.gif").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        async with async_client.video.playback.with_streaming_response.animated(
            playback_id="PLAYBACK_ID",
            extension="gif",
        ) as playback:
            assert not playback.is_closed
            assert playback.http_request.headers.get("X-Stainless-Lang") == "python"

            assert await playback.json() == {"foo": "bar"}
            assert cast(Any, playback.is_closed) is True
            assert isinstance(playback, AsyncStreamedBinaryAPIResponse)

        assert cast(Any, playback.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_path_params_animated(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.video.playback.with_raw_response.animated(
                playback_id="",
                extension="gif",
            )

    @parametrize
    async def test_method_chapters(self, async_client: AsyncMux) -> None:
        playback = await async_client.video.playback.chapters(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        )
        assert_matches_type(PlaybackChaptersResponse, playback, path=["response"])

    @parametrize
    async def test_method_chapters_with_all_params(self, async_client: AsyncMux) -> None:
        playback = await async_client.video.playback.chapters(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
            token="token",
        )
        assert_matches_type(PlaybackChaptersResponse, playback, path=["response"])

    @parametrize
    async def test_raw_response_chapters(self, async_client: AsyncMux) -> None:

        response = await async_client.video.playback.with_raw_response.chapters(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback = await response.parse()
        assert_matches_type(PlaybackChaptersResponse, playback, path=["response"])

    @parametrize
    async def test_streaming_response_chapters(self, async_client: AsyncMux) -> None:
        async with async_client.video.playback.with_streaming_response.chapters(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback = await response.parse()
            assert_matches_type(PlaybackChaptersResponse, playback, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_chapters(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.video.playback.with_raw_response.chapters(
                playback_id="",
                track_id="TRACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `track_id` but received ''"):
            await async_client.video.playback.with_raw_response.chapters(
                playback_id="PLAYBACK_ID",
                track_id="",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_hls(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID.m3u8").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = await async_client.video.playback.hls(
            playback_id="PLAYBACK_ID",
        )
        assert playback.is_closed
        assert await playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_hls_with_all_params(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID.m3u8").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = await async_client.video.playback.hls(
            playback_id="PLAYBACK_ID",
            token="token",
            asset_end_time=0,
            asset_start_time=0,
            default_subtitles_lang="default_subtitles_lang",
            exclude_pdt=True,
            max_resolution="270p",
            min_resolution="270p",
            program_end_time=0,
            program_start_time=0,
            redundant_streams=True,
            rendition_order="desc",
            roku_trick_play=True,
        )
        assert playback.is_closed
        assert await playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_raw_response_hls(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID.m3u8").mock(return_value=httpx.Response(200, json={"foo": "bar"}))

        playback = await async_client.video.playback.with_raw_response.hls(
            playback_id="PLAYBACK_ID",
        )

        assert playback.is_closed is True
        assert playback.http_request.headers.get("X-Stainless-Lang") == "python"
        assert await playback.json() == {"foo": "bar"}
        assert isinstance(playback, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_streaming_response_hls(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID.m3u8").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        async with async_client.video.playback.with_streaming_response.hls(
            playback_id="PLAYBACK_ID",
        ) as playback:
            assert not playback.is_closed
            assert playback.http_request.headers.get("X-Stainless-Lang") == "python"

            assert await playback.json() == {"foo": "bar"}
            assert cast(Any, playback.is_closed) is True
            assert isinstance(playback, AsyncStreamedBinaryAPIResponse)

        assert cast(Any, playback.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_path_params_hls(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.video.playback.with_raw_response.hls(
                playback_id="",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_static_rendition(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/capped-1080p.mp4").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = await async_client.video.playback.static_rendition(
            playback_id="PLAYBACK_ID",
            filename="capped-1080p.mp4",
        )
        assert playback.is_closed
        assert await playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_static_rendition_with_all_params(
        self, async_client: AsyncMux, respx_mock: MockRouter
    ) -> None:
        respx_mock.get("/PLAYBACK_ID/capped-1080p.mp4").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = await async_client.video.playback.static_rendition(
            playback_id="PLAYBACK_ID",
            filename="capped-1080p.mp4",
            token="token",
        )
        assert playback.is_closed
        assert await playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_raw_response_static_rendition(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/capped-1080p.mp4").mock(return_value=httpx.Response(200, json={"foo": "bar"}))

        playback = await async_client.video.playback.with_raw_response.static_rendition(
            playback_id="PLAYBACK_ID",
            filename="capped-1080p.mp4",
        )

        assert playback.is_closed is True
        assert playback.http_request.headers.get("X-Stainless-Lang") == "python"
        assert await playback.json() == {"foo": "bar"}
        assert isinstance(playback, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_streaming_response_static_rendition(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/capped-1080p.mp4").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        async with async_client.video.playback.with_streaming_response.static_rendition(
            playback_id="PLAYBACK_ID",
            filename="capped-1080p.mp4",
        ) as playback:
            assert not playback.is_closed
            assert playback.http_request.headers.get("X-Stainless-Lang") == "python"

            assert await playback.json() == {"foo": "bar"}
            assert cast(Any, playback.is_closed) is True
            assert isinstance(playback, AsyncStreamedBinaryAPIResponse)

        assert cast(Any, playback.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_path_params_static_rendition(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.video.playback.with_raw_response.static_rendition(
                playback_id="",
                filename="capped-1080p.mp4",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_storyboard(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/storyboard.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = await async_client.video.playback.storyboard(
            playback_id="PLAYBACK_ID",
            extension="jpg",
        )
        assert playback.is_closed
        assert await playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_storyboard_with_all_params(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/storyboard.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = await async_client.video.playback.storyboard(
            playback_id="PLAYBACK_ID",
            extension="jpg",
            token="token",
            asset_end_time=0,
            asset_start_time=0,
            program_end_time=0,
            program_start_time=0,
        )
        assert playback.is_closed
        assert await playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_raw_response_storyboard(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/storyboard.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))

        playback = await async_client.video.playback.with_raw_response.storyboard(
            playback_id="PLAYBACK_ID",
            extension="jpg",
        )

        assert playback.is_closed is True
        assert playback.http_request.headers.get("X-Stainless-Lang") == "python"
        assert await playback.json() == {"foo": "bar"}
        assert isinstance(playback, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_streaming_response_storyboard(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/storyboard.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        async with async_client.video.playback.with_streaming_response.storyboard(
            playback_id="PLAYBACK_ID",
            extension="jpg",
        ) as playback:
            assert not playback.is_closed
            assert playback.http_request.headers.get("X-Stainless-Lang") == "python"

            assert await playback.json() == {"foo": "bar"}
            assert cast(Any, playback.is_closed) is True
            assert isinstance(playback, AsyncStreamedBinaryAPIResponse)

        assert cast(Any, playback.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_path_params_storyboard(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.video.playback.with_raw_response.storyboard(
                playback_id="",
                extension="jpg",
            )

    @parametrize
    async def test_method_storyboard_meta(self, async_client: AsyncMux) -> None:
        playback = await async_client.video.playback.storyboard_meta(
            playback_id="PLAYBACK_ID",
        )
        assert_matches_type(StoryboardMetadata, playback, path=["response"])

    @parametrize
    async def test_method_storyboard_meta_with_all_params(self, async_client: AsyncMux) -> None:
        playback = await async_client.video.playback.storyboard_meta(
            playback_id="PLAYBACK_ID",
            token="token",
            asset_end_time=0,
            asset_start_time=0,
            format="jpg",
            program_end_time=0,
            program_start_time=0,
        )
        assert_matches_type(StoryboardMetadata, playback, path=["response"])

    @parametrize
    async def test_raw_response_storyboard_meta(self, async_client: AsyncMux) -> None:

        response = await async_client.video.playback.with_raw_response.storyboard_meta(
            playback_id="PLAYBACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback = await response.parse()
        assert_matches_type(StoryboardMetadata, playback, path=["response"])

    @parametrize
    async def test_streaming_response_storyboard_meta(self, async_client: AsyncMux) -> None:
        async with async_client.video.playback.with_streaming_response.storyboard_meta(
            playback_id="PLAYBACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback = await response.parse()
            assert_matches_type(StoryboardMetadata, playback, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_storyboard_meta(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.video.playback.with_raw_response.storyboard_meta(
                playback_id="",
            )

    @parametrize
    async def test_method_storyboard_vtt(self, async_client: AsyncMux) -> None:
        playback = await async_client.video.playback.storyboard_vtt(
            playback_id="PLAYBACK_ID",
        )
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    async def test_method_storyboard_vtt_with_all_params(self, async_client: AsyncMux) -> None:
        playback = await async_client.video.playback.storyboard_vtt(
            playback_id="PLAYBACK_ID",
            token="token",
            asset_end_time=0,
            asset_start_time=0,
            program_end_time=0,
            program_start_time=0,
        )
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    async def test_raw_response_storyboard_vtt(self, async_client: AsyncMux) -> None:

        response = await async_client.video.playback.with_raw_response.storyboard_vtt(
            playback_id="PLAYBACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback = await response.parse()
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    async def test_streaming_response_storyboard_vtt(self, async_client: AsyncMux) -> None:
        async with async_client.video.playback.with_streaming_response.storyboard_vtt(
            playback_id="PLAYBACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback = await response.parse()
            assert_matches_type(str, playback, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_storyboard_vtt(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.video.playback.with_raw_response.storyboard_vtt(
                playback_id="",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_thumbnail(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/thumbnail.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = await async_client.video.playback.thumbnail(
            playback_id="PLAYBACK_ID",
            extension="jpg",
        )
        assert playback.is_closed
        assert await playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_thumbnail_with_all_params(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/thumbnail.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        playback = await async_client.video.playback.thumbnail(
            playback_id="PLAYBACK_ID",
            extension="jpg",
            token="token",
            fit_mode="preserve",
            flip_h=True,
            flip_v=True,
            height=0,
            latest=True,
            program_time=0,
            rotate=90,
            time=0,
            width=0,
        )
        assert playback.is_closed
        assert await playback.json() == {"foo": "bar"}
        assert cast(Any, playback.is_closed) is True
        assert isinstance(playback, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_raw_response_thumbnail(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/thumbnail.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))

        playback = await async_client.video.playback.with_raw_response.thumbnail(
            playback_id="PLAYBACK_ID",
            extension="jpg",
        )

        assert playback.is_closed is True
        assert playback.http_request.headers.get("X-Stainless-Lang") == "python"
        assert await playback.json() == {"foo": "bar"}
        assert isinstance(playback, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_streaming_response_thumbnail(self, async_client: AsyncMux, respx_mock: MockRouter) -> None:
        respx_mock.get("/PLAYBACK_ID/thumbnail.jpg").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        async with async_client.video.playback.with_streaming_response.thumbnail(
            playback_id="PLAYBACK_ID",
            extension="jpg",
        ) as playback:
            assert not playback.is_closed
            assert playback.http_request.headers.get("X-Stainless-Lang") == "python"

            assert await playback.json() == {"foo": "bar"}
            assert cast(Any, playback.is_closed) is True
            assert isinstance(playback, AsyncStreamedBinaryAPIResponse)

        assert cast(Any, playback.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_path_params_thumbnail(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.video.playback.with_raw_response.thumbnail(
                playback_id="",
                extension="jpg",
            )

    @parametrize
    async def test_method_track(self, async_client: AsyncMux) -> None:
        playback = await async_client.video.playback.track(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        )
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    async def test_method_track_with_all_params(self, async_client: AsyncMux) -> None:
        playback = await async_client.video.playback.track(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
            token="token",
        )
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    async def test_raw_response_track(self, async_client: AsyncMux) -> None:

        response = await async_client.video.playback.with_raw_response.track(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback = await response.parse()
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    async def test_streaming_response_track(self, async_client: AsyncMux) -> None:
        async with async_client.video.playback.with_streaming_response.track(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback = await response.parse()
            assert_matches_type(str, playback, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_track(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.video.playback.with_raw_response.track(
                playback_id="",
                track_id="TRACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `track_id` but received ''"):
            await async_client.video.playback.with_raw_response.track(
                playback_id="PLAYBACK_ID",
                track_id="",
            )

    @parametrize
    async def test_method_transcript(self, async_client: AsyncMux) -> None:
        playback = await async_client.video.playback.transcript(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        )
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    async def test_method_transcript_with_all_params(self, async_client: AsyncMux) -> None:
        playback = await async_client.video.playback.transcript(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
            token="token",
        )
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    async def test_raw_response_transcript(self, async_client: AsyncMux) -> None:

        response = await async_client.video.playback.with_raw_response.transcript(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback = await response.parse()
        assert_matches_type(str, playback, path=["response"])

    @parametrize
    async def test_streaming_response_transcript(self, async_client: AsyncMux) -> None:
        async with async_client.video.playback.with_streaming_response.transcript(
            playback_id="PLAYBACK_ID",
            track_id="TRACK_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback = await response.parse()
            assert_matches_type(str, playback, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_transcript(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.video.playback.with_raw_response.transcript(
                playback_id="",
                track_id="TRACK_ID",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `track_id` but received ''"):
            await async_client.video.playback.with_raw_response.transcript(
                playback_id="PLAYBACK_ID",
                track_id="",
            )
