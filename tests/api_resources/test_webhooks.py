# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
import hmac
import time
import hashlib
from typing import Any

import pytest

from mux_python import Mux, AsyncMux
from mux_python._exceptions import WebhookVerificationError

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestWebhooks:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.parametrize("client_opt,method_opt", [("secret", None), ("wrong", "secret"), (None, "secret")])
    def test_method_unwrap(self, client: Mux, client_opt: str | None, method_opt: str | None) -> None:
        client = client.with_options(webhook_secret=client_opt)

        data = """{"id":"id","attempts":[{"id":"id","address":"address","created_at":"2022-01-01T00:00:00.000000Z","max_attempts":0,"response_body":"response_body","response_headers":{"foo":"string"},"response_status_code":0,"webhook_id":"webhook_id"}],"created_at":"2022-01-01T00:00:00.000000Z","data":{"id":"id","created_at":0,"encoding_tier":"smart","master_access":"temporary","max_resolution_tier":"1080p","progress":{"progress":-1,"state":"ingesting"},"status":"preparing","aspect_ratio":"aspect_ratio","delivery_profile":"hls_podcast","directives":[{"id":"id"}],"duration":0,"errors":{"messages":["string"],"type":"type"},"generate_shots":true,"ingest_type":"on_demand_url","is_live":true,"live_stream_id":"live_stream_id","master":{"status":"ready","url":"url"},"max_stored_frame_rate":0,"max_stored_resolution":"Audio only","meta":{"creator_id":"creator_id","external_id":"external_id","title":"title"},"mp4_support":"standard","non_standard_input_reasons":{"audio_codec":"audio_codec","audio_edit_list":"non-standard","pixel_aspect_ratio":"pixel_aspect_ratio","unexpected_media_file_parameters":"non-standard","unexpected_video_parameters":"unexpected_video_parameters","unsupported_pixel_format":"unsupported_pixel_format","video_bitrate":"high","video_codec":"video_codec","video_edit_list":"non-standard","video_frame_rate":"video_frame_rate","video_gop_size":"high","video_resolution":"video_resolution"},"normalize_audio":true,"passthrough":"passthrough","playback_ids":[{"id":"id","policy":"public","drm_configuration_id":"drm_configuration_id"}],"recording_times":[{"duration":0,"started_at":{"seconds":0,"nanos":0},"type":"content"}],"resolution_tier":"audio-only","shots":{"created_at":0,"status":"pending","errors":{"messages":["string"],"type":"type"},"shots_manifest_url":"shots_manifest_url"},"source_asset_id":"source_asset_id","static_renditions":{"files":[{"id":"id","bitrate":0,"ext":"mp4","filesize":0,"height":0,"name":"low.mp4","passthrough":"passthrough","resolution":"highest","resolution_tier":"2160p","status":"ready","type":"standard","width":0}],"status":"ready"},"test":true,"thumbnail_time":0,"tracks":[{"id":"id","auto_language_confidence":0,"closed_captions":true,"duration":0,"error":{"messages":["string"],"type":"type"},"language_code":"language_code","max_channels":0,"max_frame_rate":0,"max_height":0,"max_width":0,"name":"name","passthrough":"passthrough","primary":true,"status":"preparing","text_source":"uploaded","text_type":"subtitles","type":"video"}],"upload_id":"upload_id","video_quality":"basic"},"environment":{"id":"id","name":"name"},"object":{"id":"id","type":"type"},"type":"video.asset.created"}"""
        timestamp = str(int(time.time()))
        digest = hmac.new(b"secret", f"{timestamp}.{data}".encode("utf-8"), hashlib.sha256).hexdigest()
        headers = {"mux-signature": f"t={timestamp},v1={digest}"}

        try:
            _ = client.webhooks.unwrap(data, headers=headers, secret=method_opt)
            _ = client.webhooks.unwrap(data.encode("utf-8"), headers=headers, secret=method_opt)
        except WebhookVerificationError as e:
            raise AssertionError("Failed to unwrap valid webhook") from e

        with pytest.raises(WebhookVerificationError, match="(?i)signature"):
            _ = client.webhooks.unwrap(data, headers=headers, secret="wrong")

    def test_method_unwrap_unknown_type(self, client: Mux) -> None:
        data = '{"type":"video.not_a_known.event","id":"event-id","data":{"id":"resource-id"}}'
        timestamp = str(int(time.time()))
        digest = hmac.new(b"secret", f"{timestamp}.{data}".encode("utf-8"), hashlib.sha256).hexdigest()

        event = client.with_options(webhook_secret="secret").webhooks.unwrap(
            data, headers={"mux-signature": f"t={timestamp},v1={digest}"}
        )

        assert type(event).__name__ == "BaseWebhookEvent"
        assert event.type == "video.not_a_known.event"
        assert event.id == "event-id"

    @pytest.mark.parametrize(
        "case",
        [
            {
                "header": "t={t},v1={sig}",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "accept",
            },
            {
                "header": "t={t},v1={sig}",
                "header_name": "Mux-Signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "accept",
            },
            {
                "header": "t={t},v1=00ff,v1={sig}",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "accept",
            },
            {
                "header": "t={t},v1={sig}",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 290,
                "expect": "accept",
            },
            {
                "header": "t={t},v1={sig}",
                "header_name": "mux-signature",
                "sign_secret": "not-the-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "reject",
            },
            {
                "header": "t={t},v1={sig}",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.errored","id":"evt-conformance","data":{"id":"asset-conformance","status":"errored"}}',
                "age_seconds": 0,
                "expect": "reject",
            },
            {
                "header": "t={t},v1={sig}",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 301,
                "expect": "reject",
            },
            {
                "header": "t={t}",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "reject",
            },
            {
                "header": "v1={sig}",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "reject",
            },
            {
                "header": None,
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "reject",
            },
            {
                "header": "garbage",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "reject",
            },
        ],
        ids=[
            "valid",
            "header name in any case",
            "one of several v1 values matches",
            "inside the 300 s tolerance",
            "wrong secret",
            "tampered body",
            "older than 300 s",
            "no v1 signature",
            "no timestamp",
            "no header",
            "malformed header",
        ],
    )
    def test_method_unwrap_conformance(self, client: Mux, case: Any) -> None:
        timestamp = str(int(time.time()) - case["age_seconds"])
        body = '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}'
        digest = hmac.new(
            case["sign_secret"].encode("utf-8"), f"{timestamp}.{body}".encode("utf-8"), hashlib.sha256
        ).hexdigest()
        headers = (
            {}
            if case["header"] is None
            else {case["header_name"]: case["header"].replace("{t}", timestamp).replace("{sig}", digest)}
        )

        def verify() -> None:
            client.webhooks.verify_signature(case["verify_body"], headers=headers, secret="conformance-webhook-secret")

        if case["expect"] == "accept":
            verify()
        else:
            with pytest.raises(WebhookVerificationError):
                verify()


class TestAsyncWebhooks:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.parametrize("client_opt,method_opt", [("secret", None), ("wrong", "secret"), (None, "secret")])
    def test_method_unwrap(self, async_client: AsyncMux, client_opt: str | None, method_opt: str | None) -> None:
        async_client = async_client.with_options(webhook_secret=client_opt)

        data = """{"id":"id","attempts":[{"id":"id","address":"address","created_at":"2022-01-01T00:00:00.000000Z","max_attempts":0,"response_body":"response_body","response_headers":{"foo":"string"},"response_status_code":0,"webhook_id":"webhook_id"}],"created_at":"2022-01-01T00:00:00.000000Z","data":{"id":"id","created_at":0,"encoding_tier":"smart","master_access":"temporary","max_resolution_tier":"1080p","progress":{"progress":-1,"state":"ingesting"},"status":"preparing","aspect_ratio":"aspect_ratio","delivery_profile":"hls_podcast","directives":[{"id":"id"}],"duration":0,"errors":{"messages":["string"],"type":"type"},"generate_shots":true,"ingest_type":"on_demand_url","is_live":true,"live_stream_id":"live_stream_id","master":{"status":"ready","url":"url"},"max_stored_frame_rate":0,"max_stored_resolution":"Audio only","meta":{"creator_id":"creator_id","external_id":"external_id","title":"title"},"mp4_support":"standard","non_standard_input_reasons":{"audio_codec":"audio_codec","audio_edit_list":"non-standard","pixel_aspect_ratio":"pixel_aspect_ratio","unexpected_media_file_parameters":"non-standard","unexpected_video_parameters":"unexpected_video_parameters","unsupported_pixel_format":"unsupported_pixel_format","video_bitrate":"high","video_codec":"video_codec","video_edit_list":"non-standard","video_frame_rate":"video_frame_rate","video_gop_size":"high","video_resolution":"video_resolution"},"normalize_audio":true,"passthrough":"passthrough","playback_ids":[{"id":"id","policy":"public","drm_configuration_id":"drm_configuration_id"}],"recording_times":[{"duration":0,"started_at":{"seconds":0,"nanos":0},"type":"content"}],"resolution_tier":"audio-only","shots":{"created_at":0,"status":"pending","errors":{"messages":["string"],"type":"type"},"shots_manifest_url":"shots_manifest_url"},"source_asset_id":"source_asset_id","static_renditions":{"files":[{"id":"id","bitrate":0,"ext":"mp4","filesize":0,"height":0,"name":"low.mp4","passthrough":"passthrough","resolution":"highest","resolution_tier":"2160p","status":"ready","type":"standard","width":0}],"status":"ready"},"test":true,"thumbnail_time":0,"tracks":[{"id":"id","auto_language_confidence":0,"closed_captions":true,"duration":0,"error":{"messages":["string"],"type":"type"},"language_code":"language_code","max_channels":0,"max_frame_rate":0,"max_height":0,"max_width":0,"name":"name","passthrough":"passthrough","primary":true,"status":"preparing","text_source":"uploaded","text_type":"subtitles","type":"video"}],"upload_id":"upload_id","video_quality":"basic"},"environment":{"id":"id","name":"name"},"object":{"id":"id","type":"type"},"type":"video.asset.created"}"""
        timestamp = str(int(time.time()))
        digest = hmac.new(b"secret", f"{timestamp}.{data}".encode("utf-8"), hashlib.sha256).hexdigest()
        headers = {"mux-signature": f"t={timestamp},v1={digest}"}

        try:
            _ = async_client.webhooks.unwrap(data, headers=headers, secret=method_opt)
            _ = async_client.webhooks.unwrap(data.encode("utf-8"), headers=headers, secret=method_opt)
        except WebhookVerificationError as e:
            raise AssertionError("Failed to unwrap valid webhook") from e

        with pytest.raises(WebhookVerificationError, match="(?i)signature"):
            _ = async_client.webhooks.unwrap(data, headers=headers, secret="wrong")

    def test_method_unwrap_unknown_type(self, async_client: AsyncMux) -> None:
        data = '{"type":"video.not_a_known.event","id":"event-id","data":{"id":"resource-id"}}'
        timestamp = str(int(time.time()))
        digest = hmac.new(b"secret", f"{timestamp}.{data}".encode("utf-8"), hashlib.sha256).hexdigest()

        event = async_client.with_options(webhook_secret="secret").webhooks.unwrap(
            data, headers={"mux-signature": f"t={timestamp},v1={digest}"}
        )

        assert type(event).__name__ == "BaseWebhookEvent"
        assert event.type == "video.not_a_known.event"
        assert event.id == "event-id"

    @pytest.mark.parametrize(
        "case",
        [
            {
                "header": "t={t},v1={sig}",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "accept",
            },
            {
                "header": "t={t},v1={sig}",
                "header_name": "Mux-Signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "accept",
            },
            {
                "header": "t={t},v1=00ff,v1={sig}",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "accept",
            },
            {
                "header": "t={t},v1={sig}",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 290,
                "expect": "accept",
            },
            {
                "header": "t={t},v1={sig}",
                "header_name": "mux-signature",
                "sign_secret": "not-the-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "reject",
            },
            {
                "header": "t={t},v1={sig}",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.errored","id":"evt-conformance","data":{"id":"asset-conformance","status":"errored"}}',
                "age_seconds": 0,
                "expect": "reject",
            },
            {
                "header": "t={t},v1={sig}",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 301,
                "expect": "reject",
            },
            {
                "header": "t={t}",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "reject",
            },
            {
                "header": "v1={sig}",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "reject",
            },
            {
                "header": None,
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "reject",
            },
            {
                "header": "garbage",
                "header_name": "mux-signature",
                "sign_secret": "conformance-webhook-secret",
                "verify_body": '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}',
                "age_seconds": 0,
                "expect": "reject",
            },
        ],
        ids=[
            "valid",
            "header name in any case",
            "one of several v1 values matches",
            "inside the 300 s tolerance",
            "wrong secret",
            "tampered body",
            "older than 300 s",
            "no v1 signature",
            "no timestamp",
            "no header",
            "malformed header",
        ],
    )
    def test_method_unwrap_conformance(self, async_client: AsyncMux, case: Any) -> None:
        timestamp = str(int(time.time()) - case["age_seconds"])
        body = '{"type":"video.asset.ready","id":"evt-conformance","data":{"id":"asset-conformance","status":"ready"}}'
        digest = hmac.new(
            case["sign_secret"].encode("utf-8"), f"{timestamp}.{body}".encode("utf-8"), hashlib.sha256
        ).hexdigest()
        headers = (
            {}
            if case["header"] is None
            else {case["header_name"]: case["header"].replace("{t}", timestamp).replace("{sig}", digest)}
        )

        def verify() -> None:
            async_client.webhooks.verify_signature(
                case["verify_body"], headers=headers, secret="conformance-webhook-secret"
            )

        if case["expect"] == "accept":
            verify()
        else:
            with pytest.raises(WebhookVerificationError):
                verify()
