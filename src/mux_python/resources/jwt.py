# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import re
import json
import time
import base64
from typing import Dict, Mapping, overload
from typing_extensions import Literal

from .._resource import SyncAPIResource, AsyncAPIResource

__all__ = ["JwtResource", "AsyncJwtResource", "PlaybackTokenType", "ViewerCountsType"]

PlaybackTokenType = Literal["video", "thumbnail", "gif", "storyboard", "stats", "drm_license"]

ViewerCountsType = Literal["video", "asset", "playback", "live_stream"]

_PLAYBACK_AUDIENCES: Dict[str, str] = {
    "video": "v",
    "thumbnail": "t",
    "gif": "g",
    "storyboard": "s",
    "stats": "playback_id",
    "drm_license": "d",
}

_PLAYBACK_TOKEN_NAMES: Dict[str, str] = {
    "video": "playback-token",
    "thumbnail": "thumbnail-token",
    "gif": "gif-token",
    "storyboard": "storyboard-token",
    "stats": "stats-token",
    "drm_license": "drm-token",
}

_VIEWER_COUNTS_AUDIENCES: Dict[str, str] = {
    "video": "video_id",
    "asset": "asset_id",
    "playback": "playback_id",
    "live_stream": "live_stream_id",
}

_SECONDS_PER_UNIT: Dict[str, int] = {"s": 1, "m": 60, "h": 3600, "d": 86400, "w": 604800, "y": 31536000}

_TIMESPAN = re.compile(r"^(\d+)\s*(seconds?|secs?|s|minutes?|mins?|m|hours?|hrs?|h|days?|d|weeks?|w|years?|yrs?|y)$")

_KEY_FORMAT_ERROR = "Specified signing key must be either a valid PKCS1 or PKCS8 PEM string or a base64 encoded PEM"


class JwtResource(SyncAPIResource):
    @overload
    def sign_playback_id(
        self,
        playback_id: str,
        *,
        key_id: str | None = None,
        key_secret: str | None = None,
        type: PlaybackTokenType = "video",
        expiration: str | int = "7d",
        params: Mapping[str, object] | None = None,
    ) -> str: ...

    @overload
    def sign_playback_id(
        self,
        playback_id: str,
        *,
        key_id: str | None = None,
        key_secret: str | None = None,
        type: list[PlaybackTokenType | tuple[PlaybackTokenType, Mapping[str, object]]],
        expiration: str | int = "7d",
        params: Mapping[str, object] | None = None,
    ) -> dict[str, str]: ...

    def sign_playback_id(
        self,
        playback_id: str,
        *,
        key_id: str | None = None,
        key_secret: str | None = None,
        type: PlaybackTokenType | list[PlaybackTokenType | tuple[PlaybackTokenType, Mapping[str, object]]] = "video",
        expiration: str | int = "7d",
        params: Mapping[str, object] | None = None,
    ) -> str | dict[str, str]:
        """
        Creates a token for a signed playback ID.

        Pass a list of types (optionally as `(type, params)` pairs) to get a dict of tokens keyed like `playback-token`.

        `expiration` is how long the token lasts, counted from now: a number of seconds, or a string such as `"1h"`, `"7d"` or `"2 days"`. It is not a timestamp.
        """
        if isinstance(type, str):
            return _sign(
                key_id=key_id or self._client.jwt_signing_key,
                key_secret=key_secret or self._client.jwt_private_key,
                subject=playback_id,
                audience=_audience(_PLAYBACK_AUDIENCES, type),
                expiration=expiration,
                params=params,
            )

        tokens: dict[str, str] = {}
        for entry in type:
            if isinstance(entry, str):
                kind, extra = entry, None
            else:
                kind, extra = entry
            tokens[_PLAYBACK_TOKEN_NAMES[kind]] = self.sign_playback_id(
                playback_id,
                key_id=key_id,
                key_secret=key_secret,
                type=kind,
                expiration=expiration,
                params={**(params or {}), **(extra or {})},
            )
        return tokens

    def sign_drm_license(
        self,
        playback_id: str,
        *,
        key_id: str | None = None,
        key_secret: str | None = None,
        expiration: str | int = "7d",
        params: Mapping[str, object] | None = None,
    ) -> str:
        """
        Creates a token for a license to play back DRM-protected content.

        `expiration` is how long the token lasts, counted from now: a number of seconds, or a string such as `"1h"`, `"7d"` or `"2 days"`. It is not a timestamp.
        """
        return _sign(
            key_id=key_id or self._client.jwt_signing_key,
            key_secret=key_secret or self._client.jwt_private_key,
            subject=playback_id,
            audience=_PLAYBACK_AUDIENCES["drm_license"],
            expiration=expiration,
            params=params,
        )

    def sign_viewer_counts(
        self,
        id: str,
        *,
        key_id: str | None = None,
        key_secret: str | None = None,
        type: ViewerCountsType = "video",
        expiration: str | int = "7d",
        params: Mapping[str, object] | None = None,
    ) -> str:
        """
        Creates a token for a signed viewer counts (statistics) request.

        `expiration` is how long the token lasts, counted from now: a number of seconds, or a string such as `"1h"`, `"7d"` or `"2 days"`. It is not a timestamp.
        """
        return _sign(
            key_id=key_id or self._client.jwt_signing_key,
            key_secret=key_secret or self._client.jwt_private_key,
            subject=id,
            audience=_audience(_VIEWER_COUNTS_AUDIENCES, type),
            expiration=expiration,
            params=params,
        )


class AsyncJwtResource(AsyncAPIResource):
    @overload
    def sign_playback_id(
        self,
        playback_id: str,
        *,
        key_id: str | None = None,
        key_secret: str | None = None,
        type: PlaybackTokenType = "video",
        expiration: str | int = "7d",
        params: Mapping[str, object] | None = None,
    ) -> str: ...

    @overload
    def sign_playback_id(
        self,
        playback_id: str,
        *,
        key_id: str | None = None,
        key_secret: str | None = None,
        type: list[PlaybackTokenType | tuple[PlaybackTokenType, Mapping[str, object]]],
        expiration: str | int = "7d",
        params: Mapping[str, object] | None = None,
    ) -> dict[str, str]: ...

    def sign_playback_id(
        self,
        playback_id: str,
        *,
        key_id: str | None = None,
        key_secret: str | None = None,
        type: PlaybackTokenType | list[PlaybackTokenType | tuple[PlaybackTokenType, Mapping[str, object]]] = "video",
        expiration: str | int = "7d",
        params: Mapping[str, object] | None = None,
    ) -> str | dict[str, str]:
        """
        Creates a token for a signed playback ID.

        Pass a list of types (optionally as `(type, params)` pairs) to get a dict of tokens keyed like `playback-token`.

        `expiration` is how long the token lasts, counted from now: a number of seconds, or a string such as `"1h"`, `"7d"` or `"2 days"`. It is not a timestamp.
        """
        if isinstance(type, str):
            return _sign(
                key_id=key_id or self._client.jwt_signing_key,
                key_secret=key_secret or self._client.jwt_private_key,
                subject=playback_id,
                audience=_audience(_PLAYBACK_AUDIENCES, type),
                expiration=expiration,
                params=params,
            )

        tokens: dict[str, str] = {}
        for entry in type:
            if isinstance(entry, str):
                kind, extra = entry, None
            else:
                kind, extra = entry
            tokens[_PLAYBACK_TOKEN_NAMES[kind]] = self.sign_playback_id(
                playback_id,
                key_id=key_id,
                key_secret=key_secret,
                type=kind,
                expiration=expiration,
                params={**(params or {}), **(extra or {})},
            )
        return tokens

    def sign_drm_license(
        self,
        playback_id: str,
        *,
        key_id: str | None = None,
        key_secret: str | None = None,
        expiration: str | int = "7d",
        params: Mapping[str, object] | None = None,
    ) -> str:
        """
        Creates a token for a license to play back DRM-protected content.

        `expiration` is how long the token lasts, counted from now: a number of seconds, or a string such as `"1h"`, `"7d"` or `"2 days"`. It is not a timestamp.
        """
        return _sign(
            key_id=key_id or self._client.jwt_signing_key,
            key_secret=key_secret or self._client.jwt_private_key,
            subject=playback_id,
            audience=_PLAYBACK_AUDIENCES["drm_license"],
            expiration=expiration,
            params=params,
        )

    def sign_viewer_counts(
        self,
        id: str,
        *,
        key_id: str | None = None,
        key_secret: str | None = None,
        type: ViewerCountsType = "video",
        expiration: str | int = "7d",
        params: Mapping[str, object] | None = None,
    ) -> str:
        """
        Creates a token for a signed viewer counts (statistics) request.

        `expiration` is how long the token lasts, counted from now: a number of seconds, or a string such as `"1h"`, `"7d"` or `"2 days"`. It is not a timestamp.
        """
        return _sign(
            key_id=key_id or self._client.jwt_signing_key,
            key_secret=key_secret or self._client.jwt_private_key,
            subject=id,
            audience=_audience(_VIEWER_COUNTS_AUDIENCES, type),
            expiration=expiration,
            params=params,
        )


def _audience(audiences: Mapping[str, str], kind: str) -> str:
    audience = audiences.get(kind)
    if audience is None:
        raise ValueError(f"Invalid signature type: {kind}; Expected one of {', '.join(audiences)}")
    return audience


def _parse_timespan(value: str | int) -> int:
    if isinstance(value, int):
        return value
    trimmed = value.strip()
    match = _TIMESPAN.match(trimmed)
    if match:
        return int(match.group(1)) * _SECONDS_PER_UNIT[match.group(2)[0]]
    try:
        return int(float(trimmed))
    except ValueError:
        raise ValueError(f"Invalid time span: {value}") from None


def _load_pem(key: str) -> bytes:
    key = key.strip()
    if not key.startswith("-----BEGIN"):
        try:
            key = base64.b64decode(key).decode("utf-8").strip()
        except ValueError:
            raise ValueError(_KEY_FORMAT_ERROR) from None
        if not key.startswith("-----BEGIN"):
            raise ValueError(_KEY_FORMAT_ERROR)
    return key.encode("utf-8")


def _b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _sign(
    *,
    key_id: str | None,
    key_secret: str | None,
    subject: str,
    audience: str,
    expiration: str | int,
    params: Mapping[str, object] | None,
) -> str:
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import rsa, padding

    if not key_id:
        raise ValueError(
            "Signing key ID required; pass key_id, set the client's jwt_signing_key option, or set the MUX_SIGNING_KEY environment variable"
        )
    if not key_secret:
        raise ValueError(
            "Private key required; pass key_secret, set the client's jwt_private_key option, or set the MUX_PRIVATE_KEY environment variable"
        )

    try:
        private_key = serialization.load_pem_private_key(_load_pem(key_secret), password=None)
    except (ValueError, TypeError) as exc:
        raise ValueError(_KEY_FORMAT_ERROR) from exc
    if not isinstance(private_key, rsa.RSAPrivateKey):
        raise ValueError(_KEY_FORMAT_ERROR)

    lifetime = _parse_timespan(expiration)
    if lifetime <= 0:
        raise ValueError("expiration must be a positive duration, such as 3600 or '1h'")

    claims = {
        **(params or {}),
        "kid": key_id,
        "sub": subject,
        "aud": audience,
        "exp": int(time.time()) + lifetime,
    }
    header = {"alg": "RS256", "typ": "JWT"}
    signing_input = ".".join(
        _b64url(json.dumps(part, separators=(",", ":")).encode("utf-8")) for part in (header, claims)
    )
    signature = private_key.sign(signing_input.encode("ascii"), padding.PKCS1v15(), hashes.SHA256())
    return f"{signing_input}.{_b64url(signature)}"
