# Mux Python API library

<!-- prettier-ignore -->
[![PyPI version](https://img.shields.io/pypi/v/mux-python.svg?label=pypi%20(stable))](https://pypi.org/project/mux-python/)

The Mux Python library provides convenient access to the Mux REST API from any Python 3.10+
application. The library includes type definitions for all request params and response fields,
and offers both synchronous and asynchronous clients powered by [httpx](https://github.com/encode/httpx).

Upgrading from 5.x? Version 6.0 is a new SDK; [MIGRATION.md](MIGRATION.md) lists what to change.

## MCP Server

This library has no MCP server of its own. To let an AI assistant work with the Mux API, connect it to the hosted Mux MCP Server at `https://mcp.mux.com`. [Using the Mux MCP Server](https://www.mux.com/docs/integrations/mcp-server) has the setup for each client.

## Documentation

The REST API documentation can be found on [docs.mux.com](https://docs.mux.com). The full API of this library can be found in [api.md](api.md).

## Installation

```sh
# install from PyPI
pip install mux-python
```

## Usage

The full API of this library can be found in [api.md](api.md).

```python
import os
from mux_python import Mux

client = Mux(
    token_id=os.environ.get("MUX_TOKEN_ID"),  # This is the default and can be omitted
    token_secret=os.environ.get("MUX_TOKEN_SECRET"),  # This is the default and can be omitted
)

asset = client.video.assets.create(
    inputs=[{"url": "https://storage.googleapis.com/muxdemofiles/mux-video-intro.mp4"}],
    playback_policies=["public"],
)
print(asset.id)
```

While you can provide a `token_id` keyword argument,
we recommend using [python-dotenv](https://pypi.org/project/python-dotenv/)
to add `MUX_TOKEN_ID="my token id"` to your `.env` file
so that your Token ID is not stored in source control.

## Async usage

Simply import `AsyncMux` instead of `Mux` and use `await` with each API call:

```python
import os
import asyncio
from mux_python import AsyncMux

client = AsyncMux(
    token_id=os.environ.get("MUX_TOKEN_ID"),  # This is the default and can be omitted
    token_secret=os.environ.get("MUX_TOKEN_SECRET"),  # This is the default and can be omitted
)


async def main() -> None:
    asset = await client.video.assets.create(
        inputs=[{"url": "https://storage.googleapis.com/muxdemofiles/mux-video-intro.mp4"}],
        playback_policies=["public"],
    )
    print(asset.id)


asyncio.run(main())
```

Functionality between the synchronous and asynchronous clients is otherwise identical.

### With aiohttp

By default, the async client uses `httpx` for HTTP requests. However, for improved concurrency performance you may also use `aiohttp` as the HTTP backend.

You can enable this by installing `aiohttp`:

```sh
# install from PyPI
pip install mux-python[aiohttp]
```

Then you can enable it by instantiating the client with `http_client=DefaultAioHttpClient()`:

```python
import os
import asyncio
from mux_python import DefaultAioHttpClient
from mux_python import AsyncMux


async def main() -> None:
    async with AsyncMux(
        token_id=os.environ.get("MUX_TOKEN_ID"),  # This is the default and can be omitted
        token_secret=os.environ.get("MUX_TOKEN_SECRET"),  # This is the default and can be omitted
        http_client=DefaultAioHttpClient(),
    ) as client:
        asset = await client.video.assets.create(
            inputs=[{"url": "https://storage.googleapis.com/muxdemofiles/mux-video-intro.mp4"}],
            playback_policies=["public"],
        )
        print(asset.id)


asyncio.run(main())
```

## Using types

Nested request parameters are [TypedDicts](https://docs.python.org/3/library/typing.html#typing.TypedDict). Responses are [Pydantic models](https://docs.pydantic.dev) which also provide helper methods for things like:

- Serializing back into JSON, `model.to_json()`
- Converting to a dictionary, `model.to_dict()`

Typed requests and responses provide autocomplete and documentation within your editor. If you would like to see type errors in VS Code to help catch bugs earlier, set `python.analysis.typeCheckingMode` to `basic`.

## Pagination

List methods in the Mux API are paginated.

This library provides auto-paginating iterators with each list response, so you do not have to request successive pages manually:

```python
from mux_python import Mux

client = Mux()

all_delivery_usages = []
# Automatically fetches more pages as needed.
for delivery_usage in client.video.delivery_usage.list():
    # Do something with delivery_usage here
    all_delivery_usages.append(delivery_usage)
print(all_delivery_usages)
```

Or, asynchronously:

```python
import asyncio
from mux_python import AsyncMux

client = AsyncMux()


async def main() -> None:
    all_delivery_usages = []
    # Iterate through items across all pages, issuing requests as needed.
    async for delivery_usage in client.video.delivery_usage.list():
        all_delivery_usages.append(delivery_usage)
    print(all_delivery_usages)


asyncio.run(main())
```

Alternatively, you can use the `.has_next_page()`, `.next_page_info()`, or `.get_next_page()` methods for more granular control working with pages:

```python
first_page = await client.video.delivery_usage.list()
if first_page.has_next_page():
    print(f"will fetch next page using these details: {first_page.next_page_info()}")
    next_page = await first_page.get_next_page()
    print(f"number of items we just fetched: {len(next_page.data)}")

# Remove `await` for non-async usage.
```

Or just work directly with the returned data:

```python
first_page = await client.video.delivery_usage.list()

print(f"page number: {first_page.page}")  # => "page number: 1"
for delivery_usage in first_page.data:
    print(delivery_usage.asset_id)

# Remove `await` for non-async usage.
```

## Nested params

Nested parameters are dictionaries, typed using `TypedDict`, for example:

```python
from mux_python import Mux

client = Mux()

asset = client.video.assets.create(
    inputs=[{"url": "https://storage.googleapis.com/muxdemofiles/mux-video-intro.mp4"}],
    meta={"title": "My Video Title"},
)
print(asset.id)
```

## Robots

A Robots job runs an AI workflow, such as a summary or chapters, on one of your assets. Create the job, then retrieve it until it finishes:

```python
import time
from mux_python import Mux

client = Mux()

job = client.robots.jobs.summarize.create(
    parameters={"asset_id": "ASSET_ID"},
)

# A job is "pending" or "processing" until it ends as "completed", "errored" or "cancelled"
while job.status in ("pending", "processing"):
    time.sleep(2)
    job = client.robots.jobs.summarize.retrieve(job.id)

if job.status == "completed" and job.outputs:
    print(job.outputs.title)
    print(job.outputs.description)
    print(job.outputs.tags)
```

A workflow's options go in `parameters`. Every workflow has the same `create` and `retrieve` pair, listed in [api.md](api.md).

## JWT helpers

`client.jwt` signs the tokens Mux uses for [signed playback](https://www.mux.com/docs/guides/secure-video-playback) and [viewer counts](https://www.mux.com/docs/guides/see-how-many-people-are-watching). The signing key ID defaults to the `jwt_signing_key` client option (`MUX_SIGNING_KEY`) and the private key to the `jwt_private_key` client option (`MUX_PRIVATE_KEY`); pass `key_id` and `key_secret` to override them for one call. Tokens expire after 7 days unless you pass an `expiration`: how long the token lasts from now, as a number of seconds or a string such as `"1d"`. Signing happens locally, so the async client's methods are called without `await`. Full signatures are in [api.md](api.md#jwt).

```python
from mux_python import Mux

client = Mux()

# Playback; `type` defaults to "video"
token = client.jwt.sign_playback_id("PLAYBACK_ID")
# https://stream.mux.com/PLAYBACK_ID.m3u8?token={token}

# Images: "thumbnail", "gif" or "storyboard", with image options as string params
thumbnail_token = client.jwt.sign_playback_id(
    "PLAYBACK_ID",
    type="thumbnail",
    params={"time": "14", "width": "100"},
)
# https://image.mux.com/PLAYBACK_ID/thumbnail.jpg?token={thumbnail_token}

drm_token = client.jwt.sign_drm_license("PLAYBACK_ID")

# Viewer counts: type is "live_stream", "asset", "video" or "playback"
counts_token = client.jwt.sign_viewer_counts("LIVE_STREAM_ID", type="live_stream")
# https://stats.mux.com/counts?token={counts_token}
```

### Signing several tokens at once

Pass a list of types to get one token per type, keyed by Mux Player's token attribute names (`playback-token`, `thumbnail-token`, `storyboard-token`, `drm-token`). To give one type its own params, pass a `(type, params)` pair:

```python
tokens = client.jwt.sign_playback_id(
    "PLAYBACK_ID",
    expiration="1d",
    type=["video", ("thumbnail", {"time": "2"}), "storyboard", "drm_license"],
)
# {"playback-token": "…", "thumbnail-token": "…", "storyboard-token": "…", "drm-token": "…"}
```

## Webhooks

`client.webhooks.unwrap(body, headers=headers)` checks a webhook's `Mux-Signature` header against your webhook signing secret and returns the parsed event. It raises `WebhookVerificationError` if the header is missing or malformed, the signature doesn't match, or the request is more than 5 minutes old. See [Verify webhook signatures](https://www.mux.com/docs/core/verify-webhook-signatures).

Pass the raw request body (`str` or `bytes`), not parsed JSON: re-serializing changes the bytes, and the signature no longer matches. The secret defaults to the `webhook_secret` client option (`MUX_WEBHOOK_SECRET`). It's the signing secret shown for the webhook in your dashboard, not your API token secret; you can also pass it as `secret=`. Verification is local, so the async client's method is called without `await`.

```python
from fastapi import FastAPI, Request
from mux_python import AsyncMux

client = AsyncMux()
app = FastAPI()


@app.post("/webhooks")
async def webhooks(request: Request) -> dict[str, bool]:
    event = client.webhooks.unwrap(await request.body(), headers=request.headers)

    # `event` is a union of every webhook event; checking `event.type` narrows it
    print(event.type)

    return {"received": True}
```

With Flask, read the raw body with `request.get_data()`:

```python
from flask import Flask, request
from mux_python import Mux, WebhookVerificationError

client = Mux()
app = Flask(__name__)


@app.post("/webhooks")
def webhooks():
    try:
        event = client.webhooks.unwrap(request.get_data(), headers=dict(request.headers))
    except WebhookVerificationError as err:
        return f"Webhook error: {err}", 400
    print(event.type)
    return {"received": True}
```

To check a signature without parsing the body, `client.webhooks.verify_signature(body, headers=headers)` returns `None` when it's valid and raises `WebhookVerificationError` otherwise.

## Handling errors

When the library is unable to connect to the API (for example, due to network connection problems or a timeout), a subclass of `mux_python.APIConnectionError` is raised.

When the API returns a non-success status code (that is, 4xx or 5xx
response), a subclass of `mux_python.APIStatusError` is raised, containing `status_code`, `body` and `response` properties.

All errors inherit from `mux_python.APIError`.

```python
import mux_python
from mux_python import Mux

client = Mux()

try:
    client.video.live_streams.create(
        playback_policies=["public"],
    )
except mux_python.APIConnectionError as e:
    print("The server could not be reached")
    print(e.__cause__)  # an underlying Exception, likely raised within httpx.
except mux_python.RateLimitError as e:
    print("A 429 status code was received; we should back off a bit.")
except mux_python.APIStatusError as e:
    print("Another non-200-range status code was received")
    print(e.status_code)
    print(e.body)  # the parsed JSON error body, or the raw text when it isn't JSON
    print(e.response)
```

Error codes are as follows:

| Status Code | Error Type                 |
| ----------- | -------------------------- |
| 400         | `BadRequestError`          |
| 401         | `AuthenticationError`      |
| 403         | `PermissionDeniedError`    |
| 404         | `NotFoundError`            |
| 409         | `ConflictError`            |
| 422         | `UnprocessableEntityError` |
| 429         | `RateLimitError`           |
| >=500       | `InternalServerError`      |
| N/A         | `APIConnectionError`       |

### Retries

Certain errors are automatically retried 2 times by default, with a short exponential backoff.
Connection errors (for example, due to a network connectivity problem), 408 Request Timeout, 409 Conflict,
429 Rate Limit, and >=500 Internal errors are all retried by default.

You can use the `max_retries` option to configure or disable retry settings:

```python
from mux_python import Mux

# Configure the default for all requests:
client = Mux(
    # default is 2
    max_retries=0,
)

# Or, configure per-request:
client.with_options(max_retries=5).video.assets.retrieve(
    "t02rm...",
)
```

### Timeouts

By default requests time out after 1 minute. You can configure this with a `timeout` option,
which accepts a float or an [`httpx.Timeout`](https://www.python-httpx.org/advanced/timeouts/#fine-tuning-the-configuration) object:

```python
import httpx
from mux_python import Mux

# Configure the default for all requests:
client = Mux(
    # 20 seconds (default is 1 minute)
    timeout=20.0,
)

# More granular control:
client = Mux(
    timeout=httpx.Timeout(60.0, read=5.0, write=10.0, connect=2.0),
)

# Override per-request:
client.with_options(timeout=5.0).video.assets.retrieve(
    "t02rm...",
)
```

On timeout, an `APITimeoutError` is thrown.

Note that requests that time out are [retried twice by default](#retries).

## Advanced

### Logging

We use the standard library [`logging`](https://docs.python.org/3/library/logging.html) module.

You can enable logging by setting the environment variable `MUX_LOG` to `info`.

```shell
$ export MUX_LOG=info
```

Or to `debug` for more verbose logging.

### How to tell whether `None` means `null` or missing

In an API response, a field may be explicitly `null`, or missing entirely; in either case, its value is `None` in this library. You can differentiate the two cases with `.model_fields_set`:

```py
if response.my_field is None:
    if "my_field" not in response.model_fields_set:
        print('Got json like {}, without a "my_field" key present at all.')
    else:
        print('Got json like {"my_field": null}.')
```

### Accessing raw response data (e.g. headers)

The "raw" Response object can be accessed by prefixing `.with_raw_response.` to any HTTP method call, e.g.,

```py
from mux_python import Mux

client = Mux()
response = client.video.assets.with_raw_response.create(
    inputs=[{"url": "https://storage.googleapis.com/muxdemofiles/mux-video-intro.mp4"}],
    playback_policies=["public"],
)
print(response.headers.get("X-My-Header"))

asset = response.parse()  # get the object that `video.assets.create()` would have returned
print(asset.id)
```

These methods return an [`APIResponse`](https://github.com/muxinc/mux-python/tree/main/src/mux_python/_response.py) object.

The async client returns an [`AsyncAPIResponse`](https://github.com/muxinc/mux-python/tree/main/src/mux_python/_response.py) with the same structure, the only difference being `await`able methods for reading the response content.

#### `.with_streaming_response`

The above interface eagerly reads the full response body when you make the request, which may not always be what you want.

To stream the response body, use `.with_streaming_response` instead, which requires a context manager and only reads the response body once you call `.read()`, `.text()`, `.json()`, `.iter_bytes()`, `.iter_text()`, `.iter_lines()` or `.parse()`. In the async client, these are async methods.

```python
with client.video.assets.with_streaming_response.create(
    inputs=[{"url": "https://storage.googleapis.com/muxdemofiles/mux-video-intro.mp4"}],
    playback_policies=["public"],
) as response:
    print(response.headers.get("X-My-Header"))

    for line in response.iter_lines():
        print(line)
```

The context manager is required so that the response will reliably be closed.

### Making custom/undocumented requests

This library is typed for convenient access to the documented API.

If you need to access undocumented endpoints, params, or response properties, the library can still be used.

#### Undocumented endpoints

To make requests to undocumented endpoints, you can make requests using `client.get`, `client.post`, and other
http verbs. Options on the client will be respected (such as retries) when making this request.

```py
import httpx

response = client.post(
    "/foo",
    cast_to=httpx.Response,
    body={"my_param": True},
)

print(response.headers.get("x-foo"))
```

#### Undocumented request params

If you want to explicitly send an extra param, you can do so with the `extra_query`, `extra_body`, and `extra_headers` request
options.

#### Undocumented response properties

To access undocumented response properties, you can access the extra fields like `response.unknown_prop`. You
can also get all the extra fields on the Pydantic model as a dict with
[`response.model_extra`](https://docs.pydantic.dev/latest/api/base_model/#pydantic.BaseModel.model_extra).

### Configuring the HTTP client

You can directly override the [httpx client](https://www.python-httpx.org/api/#client) to customize it for your use case, including:

- Support for [proxies](https://www.python-httpx.org/advanced/proxies/)
- Custom [transports](https://www.python-httpx.org/advanced/transports/)
- Additional [advanced](https://www.python-httpx.org/advanced/clients/) functionality

```python
import httpx
from mux_python import Mux, DefaultHttpxClient

client = Mux(
    # Or use the `MUX_BASE_URL` env var
    base_url="http://my.test.server.example.com:8083",
    http_client=DefaultHttpxClient(
        proxy="http://my.test.proxy.example.com",
        transport=httpx.HTTPTransport(local_address="0.0.0.0"),
    ),
)
```

You can also customize the client on a per-request basis by using `with_options()`:

```python
client.with_options(http_client=DefaultHttpxClient(...))
```

### Managing HTTP resources

By default the library closes underlying HTTP connections whenever the client is [garbage collected](https://docs.python.org/3/reference/datamodel.html#object.__del__). You can manually close the client using the `.close()` method if desired, or with a context manager that closes when exiting.

```py
from mux_python import Mux

with Mux() as client:
    # make requests here
    ...

# HTTP client is now closed
```

## Versioning

This package generally follows [SemVer](https://semver.org/spec/v2.0.0.html) conventions, though certain backwards-incompatible changes may be released as minor versions:

1. Changes that only affect static types, without breaking runtime behavior.
2. Changes to library internals which are technically public but not intended or documented for external use. _(Please open a GitHub issue to let us know if you are relying on such internals.)_
3. Changes that we do not expect to impact the vast majority of users in practice.

We take backwards-compatibility seriously and work hard to ensure you can rely on a smooth upgrade experience.

We are keen for your feedback; please open an [issue](https://www.github.com/muxinc/mux-python/issues) with questions, bugs, or suggestions.

### Determining the installed version

If you've upgraded to the latest version but aren't seeing any new features you were expecting then your python environment is likely still using an older version.

You can determine the version that is being used at runtime with:

```py
import mux_python

print(mux_python.__version__)
```

## Requirements

Python 3.10 or higher.

## Contributing

See [the contributing documentation](./CONTRIBUTING.md).
