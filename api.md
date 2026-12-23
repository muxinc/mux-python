# Shared Types

```python
from mux_python.types import CreatePlaybackIdRequest, PlaybackId, PlaybackPolicy
```

# [Video](src/mux_python/resources/video/api.md)

# [Robots](src/mux_python/resources/robots/api.md)

# [Data](src/mux_python/resources/data/api.md)

# System

## SigningKeys

Types:

```python
from mux_python.types.system import SigningKey, SigningKeyResponse
```

Methods:

- <code title="post /system/v1/signing-keys">client.system.signing_keys.<a href="./src/mux_python/resources/system/signing_keys.py">create</a>() -> <a href="./src/mux_python/types/system/signing_key.py">SigningKey</a></code>
- <code title="get /system/v1/signing-keys/{SIGNING_KEY_ID}">client.system.signing_keys.<a href="./src/mux_python/resources/system/signing_keys.py">retrieve</a>(signing_key_id) -> <a href="./src/mux_python/types/system/signing_key.py">SigningKey</a></code>
- <code title="get /system/v1/signing-keys">client.system.signing_keys.<a href="./src/mux_python/resources/system/signing_keys.py">list</a>(\*\*<a href="src/mux_python/types/system/signing_key_list_params.py">params</a>) -> <a href="./src/mux_python/types/system/signing_key.py">SyncBasePage[SigningKey]</a></code>
- <code title="delete /system/v1/signing-keys/{SIGNING_KEY_ID}">client.system.signing_keys.<a href="./src/mux_python/resources/system/signing_keys.py">delete</a>(signing_key_id) -> None</code>

## Utilities

Types:

```python
from mux_python.types.system import WhoamiResponse, UtilityWhoamiResponse
```

Methods:

- <code title="get /system/v1/whoami">client.system.utilities.<a href="./src/mux_python/resources/system/utilities.py">whoami</a>() -> <a href="./src/mux_python/types/system/utility_whoami_response.py">UtilityWhoamiResponse</a></code>

## UsageExports

Types:

```python
from mux_python.types.system import UsageExport, UsageExportsMeta, UsageExportsResponse
```

Methods:

- <code title="get /system/v1/usage/exports">client.system.usage_exports.<a href="./src/mux_python/resources/system/usage_exports.py">list</a>(\*\*<a href="src/mux_python/types/system/usage_export_list_params.py">params</a>) -> <a href="./src/mux_python/types/system/usage_exports_response.py">UsageExportsResponse</a></code>

## Webhooks

Types:

```python
from mux_python.types.system import Webhook, WebhookResponse
```

Methods:

- <code title="post /system/v1/webhooks">client.system.webhooks.<a href="./src/mux_python/resources/system/webhooks.py">create</a>(\*\*<a href="src/mux_python/types/system/webhook_create_params.py">params</a>) -> <a href="./src/mux_python/types/system/webhook.py">Optional[Webhook]</a></code>
- <code title="get /system/v1/webhooks/{WEBHOOK_ID}">client.system.webhooks.<a href="./src/mux_python/resources/system/webhooks.py">retrieve</a>(webhook_id) -> <a href="./src/mux_python/types/system/webhook.py">Optional[Webhook]</a></code>
- <code title="patch /system/v1/webhooks/{WEBHOOK_ID}">client.system.webhooks.<a href="./src/mux_python/resources/system/webhooks.py">update</a>(webhook_id, \*\*<a href="src/mux_python/types/system/webhook_update_params.py">params</a>) -> <a href="./src/mux_python/types/system/webhook.py">Optional[Webhook]</a></code>
- <code title="get /system/v1/webhooks">client.system.webhooks.<a href="./src/mux_python/resources/system/webhooks.py">list</a>(\*\*<a href="src/mux_python/types/system/webhook_list_params.py">params</a>) -> <a href="./src/mux_python/types/system/webhook.py">SyncBasePage[Webhook]</a></code>
- <code title="delete /system/v1/webhooks/{WEBHOOK_ID}">client.system.webhooks.<a href="./src/mux_python/resources/system/webhooks.py">delete</a>(webhook_id) -> None</code>

# [Webhooks](src/mux_python/resources/webhooks/api.md)

# JWT

Methods:

- <code>client.jwt.<a href="./src/mux_python/resources/jwt.py">sign_playback_id</a>(playback_id, \*\*options) -> str | Dict[str, str]</code>
- <code>client.jwt.<a href="./src/mux_python/resources/jwt.py">sign_drm_license</a>(playback_id, \*\*options) -> str</code>
- <code>client.jwt.<a href="./src/mux_python/resources/jwt.py">sign_viewer_counts</a>(id, \*\*options) -> str</code>
