# Migrating from mux-python 5.x to 6.0

Version 6.0 is a new SDK with a different shape: one `Mux` client instead of a class per API, keyword arguments instead of request model objects, responses without the `data` envelope, and built-in pagination, retries, webhook verification and JWT signing. The package name (`mux-python`) and the import name (`mux_python`) are unchanged, but almost every call site needs a small edit, so upgrade deliberately and work through the sections below. If you are not ready to migrate, pin `mux-python<6`; 5.x stays on PyPI.

This guide covers what you need to change. For everything else, see [README.md](README.md) for usage and [api.md](api.md) for the full list of methods and types.

## Requirements and install

6.0 requires Python 3.10 or higher. 5.x documented support for Python 2.7 and 3.4+.

To stay on 5.x:

```sh
pip install "mux-python<6"
```

To move to 6.0:

```sh
pip install --upgrade mux-python
```

The dependencies changed. 5.x used `urllib3`, `six` and `python-dateutil`; 6.0 uses `httpx`, `pydantic`, `typing-extensions`, `anyio`, `distro`, `sniffio` and `cryptography`. `pip` does not remove the old dependencies when you upgrade, so uninstall them yourself if nothing else in your project needs them.

The license changed from MIT to Apache-2.0.

## Client and authentication

In 5.x you built a `Configuration` with your token ID as `username` and token secret as `password`, wrapped it in an `ApiClient`, and created one API object per area of the API.

```python
import os
import mux_python

configuration = mux_python.Configuration()
configuration.username = os.environ["MUX_TOKEN_ID"]
configuration.password = os.environ["MUX_TOKEN_SECRET"]

api_client = mux_python.ApiClient(configuration)
assets_api = mux_python.AssetsApi(api_client)
live_streams_api = mux_python.LiveStreamsApi(api_client)
```

In 6.0 there is one client. It reads `MUX_TOKEN_ID` and `MUX_TOKEN_SECRET` from the environment unless you pass them.

```python
import os
from mux_python import Mux

# Reads MUX_TOKEN_ID and MUX_TOKEN_SECRET from the environment
client = Mux()

# Or pass them yourself
client = Mux(
    token_id=os.environ["MUX_TOKEN_ID"],
    token_secret=os.environ["MUX_TOKEN_SECRET"],
)
```

The client does not check that credentials are present when you create it. If the token ID or secret is missing, the first request fails with `mux_python.AuthenticationError` (a 401 from the API).

If you set `Configuration(host=...)` in 5.x, pass `base_url=` to `Mux` or set `MUX_BASE_URL`.

### Async

5.x ran a call on a thread pool when you passed `async_req=True`.

```python
thread = assets_api.get_asset("ASSET_ID", async_req=True)
asset = thread.get().data
print(asset.status)
```

6.0 has a separate `AsyncMux` client with the same methods, used with `await`. `async_req` is gone.

```python
import asyncio
from mux_python import AsyncMux

client = AsyncMux()


async def main() -> None:
    asset = await client.video.assets.retrieve("ASSET_ID")
    print(asset.status)


asyncio.run(main())
```

## Calls and responses

Four things change at every call site:

- Methods live on resource paths under the client, such as `client.video.assets.create(...)`, instead of on per-API classes.
- Request bodies are keyword arguments, with plain dictionaries for nested objects, instead of request model objects such as `CreateAssetRequest`. Enum values such as `mux_python.PlaybackPolicy.PUBLIC` become strings (`"public"`).
- Most methods return the object itself instead of a response wrapper, so drop the `.data`.
- Responses are [Pydantic](https://docs.pydantic.dev) models. They keep `to_dict()` and gain `to_json()`. Model classes moved from the top-level `mux_python` package to `mux_python.types` (for example `mux_python.types.video.Asset`).

Before:

```python
create_asset_request = mux_python.CreateAssetRequest(
    inputs=[mux_python.InputSettings(url="https://storage.googleapis.com/muxdemofiles/mux-video-intro.mp4")],
    playback_policies=[mux_python.PlaybackPolicy.PUBLIC],
)
response = assets_api.create_asset(create_asset_request)
asset = response.data
print(asset.id, asset.status, asset.playback_ids[0].id)

asset = assets_api.get_asset(asset.id).data
asset = assets_api.update_asset(asset.id, mux_python.UpdateAssetRequest(passthrough="order-1234")).data
print(asset.to_dict())

assets_api.delete_asset(asset.id)
```

After:

```python
asset = client.video.assets.create(
    inputs=[{"url": "https://storage.googleapis.com/muxdemofiles/mux-video-intro.mp4"}],
    playback_policies=["public"],
)
print(asset.id, asset.status, asset.playback_ids[0].id)

asset = client.video.assets.retrieve(asset.id)
asset = client.video.assets.update(asset.id, passthrough="order-1234")
print(asset.to_dict())
print(asset.to_json())

# Wait until asset.status is "ready" before deleting: an asset that is still preparing can't be deleted.
client.video.assets.delete(asset.id)
```

`to_dict()` behaves differently: in 5.x it included every field, with `None` for the ones the API did not return; in 6.0 it includes only the fields the API returned.

Some Mux Data methods return more than one top-level field (for example `total_row_count` and `timeframe` next to `data`). Those still return the whole response, so `.data` stays. The return type of every method is listed in [api.md](api.md).

Before:

```python
errors_api = mux_python.ErrorsApi(api_client)
response = errors_api.list_errors(timeframe=["7:days"])
print(response.total_row_count, response.timeframe)
for error in response.data:
    print(error.code, error.message, error.count)
```

After:

```python
response = client.data.errors.list(timeframe=["7:days"])
print(response.total_row_count, response.timeframe)
for error in response.data:
    print(error.code, error.message, error.count)
```

### Where each API class went

| 5.x class | 6.0 resource |
| --- | --- |
| `AssetsApi` | `client.video.assets` |
| `LiveStreamsApi` | `client.video.live_streams` |
| `DirectUploadsApi` | `client.video.uploads` |
| `PlaybackIDApi` | `client.video.playback_ids` |
| `PlaybackRestrictionsApi` | `client.video.playback_restrictions` |
| `TranscriptionVocabulariesApi` | `client.video.transcription_vocabularies` |
| `DRMConfigurationsApi` | `client.video.drm_configurations` |
| `DeliveryUsageApi` | `client.video.delivery_usage` |
| `SigningKeysApi` | `client.system.signing_keys` |
| `URLSigningKeysApi` | `client.system.signing_keys` |
| `MetricsApi` | `client.data.metrics` |
| `MonitoringApi` | `client.data.monitoring` |
| `RealTimeApi` | `client.data.monitoring` |
| `DimensionsApi` | `client.data.dimensions` |
| `FiltersApi` | `client.data.dimensions` |
| `ErrorsApi` | `client.data.errors` |
| `ExportsApi` | `client.data.exports` |
| `IncidentsApi` | `client.data.incidents` |
| `VideoViewsApi` | `client.data.video_views` |
| `AnnotationsApi` | `client.data.annotations` |

`WebInputsApi` and the Spaces API have no equivalent in 6.0. The deprecated Real-Time, Filters and URL signing key endpoints are gone too; the table points to their replacements.

Method names lost the resource name, and `get` became `retrieve`. A few methods were renamed outright; these are examples, and [api.md](api.md) has the full list.

| 5.x method | 6.0 method |
| --- | --- |
| `AssetsApi.create_asset` | `client.video.assets.create` |
| `AssetsApi.get_asset` | `client.video.assets.retrieve` |
| `AssetsApi.list_assets` | `client.video.assets.list` |
| `AssetsApi.update_asset` | `client.video.assets.update` |
| `AssetsApi.delete_asset` | `client.video.assets.delete` |
| `AssetsApi.create_asset_playback_id` | `client.video.assets.create_playback_id` |
| `AssetsApi.get_asset_input_info` | `client.video.assets.retrieve_input_info` |
| `AssetsApi.generate_asset_track_subtitles` | `client.video.assets.generate_subtitles` |
| `LiveStreamsApi.signal_live_stream_complete` | `client.video.live_streams.complete` |
| `LiveStreamsApi.reset_stream_key` | `client.video.live_streams.reset_stream_key` |
| `DirectUploadsApi.create_direct_upload` | `client.video.uploads.create` |
| `DirectUploadsApi.cancel_direct_upload` | `client.video.uploads.cancel` |
| `PlaybackIDApi.get_asset_or_livestream_id` | `client.video.playback_ids.retrieve` |
| `PlaybackRestrictionsApi.update_referrer_domain_restriction` | `client.video.playback_restrictions.update_referrer` |
| `MetricsApi.list_all_metric_values` | `client.data.metrics.list` |
| `MetricsApi.list_insights` | `client.data.metrics.get_insights` |
| `MetricsApi.get_metric_timeseries_data` | `client.data.metrics.get_timeseries` |
| `MonitoringApi.list_monitoring_metrics` | `client.data.monitoring.metrics.list` |
| `MonitoringApi.get_monitoring_breakdown` | `client.data.monitoring.metrics.get_breakdown` |
| `DimensionsApi.list_dimension_values` | `client.data.dimensions.list_values` |
| `ExportsApi.list_exports_views` | `client.data.exports.list_video_views` |
| `VideoViewsApi.get_video_view` | `client.data.video_views.retrieve` |

## Pagination

In 5.x you requested each page yourself.

```python
page = 1
while True:
    response = assets_api.list_assets(limit=100, page=page)
    if not response.data:
        break
    for asset in response.data:
        print(asset.id, asset.status)
    page += 1
```

In 6.0 a list method returns a page object that you can iterate. It fetches further pages as you go. `limit` is the page size, not a cap on the total, so `break` out of the loop when you have enough.

```python
for asset in client.video.assets.list(limit=100):
    print(asset.id, asset.status)
```

To work a page at a time, use the page's `data`, `has_next_page()` and `get_next_page()`.

```python
page = client.video.assets.list(limit=100)
print(len(page.data))
if page.has_next_page():
    page = page.get_next_page()
    print(len(page.data))
```

With `AsyncMux`, use `async for` and `await page.get_next_page()`.

## Errors

In 5.x an error response raised `ApiException` or one of its subclasses, with the HTTP status in `.status` and the raw response body, a string, in `.body`.

```python
from mux_python.exceptions import ApiException, NotFoundException

try:
    # An asset that has been deleted. An ID that isn't well-formed is a 400, not a 404.
    assets_api.get_asset("t6IldG9DXN02fWnKMq3qfNp37K8LB4mO4ex7JSWcPvtU")
except NotFoundException as e:
    print("not found:", e.status, e.body)
except ApiException as e:
    print("API error:", e.status, e.reason, e.body)
```

In 6.0 every error inherits from `mux_python.APIError`. An error response raises a subclass of `mux_python.APIStatusError`, with the status in `.status_code`, the parsed JSON body (a dictionary) in `.body`, and the `httpx` response in `.response`.

```python
import mux_python

try:
    # An asset that has been deleted. An ID that isn't well-formed raises BadRequestError (400).
    client.video.assets.retrieve("t6IldG9DXN02fWnKMq3qfNp37K8LB4mO4ex7JSWcPvtU")
except mux_python.NotFoundError as e:
    print("not found:", e.status_code, e.body)
except mux_python.APIStatusError as e:
    print("API error:", e.status_code, e.body, e.response.headers)
```

| 5.x | 6.0 |
| --- | --- |
| `ApiException` | `APIStatusError` |
| `UnauthorizedException` (401) | `AuthenticationError` |
| `ForbiddenException` (403) | `PermissionDeniedError` |
| `NotFoundException` (404) | `NotFoundError` |
| `ServiceException` (5xx) | `InternalServerError` |
| `e.status` | `e.status_code` |
| `e.body` (string) | `e.body` (parsed JSON) |
| `e.headers` | `e.response.headers` |

6.0 also has `BadRequestError` (400), `ConflictError` (409), `UnprocessableEntityError` (422) and `RateLimitError` (429).

### Connection errors, retries and timeouts

In 5.x a network failure was not an `ApiException`. It surfaced as a `urllib3` exception, or in some TLS failures as `AttributeError: 'NoneType' object has no attribute 'decode'`, so code that caught only `ApiException` missed it.

```python
import urllib3

try:
    assets_api.list_assets(_request_timeout=20)
except urllib3.exceptions.HTTPError as e:
    print("could not reach Mux:", e)
```

In 6.0 a network failure raises `mux_python.APIConnectionError`, and a timeout raises its subclass `mux_python.APITimeoutError`. The underlying `httpx` exception is in `__cause__`.

5.x set no request timeout unless you passed `_request_timeout`, and never retried an error response. 6.0 times out after 60 seconds and retries a failed request twice, with a short backoff, on connection errors, timeouts, and 408, 409, 429 and 5xx responses. Change either default with `timeout` and `max_retries` on the client. If you wrapped 5.x calls in your own retry loop, remove it or set `max_retries=0`.

```python
import mux_python
from mux_python import Mux

client = Mux(timeout=20.0, max_retries=3)

try:
    client.video.assets.list()
except mux_python.APITimeoutError:
    print("timed out")
except mux_python.APIConnectionError as e:
    print("could not reach Mux:", e.__cause__)
```

A per-request `_request_timeout` in 5.x:

```python
asset = assets_api.get_asset("ASSET_ID", _request_timeout=5).data
```

becomes `with_options` in 6.0:

```python
asset = client.with_options(timeout=5.0, max_retries=0).video.assets.retrieve("ASSET_ID")
```

## Webhooks

5.x had no webhook support, so you verified the `Mux-Signature` header and parsed the JSON yourself, along these lines:

```python
import hashlib
import hmac
import json
import time


def verify_mux_signature(body: bytes, signature_header: str, secret: str) -> None:
    parts = dict(item.split("=", 1) for item in signature_header.split(","))
    signed = parts["t"].encode() + b"." + body
    expected = hmac.new(secret.encode(), signed, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, parts["v1"]):
        raise ValueError("signature does not match")
    if time.time() - int(parts["t"]) > 300:
        raise ValueError("timestamp too old")


verify_mux_signature(body, headers["Mux-Signature"], webhook_secret)
event = json.loads(body)
print(event["type"], event["data"]["id"])
```

6.0 does both. `client.webhooks.unwrap(body, headers=...)` checks the signature against your webhook signing secret and returns a typed event. It raises `WebhookVerificationError` if the header is missing, the signature does not match, or the request is more than five minutes old. Pass the raw request body (`bytes` or `str`), not re-serialized JSON.

```python
from mux_python import Mux, WebhookVerificationError

client = Mux()  # reads MUX_WEBHOOK_SECRET, or pass webhook_secret=

try:
    event = client.webhooks.unwrap(body, headers=headers)
except WebhookVerificationError as e:
    raise SystemExit(f"rejecting webhook: {e}")

print(event.type, event.data.id)
```

To check a signature without parsing the body, call `client.webhooks.verify_signature(body, headers=headers)`. Both methods run locally and are called without `await` on `AsyncMux`. [README.md](README.md#webhooks) has FastAPI and Flask examples.

## JWT signing

5.x had no helpers for signed playback, so you built tokens with a JWT library such as PyJWT:

```python
import base64
import os
import time

import jwt  # PyJWT

token = jwt.encode(
    {
        "sub": "PLAYBACK_ID",
        "aud": "v",
        "exp": int(time.time()) + 3600,
        "kid": os.environ["MUX_SIGNING_KEY"],
    },
    base64.b64decode(os.environ["MUX_PRIVATE_KEY"]),
    algorithm="RS256",
)
```

6.0 signs tokens with `client.jwt`. The signing key ID comes from `MUX_SIGNING_KEY` (or `jwt_signing_key=`) and the private key from `MUX_PRIVATE_KEY` (or `jwt_private_key=`), either as PEM or as the base64-encoded PEM that Mux gives you. Tokens expire after seven days unless you pass `expiration`.

```python
from mux_python import Mux

client = Mux()  # reads MUX_SIGNING_KEY and MUX_PRIVATE_KEY

# expiration is how long the token lasts from now, not a timestamp: pass 3600 or "1h", not int(time.time()) + 3600.
token = client.jwt.sign_playback_id("PLAYBACK_ID", expiration="1h")
thumbnail_token = client.jwt.sign_playback_id("PLAYBACK_ID", type="thumbnail", params={"time": "14"})
drm_token = client.jwt.sign_drm_license("PLAYBACK_ID")
counts_token = client.jwt.sign_viewer_counts("LIVE_STREAM_ID", type="live_stream")
```

Signing is local and is called without `await` on `AsyncMux`. See [README.md](README.md#jwt-helpers) for signing several token types in one call.
