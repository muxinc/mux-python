# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import json
import time
import base64
from typing import Any, Dict, Tuple

import pytest
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding

from mux_python import Mux, AsyncMux

# Shared with every Mux SDK generator; see stlc packages/mux-conformance/cases.json.
_KEY_ID = "conformance-key-id"
_PRIVATE_KEY = "LS0tLS1CRUdJTiBQUklWQVRFIEtFWS0tLS0tCk1JSUV2d0lCQURBTkJna3Foa2lHOXcwQkFRRUZBQVNDQktrd2dnU2xBZ0VBQW9JQkFRQy9TUFppWVJVYldFUjgKTHFFQzcxRXY5d1R4eEtjRzQzWjk2Z1k2bElzd3Q0VThXQmJFMDBmQzFQY1pCUUVwVHQxQ2p6UVlzUmMvV0tqKwo5Y1Z4OFp1QVI3dFVJZDAyMS9hRE5ST1MyZTN6NVlEZmU5RVB1RTNWTlluQU15cTFFR0t2MnBkRGFaR3V2UkF6CmthMVAzVUNBWVBWYkpnalhVWW1KWlhhSXFEZk9sV0NNSGtndXFJbTVwVFpwckxFK0JLVGlwVG5nMVJleU1hZysKcjZWNWRWUkhmbGhrUUJhQS96NXJnS0w4eVdRWHJDSVBKMVVaNGVYaFFDcFFGN01DYjRoWFpiSjVBdUx3SzZjNgpGc3JmK1U2cit1QWIvV2lKanBRTVRldWpRRnV1MjlGS3ZYMWpDYVovUjRBT0M3RnQ4djVuTHQzd1RpQ211MzJrClNtcEZIVm54QWdNQkFBRUNnZ0VBQ01jdzQxZmdMNWFQNGdFRHk0NHU5QndLWW92clBGSXc3RnRTZU5xN1BudVYKaGl6bXNwYWRpdS9aL1JCeE9yT1BUTkFrakdPSUZSU2RBTUpIa3RDTEdjcHc2czM1Q0Z6Rng4U21SczF3Y1lwZApMU1JSOWo0M2VDclNUUHNzSVE0RThWdi9LQTFPcmEyb2NpMWp2akFCbDBLYno5aUJmRndXQ3pPWVNuSXB5WFdXCkdHK2JmeVVGMTgxaVZkdE9kTDBDYUVaWTY0VlJjcU4rcFNObDF3VEhPWHZZK2RpNkdEWlBUaDgrWG9tZ3FKT1MKV1l5ZkpGR0lXdklmaUhYZXhEUDBFMi95Z0s2ck1OdVJGV0ZoMkVlMFZ5WldRMnRPT1NnVmtTZWVQejhoOW1SZgpmZkZDbzc2cDNCZ2NKZUx5a1FDWVdWSVFIS3VuNzVaVGR5ODJjQUc1eVFLQmdRRG9jUHd3c3NoK3d2SjV0SG91Cm5vMHplRXZOVUZ1ZzhxTzZVcjBRR0dMdS9aQ1dOSldNNkt5UExUeTJxdkhjR3pJL1B6WlFYVkZ2QzhIUnBPa3kKby9jNFBDYVZlS0pQSVpTaVY3UnA1ZXpCSzdDeERCQVlWSUVmamliRmxJQ2xhWDFGanB6dW9ZeW91dUZMZ05zRQp2YkMxZ0NGZG1xSldRV2QyYnhrUHhmR0hGUUtCZ1FEU3JCNWxETCtuMENsdERwcTJ0bjZma2JJbFNZR1lkYXk0CkIzQVllTTk0WUVSSmVBQllEMTlINmFhL3NVNExldWN2NE96cW5CTnpMUFRyeXRyUEE2Q3R5bmNWekRueGhiOVUKSXRMTnloODU5NzNJOERhM3Q0OElNdm5KcTdpcitDTHR4RkhneE40RkVNd291RmFPcFMzMElUS1R1T1lXMERlaQp6cVppUkVEK2JRS0JnUUROSHZmT1dkZEkxZXg0cm1Xc1FrckZBd0dSdTdwQWZCODBTOU9BSXFVYjFqUUQrWCtJCkM4Ukx6VlhvdFU0ZU9Qbk1pcEg1dFlBcGlLeVB2d0h6cUhKLzg4VHczcllOTXNzaHdGZjdvK1djU2x2d3dYNXEKbWhnZ3FxZFljTVplTW90VUdKZ3dsZXUwOHNYaWhXSEIrMHUzdjh5eDk4WU9iRVZMWkpzdktqVU1TUUtCZ1FDVwpQc0F5aXVRSWQxR0VBSDFnUDBpUTNxUnhLVG91bEFYSS9TejVsdmRIdjBnVUtXdjlZWUV2VlRoaHo3NThPM3V6ClRyTklJbVZRcDhoSWZWU05mT1hUNitmLytMVitSVWVOWm9SMjFXWnR2Znh3MkxmOVVBREc5U3Zsb3YxQ1QrWUIKTWhpK3QwZ3J6cTM3Z0hQaXFYVGJmZTJISXIrZGw0T0dMZURGaGkzZ0JRS0JnUURja0ZyNFY3RHZVbGNXTWhxNwp5MG4xNFpiZEI3emRPUDU0VVZ0dHpBVER5bHQ0MHl1djFOc1l2Wm53bHpod29QU05SQVVaVWx5dFNDL2hxMWg1Cmk0bVA2clZFMFIxM3V0RmZTOU9kNGpZaW1rT0dUYzZBbng0ekJqTUhNdUI1Z0RzTU9iZzVoWXdaMGxTa1NvM0YKVlJZUDdSNng5VE9kWE50Wi8yalBYczBFVlE9PQotLS0tLUVORCBQUklWQVRFIEtFWS0tLS0tCg=="
_PUBLIC_KEY = serialization.load_pem_public_key(
    "-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAv0j2YmEVG1hEfC6hAu9R\nL/cE8cSnBuN2feoGOpSLMLeFPFgWxNNHwtT3GQUBKU7dQo80GLEXP1io/vXFcfGb\ngEe7VCHdNtf2gzUTktnt8+WA33vRD7hN1TWJwDMqtRBir9qXQ2mRrr0QM5GtT91A\ngGD1WyYI11GJiWV2iKg3zpVgjB5ILqiJuaU2aayxPgSk4qU54NUXsjGoPq+leXVU\nR35YZEAWgP8+a4Ci/MlkF6wiDydVGeHl4UAqUBezAm+IV2WyeQLi8CunOhbK3/lO\nq/rgG/1oiY6UDE3ro0BbrtvRSr19Ywmmf0eADguxbfL+Zy7d8E4gprt9pEpqRR1Z\n8QIDAQAB\n-----END PUBLIC KEY-----\n".encode(
        "utf-8"
    )
)
_HEADER = {
    "alg": "RS256",
    "typ": "JWT",
}
_CASES: Any = [
    {
        "name": "playback default type and expiration",
        "method": "sign_playback_id",
        "id": "playback-1",
        "options": {},
        "claims": {
            "sub": "playback-1",
            "aud": "v",
            "kid": "conformance-key-id",
        },
        "exp_delta_seconds": 604800,
    },
    {
        "name": "thumbnail with params",
        "method": "sign_playback_id",
        "id": "playback-1",
        "options": {
            "type": "thumbnail",
            "expiration": "10m",
            "params": {
                "time": "10",
                "width": "320",
            },
        },
        "claims": {
            "time": "10",
            "width": "320",
            "sub": "playback-1",
            "aud": "t",
            "kid": "conformance-key-id",
        },
        "exp_delta_seconds": 600,
    },
    {
        "name": "gif",
        "method": "sign_playback_id",
        "id": "playback-1",
        "options": {
            "type": "gif",
            "expiration": 3600,
        },
        "claims": {
            "sub": "playback-1",
            "aud": "g",
            "kid": "conformance-key-id",
        },
        "exp_delta_seconds": 3600,
    },
    {
        "name": "storyboard, spaced unit",
        "method": "sign_playback_id",
        "id": "playback-1",
        "options": {
            "type": "storyboard",
            "expiration": "2 days",
        },
        "claims": {
            "sub": "playback-1",
            "aud": "s",
            "kid": "conformance-key-id",
        },
        "exp_delta_seconds": 172800,
    },
    {
        "name": "stats",
        "method": "sign_playback_id",
        "id": "playback-1",
        "options": {
            "type": "stats",
            "expiration": "1h",
        },
        "claims": {
            "sub": "playback-1",
            "aud": "playback_id",
            "kid": "conformance-key-id",
        },
        "exp_delta_seconds": 3600,
    },
    {
        "name": "drm license",
        "method": "sign_drm_license",
        "id": "playback-1",
        "options": {"expiration": "1d"},
        "claims": {
            "sub": "playback-1",
            "aud": "d",
            "kid": "conformance-key-id",
        },
        "exp_delta_seconds": 86400,
    },
    {
        "name": "viewer counts default",
        "method": "sign_viewer_counts",
        "id": "video-1",
        "options": {},
        "claims": {
            "sub": "video-1",
            "aud": "video_id",
            "kid": "conformance-key-id",
        },
        "exp_delta_seconds": 604800,
    },
    {
        "name": "viewer counts live stream",
        "method": "sign_viewer_counts",
        "id": "live-1",
        "options": {
            "type": "live_stream",
            "expiration": "30m",
        },
        "claims": {
            "sub": "live-1",
            "aud": "live_stream_id",
            "kid": "conformance-key-id",
        },
        "exp_delta_seconds": 1800,
    },
]
_ERRORS: Any = [
    {
        "name": "unknown playback type",
        "method": "sign_playback_id",
        "id": "playback-1",
        "options": {"type": "audio"},
    },
    {
        "name": "unparseable expiration",
        "method": "sign_playback_id",
        "id": "playback-1",
        "options": {"expiration": "soon"},
    },
]

_private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
_pkcs1_pem = _private_key.private_bytes(
    serialization.Encoding.PEM, serialization.PrivateFormat.TraditionalOpenSSL, serialization.NoEncryption()
).decode("utf-8")
_pkcs8_pem = _private_key.private_bytes(
    serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()
).decode("utf-8")


def _b64decode(segment: str) -> bytes:
    return base64.urlsafe_b64decode(segment + "=" * (-len(segment) % 4))


def _decode(token: str, public_key: Any = _PUBLIC_KEY) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    header, claims, signature = token.split(".")
    public_key.verify(_b64decode(signature), f"{header}.{claims}".encode("ascii"), padding.PKCS1v15(), hashes.SHA256())
    return json.loads(_b64decode(header)), json.loads(_b64decode(claims))


class TestJwt:
    @pytest.mark.parametrize("case", _CASES, ids=[case["name"] for case in _CASES])
    def test_conformance(self, client: Mux, case: Any) -> None:
        sign: Any = getattr(client.jwt, case["method"])
        header, claims = _decode(sign(case["id"], key_id=_KEY_ID, key_secret=_PRIVATE_KEY, **case["options"]))

        assert header == _HEADER
        exp = claims.pop("exp")
        assert claims == case["claims"]
        assert abs(exp - (int(time.time()) + case["exp_delta_seconds"])) <= 5

    def test_conformance_multiple_types(self, client: Mux) -> None:
        tokens = client.jwt.sign_playback_id(
            "playback-1", key_id=_KEY_ID, key_secret=_PRIVATE_KEY, type=["video", "thumbnail"]
        )

        assert {name: _decode(token)[1]["aud"] for name, token in tokens.items()} == {
            "playback-token": "v",
            "thumbnail-token": "t",
        }

    @pytest.mark.parametrize("case", _ERRORS, ids=[case["name"] for case in _ERRORS])
    def test_conformance_errors(self, client: Mux, case: Any) -> None:
        sign: Any = getattr(client.jwt, case["method"])
        with pytest.raises(ValueError):
            sign(case["id"], key_id=_KEY_ID, key_secret=_PRIVATE_KEY, **case["options"])

    @pytest.mark.parametrize(
        "key_secret",
        [_pkcs1_pem, _pkcs8_pem, base64.b64encode(_pkcs1_pem.encode("utf-8")).decode("ascii")],
        ids=["pkcs1", "pkcs8", "base64-pkcs1"],
    )
    def test_key_formats(self, client: Mux, key_secret: str) -> None:
        token = client.jwt.sign_playback_id("playback-id", key_id=_KEY_ID, key_secret=key_secret)
        assert _decode(token, _private_key.public_key())[1]["sub"] == "playback-id"

    def test_defaults_to_client_options(self, async_client: AsyncMux) -> None:
        async_client = async_client.with_options(jwt_signing_key="client-key-id", jwt_private_key=_PRIVATE_KEY)

        assert _decode(async_client.jwt.sign_playback_id("playback-id"))[1]["kid"] == "client-key-id"

    def test_multiple_types_with_params(self, client: Mux) -> None:
        tokens = client.jwt.sign_playback_id(
            "playback-id",
            key_id=_KEY_ID,
            key_secret=_PRIVATE_KEY,
            params={"a": "1"},
            type=["video", ("thumbnail", {"time": "2"})],
        )

        assert _decode(tokens["playback-token"])[1]["a"] == "1"
        assert _decode(tokens["thumbnail-token"])[1]["time"] == "2"

    def test_missing_or_invalid_key(self, client: Mux) -> None:
        # with_options() keeps the current value for None, so clear the options directly.
        client = client.copy()
        client.jwt_signing_key = None
        client.jwt_private_key = None

        with pytest.raises(ValueError, match="Signing key ID required"):
            client.jwt.sign_playback_id("playback-id", key_secret=_PRIVATE_KEY)
        with pytest.raises(ValueError, match="Private key required"):
            client.jwt.sign_playback_id("playback-id", key_id=_KEY_ID)
        with pytest.raises(ValueError, match="PKCS1 or PKCS8"):
            client.jwt.sign_playback_id("playback-id", key_id=_KEY_ID, key_secret="bm90IGEga2V5")

    @pytest.mark.parametrize("expiration", [0, -5, "0s"])
    def test_expiration_must_be_positive(self, client: Mux, expiration: Any) -> None:
        with pytest.raises(ValueError, match="positive duration"):
            client.jwt.sign_playback_id("playback-id", key_id=_KEY_ID, key_secret=_PRIVATE_KEY, expiration=expiration)

    def test_long_expiration(self, client: Mux) -> None:
        token = client.jwt.sign_playback_id("playback-id", key_id=_KEY_ID, key_secret=_PRIVATE_KEY, expiration="100y")

        assert _decode(token)[1]["exp"] - int(time.time()) >= 3153600000 - 5
