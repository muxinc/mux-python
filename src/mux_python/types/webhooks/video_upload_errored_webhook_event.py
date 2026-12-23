# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .base_webhook_event import BaseWebhookEvent
from .webhook_direct_upload import WebhookDirectUpload

__all__ = ["VideoUploadErroredWebhookEvent"]


class VideoUploadErroredWebhookEvent(BaseWebhookEvent):
    data: WebhookDirectUpload  # type: ignore

    type: Literal["video.upload.errored"]  # type: ignore
