# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .assets import (
    AssetsResource,
    AsyncAssetsResource,
    AssetsResourceWithRawResponse,
    AsyncAssetsResourceWithRawResponse,
    AssetsResourceWithStreamingResponse,
    AsyncAssetsResourceWithStreamingResponse,
)
from .uploads import (
    UploadsResource,
    AsyncUploadsResource,
    UploadsResourceWithRawResponse,
    AsyncUploadsResourceWithRawResponse,
    UploadsResourceWithStreamingResponse,
    AsyncUploadsResourceWithStreamingResponse,
)
from .playback import (
    PlaybackResource,
    AsyncPlaybackResource,
    PlaybackResourceWithRawResponse,
    AsyncPlaybackResourceWithRawResponse,
    PlaybackResourceWithStreamingResponse,
    AsyncPlaybackResourceWithStreamingResponse,
)
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from .live_streams import (
    LiveStreamsResource,
    AsyncLiveStreamsResource,
    LiveStreamsResourceWithRawResponse,
    AsyncLiveStreamsResourceWithRawResponse,
    LiveStreamsResourceWithStreamingResponse,
    AsyncLiveStreamsResourceWithStreamingResponse,
)
from .playback_ids import (
    PlaybackIdsResource,
    AsyncPlaybackIdsResource,
    PlaybackIdsResourceWithRawResponse,
    AsyncPlaybackIdsResourceWithRawResponse,
    PlaybackIdsResourceWithStreamingResponse,
    AsyncPlaybackIdsResourceWithStreamingResponse,
)
from .delivery_usage import (
    DeliveryUsageResource,
    AsyncDeliveryUsageResource,
    DeliveryUsageResourceWithRawResponse,
    AsyncDeliveryUsageResourceWithRawResponse,
    DeliveryUsageResourceWithStreamingResponse,
    AsyncDeliveryUsageResourceWithStreamingResponse,
)
from .drm_configurations import (
    DRMConfigurationsResource,
    AsyncDRMConfigurationsResource,
    DRMConfigurationsResourceWithRawResponse,
    AsyncDRMConfigurationsResourceWithRawResponse,
    DRMConfigurationsResourceWithStreamingResponse,
    AsyncDRMConfigurationsResourceWithStreamingResponse,
)
from .playback_restrictions import (
    PlaybackRestrictionsResource,
    AsyncPlaybackRestrictionsResource,
    PlaybackRestrictionsResourceWithRawResponse,
    AsyncPlaybackRestrictionsResourceWithRawResponse,
    PlaybackRestrictionsResourceWithStreamingResponse,
    AsyncPlaybackRestrictionsResourceWithStreamingResponse,
)
from .transcription_vocabularies import (
    TranscriptionVocabulariesResource,
    AsyncTranscriptionVocabulariesResource,
    TranscriptionVocabulariesResourceWithRawResponse,
    AsyncTranscriptionVocabulariesResourceWithRawResponse,
    TranscriptionVocabulariesResourceWithStreamingResponse,
    AsyncTranscriptionVocabulariesResourceWithStreamingResponse,
)

__all__ = ["VideoResource", "AsyncVideoResource"]


class VideoResource(SyncAPIResource):
    @cached_property
    def assets(self) -> AssetsResource:
        """
        An asset refers to a piece of media content that is stored or is being live streamed through the Mux system. An asset always has a duration and one or more tracks (audio, video, and text data).

        The media content of an asset cannot be updated once created, however an asset can be used to create another asset, and can be modified within that process.
        """
        return AssetsResource(self._client)

    @cached_property
    def delivery_usage(self) -> DeliveryUsageResource:
        """
        The Delivery Usage API allows you to get delivery/streaming usage details for each asset and across all assets. Delivery usage details are aggregated every hour at the top of the hour and can be requested for a specified time window within the last 90 days starting at 12 hours prior to when the request is made.

        Assets are ordered by delivery usage starting with the one with the highest usage. Only assets with delivery usage greater than 0 seconds are returned in the response.
        """
        return DeliveryUsageResource(self._client)

    @cached_property
    def live_streams(self) -> LiveStreamsResource:
        """A Live Stream represents a unique live stream of video being pushed to Mux.

        It includes configuration details (a Stream Key) for live broadcasting software/hardware and a Playback ID for playing the stream anywhere. Currently, RTMP is the only supported method of ingesting video. Use rtmp://global-live.mux.com:5222/app with the Live Stream's Stream Key for getting the video into Mux, and use https://stream.mux.com with the Live Stream's Playback ID for playback.

        A Live Stream can be used once for a specific event, or re-used forever. If you're building an application like Facebook Live or Twitch, you could create one Live Stream per user. This allows them to configure their broadcasting software once, and the Live Stream Playback ID will always show their latest stream.

        Each RTMP session creates a new video asset automatically. You can set up a webhook to be notified each time a broadcast (or Live Stream RTMP session) begins or ends with the video.live_stream.active and video.live_stream.idle events respectively. Assets that are created from a Live Stream have the same behavior as other Assets you create.

        Learn more about [how to go live in our guides](https://docs.mux.com/guides/start-live-streaming).
        """
        return LiveStreamsResource(self._client)

    @cached_property
    def playback_ids(self) -> PlaybackIdsResource:
        """
        Operations related to the manipulation of playback IDs, through which users are able to stream videos and live streams from Mux.
        """
        return PlaybackIdsResource(self._client)

    @cached_property
    def playback_restrictions(self) -> PlaybackRestrictionsResource:
        """Playback Restrictions allows you to set additional rules for playing videos.

        You can set the domains/hostnames allowed to play your videos. For instance, viewers can play videos embedded on the `https://example.com` website when you set the Playback Restrictions with `example.com` as an allowed domain. Any Video requests from other websites are denied. Additionally, you can set rules for what user agents to allow. Please see [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation) for more details on this feature.
        """
        return PlaybackRestrictionsResource(self._client)

    @cached_property
    def transcription_vocabularies(self) -> TranscriptionVocabulariesResource:
        """
        Transcription Vocabularies allows you to provide collections of phrases like proper nouns, technical jargon, and uncommon words as part of captioning workflows. When using Auto-Generated Captions, Transcription Vocabularies increase the likelihood of correct speech recognition for these words and phrases.
        """
        return TranscriptionVocabulariesResource(self._client)

    @cached_property
    def uploads(self) -> UploadsResource:
        """
        Direct upload allows you to push assets directly to Mux storage instead of needing to go through your own first. When you create a new direct upload, we'll give you back a signed URL for a Google Cloud Storage bucket. Their storage API is S3 compatible, so whatever tool you use to upload to either GCS or S3 should work, just remember you're probably uploading large video files and should [take advantage of things like resumable or multipart uploads](https://cloud.google.com/storage/docs/json_api/v1/how-tos/resumable-upload).

        Particularly for customers that deal with a lot of user-generated content, it's common to expect quite a few abandoned uploads. To keep those abandoned uploads from cluttering up your asset lists, we don't create an asset for you until the upload is complete. Once that asset is created, you can expect all of the normal asset-related webhooks.
        """
        return UploadsResource(self._client)

    @cached_property
    def drm_configurations(self) -> DRMConfigurationsResource:
        """
        DRM Configurations allow you to adjust the security level of content delivered through Mux Video's Digital Rights Management (DRM) feature.
        """
        return DRMConfigurationsResource(self._client)

    @cached_property
    def playback(self) -> PlaybackResource:
        return PlaybackResource(self._client)

    @cached_property
    def with_raw_response(self) -> VideoResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return VideoResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> VideoResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return VideoResourceWithStreamingResponse(self)


class AsyncVideoResource(AsyncAPIResource):
    @cached_property
    def assets(self) -> AsyncAssetsResource:
        """
        An asset refers to a piece of media content that is stored or is being live streamed through the Mux system. An asset always has a duration and one or more tracks (audio, video, and text data).

        The media content of an asset cannot be updated once created, however an asset can be used to create another asset, and can be modified within that process.
        """
        return AsyncAssetsResource(self._client)

    @cached_property
    def delivery_usage(self) -> AsyncDeliveryUsageResource:
        """
        The Delivery Usage API allows you to get delivery/streaming usage details for each asset and across all assets. Delivery usage details are aggregated every hour at the top of the hour and can be requested for a specified time window within the last 90 days starting at 12 hours prior to when the request is made.

        Assets are ordered by delivery usage starting with the one with the highest usage. Only assets with delivery usage greater than 0 seconds are returned in the response.
        """
        return AsyncDeliveryUsageResource(self._client)

    @cached_property
    def live_streams(self) -> AsyncLiveStreamsResource:
        """A Live Stream represents a unique live stream of video being pushed to Mux.

        It includes configuration details (a Stream Key) for live broadcasting software/hardware and a Playback ID for playing the stream anywhere. Currently, RTMP is the only supported method of ingesting video. Use rtmp://global-live.mux.com:5222/app with the Live Stream's Stream Key for getting the video into Mux, and use https://stream.mux.com with the Live Stream's Playback ID for playback.

        A Live Stream can be used once for a specific event, or re-used forever. If you're building an application like Facebook Live or Twitch, you could create one Live Stream per user. This allows them to configure their broadcasting software once, and the Live Stream Playback ID will always show their latest stream.

        Each RTMP session creates a new video asset automatically. You can set up a webhook to be notified each time a broadcast (or Live Stream RTMP session) begins or ends with the video.live_stream.active and video.live_stream.idle events respectively. Assets that are created from a Live Stream have the same behavior as other Assets you create.

        Learn more about [how to go live in our guides](https://docs.mux.com/guides/start-live-streaming).
        """
        return AsyncLiveStreamsResource(self._client)

    @cached_property
    def playback_ids(self) -> AsyncPlaybackIdsResource:
        """
        Operations related to the manipulation of playback IDs, through which users are able to stream videos and live streams from Mux.
        """
        return AsyncPlaybackIdsResource(self._client)

    @cached_property
    def playback_restrictions(self) -> AsyncPlaybackRestrictionsResource:
        """Playback Restrictions allows you to set additional rules for playing videos.

        You can set the domains/hostnames allowed to play your videos. For instance, viewers can play videos embedded on the `https://example.com` website when you set the Playback Restrictions with `example.com` as an allowed domain. Any Video requests from other websites are denied. Additionally, you can set rules for what user agents to allow. Please see [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation) for more details on this feature.
        """
        return AsyncPlaybackRestrictionsResource(self._client)

    @cached_property
    def transcription_vocabularies(self) -> AsyncTranscriptionVocabulariesResource:
        """
        Transcription Vocabularies allows you to provide collections of phrases like proper nouns, technical jargon, and uncommon words as part of captioning workflows. When using Auto-Generated Captions, Transcription Vocabularies increase the likelihood of correct speech recognition for these words and phrases.
        """
        return AsyncTranscriptionVocabulariesResource(self._client)

    @cached_property
    def uploads(self) -> AsyncUploadsResource:
        """
        Direct upload allows you to push assets directly to Mux storage instead of needing to go through your own first. When you create a new direct upload, we'll give you back a signed URL for a Google Cloud Storage bucket. Their storage API is S3 compatible, so whatever tool you use to upload to either GCS or S3 should work, just remember you're probably uploading large video files and should [take advantage of things like resumable or multipart uploads](https://cloud.google.com/storage/docs/json_api/v1/how-tos/resumable-upload).

        Particularly for customers that deal with a lot of user-generated content, it's common to expect quite a few abandoned uploads. To keep those abandoned uploads from cluttering up your asset lists, we don't create an asset for you until the upload is complete. Once that asset is created, you can expect all of the normal asset-related webhooks.
        """
        return AsyncUploadsResource(self._client)

    @cached_property
    def drm_configurations(self) -> AsyncDRMConfigurationsResource:
        """
        DRM Configurations allow you to adjust the security level of content delivered through Mux Video's Digital Rights Management (DRM) feature.
        """
        return AsyncDRMConfigurationsResource(self._client)

    @cached_property
    def playback(self) -> AsyncPlaybackResource:
        return AsyncPlaybackResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncVideoResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncVideoResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncVideoResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncVideoResourceWithStreamingResponse(self)


class VideoResourceWithRawResponse:
    def __init__(self, video: VideoResource) -> None:
        self._video = video

    @cached_property
    def assets(self) -> AssetsResourceWithRawResponse:
        """
        An asset refers to a piece of media content that is stored or is being live streamed through the Mux system. An asset always has a duration and one or more tracks (audio, video, and text data).

        The media content of an asset cannot be updated once created, however an asset can be used to create another asset, and can be modified within that process.
        """
        return AssetsResourceWithRawResponse(self._video.assets)

    @cached_property
    def delivery_usage(self) -> DeliveryUsageResourceWithRawResponse:
        """
        The Delivery Usage API allows you to get delivery/streaming usage details for each asset and across all assets. Delivery usage details are aggregated every hour at the top of the hour and can be requested for a specified time window within the last 90 days starting at 12 hours prior to when the request is made.

        Assets are ordered by delivery usage starting with the one with the highest usage. Only assets with delivery usage greater than 0 seconds are returned in the response.
        """
        return DeliveryUsageResourceWithRawResponse(self._video.delivery_usage)

    @cached_property
    def live_streams(self) -> LiveStreamsResourceWithRawResponse:
        """A Live Stream represents a unique live stream of video being pushed to Mux.

        It includes configuration details (a Stream Key) for live broadcasting software/hardware and a Playback ID for playing the stream anywhere. Currently, RTMP is the only supported method of ingesting video. Use rtmp://global-live.mux.com:5222/app with the Live Stream's Stream Key for getting the video into Mux, and use https://stream.mux.com with the Live Stream's Playback ID for playback.

        A Live Stream can be used once for a specific event, or re-used forever. If you're building an application like Facebook Live or Twitch, you could create one Live Stream per user. This allows them to configure their broadcasting software once, and the Live Stream Playback ID will always show their latest stream.

        Each RTMP session creates a new video asset automatically. You can set up a webhook to be notified each time a broadcast (or Live Stream RTMP session) begins or ends with the video.live_stream.active and video.live_stream.idle events respectively. Assets that are created from a Live Stream have the same behavior as other Assets you create.

        Learn more about [how to go live in our guides](https://docs.mux.com/guides/start-live-streaming).
        """
        return LiveStreamsResourceWithRawResponse(self._video.live_streams)

    @cached_property
    def playback_ids(self) -> PlaybackIdsResourceWithRawResponse:
        """
        Operations related to the manipulation of playback IDs, through which users are able to stream videos and live streams from Mux.
        """
        return PlaybackIdsResourceWithRawResponse(self._video.playback_ids)

    @cached_property
    def playback_restrictions(self) -> PlaybackRestrictionsResourceWithRawResponse:
        """Playback Restrictions allows you to set additional rules for playing videos.

        You can set the domains/hostnames allowed to play your videos. For instance, viewers can play videos embedded on the `https://example.com` website when you set the Playback Restrictions with `example.com` as an allowed domain. Any Video requests from other websites are denied. Additionally, you can set rules for what user agents to allow. Please see [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation) for more details on this feature.
        """
        return PlaybackRestrictionsResourceWithRawResponse(self._video.playback_restrictions)

    @cached_property
    def transcription_vocabularies(self) -> TranscriptionVocabulariesResourceWithRawResponse:
        """
        Transcription Vocabularies allows you to provide collections of phrases like proper nouns, technical jargon, and uncommon words as part of captioning workflows. When using Auto-Generated Captions, Transcription Vocabularies increase the likelihood of correct speech recognition for these words and phrases.
        """
        return TranscriptionVocabulariesResourceWithRawResponse(self._video.transcription_vocabularies)

    @cached_property
    def uploads(self) -> UploadsResourceWithRawResponse:
        """
        Direct upload allows you to push assets directly to Mux storage instead of needing to go through your own first. When you create a new direct upload, we'll give you back a signed URL for a Google Cloud Storage bucket. Their storage API is S3 compatible, so whatever tool you use to upload to either GCS or S3 should work, just remember you're probably uploading large video files and should [take advantage of things like resumable or multipart uploads](https://cloud.google.com/storage/docs/json_api/v1/how-tos/resumable-upload).

        Particularly for customers that deal with a lot of user-generated content, it's common to expect quite a few abandoned uploads. To keep those abandoned uploads from cluttering up your asset lists, we don't create an asset for you until the upload is complete. Once that asset is created, you can expect all of the normal asset-related webhooks.
        """
        return UploadsResourceWithRawResponse(self._video.uploads)

    @cached_property
    def drm_configurations(self) -> DRMConfigurationsResourceWithRawResponse:
        """
        DRM Configurations allow you to adjust the security level of content delivered through Mux Video's Digital Rights Management (DRM) feature.
        """
        return DRMConfigurationsResourceWithRawResponse(self._video.drm_configurations)

    @cached_property
    def playback(self) -> PlaybackResourceWithRawResponse:
        return PlaybackResourceWithRawResponse(self._video.playback)


class AsyncVideoResourceWithRawResponse:
    def __init__(self, video: AsyncVideoResource) -> None:
        self._video = video

    @cached_property
    def assets(self) -> AsyncAssetsResourceWithRawResponse:
        """
        An asset refers to a piece of media content that is stored or is being live streamed through the Mux system. An asset always has a duration and one or more tracks (audio, video, and text data).

        The media content of an asset cannot be updated once created, however an asset can be used to create another asset, and can be modified within that process.
        """
        return AsyncAssetsResourceWithRawResponse(self._video.assets)

    @cached_property
    def delivery_usage(self) -> AsyncDeliveryUsageResourceWithRawResponse:
        """
        The Delivery Usage API allows you to get delivery/streaming usage details for each asset and across all assets. Delivery usage details are aggregated every hour at the top of the hour and can be requested for a specified time window within the last 90 days starting at 12 hours prior to when the request is made.

        Assets are ordered by delivery usage starting with the one with the highest usage. Only assets with delivery usage greater than 0 seconds are returned in the response.
        """
        return AsyncDeliveryUsageResourceWithRawResponse(self._video.delivery_usage)

    @cached_property
    def live_streams(self) -> AsyncLiveStreamsResourceWithRawResponse:
        """A Live Stream represents a unique live stream of video being pushed to Mux.

        It includes configuration details (a Stream Key) for live broadcasting software/hardware and a Playback ID for playing the stream anywhere. Currently, RTMP is the only supported method of ingesting video. Use rtmp://global-live.mux.com:5222/app with the Live Stream's Stream Key for getting the video into Mux, and use https://stream.mux.com with the Live Stream's Playback ID for playback.

        A Live Stream can be used once for a specific event, or re-used forever. If you're building an application like Facebook Live or Twitch, you could create one Live Stream per user. This allows them to configure their broadcasting software once, and the Live Stream Playback ID will always show their latest stream.

        Each RTMP session creates a new video asset automatically. You can set up a webhook to be notified each time a broadcast (or Live Stream RTMP session) begins or ends with the video.live_stream.active and video.live_stream.idle events respectively. Assets that are created from a Live Stream have the same behavior as other Assets you create.

        Learn more about [how to go live in our guides](https://docs.mux.com/guides/start-live-streaming).
        """
        return AsyncLiveStreamsResourceWithRawResponse(self._video.live_streams)

    @cached_property
    def playback_ids(self) -> AsyncPlaybackIdsResourceWithRawResponse:
        """
        Operations related to the manipulation of playback IDs, through which users are able to stream videos and live streams from Mux.
        """
        return AsyncPlaybackIdsResourceWithRawResponse(self._video.playback_ids)

    @cached_property
    def playback_restrictions(self) -> AsyncPlaybackRestrictionsResourceWithRawResponse:
        """Playback Restrictions allows you to set additional rules for playing videos.

        You can set the domains/hostnames allowed to play your videos. For instance, viewers can play videos embedded on the `https://example.com` website when you set the Playback Restrictions with `example.com` as an allowed domain. Any Video requests from other websites are denied. Additionally, you can set rules for what user agents to allow. Please see [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation) for more details on this feature.
        """
        return AsyncPlaybackRestrictionsResourceWithRawResponse(self._video.playback_restrictions)

    @cached_property
    def transcription_vocabularies(self) -> AsyncTranscriptionVocabulariesResourceWithRawResponse:
        """
        Transcription Vocabularies allows you to provide collections of phrases like proper nouns, technical jargon, and uncommon words as part of captioning workflows. When using Auto-Generated Captions, Transcription Vocabularies increase the likelihood of correct speech recognition for these words and phrases.
        """
        return AsyncTranscriptionVocabulariesResourceWithRawResponse(self._video.transcription_vocabularies)

    @cached_property
    def uploads(self) -> AsyncUploadsResourceWithRawResponse:
        """
        Direct upload allows you to push assets directly to Mux storage instead of needing to go through your own first. When you create a new direct upload, we'll give you back a signed URL for a Google Cloud Storage bucket. Their storage API is S3 compatible, so whatever tool you use to upload to either GCS or S3 should work, just remember you're probably uploading large video files and should [take advantage of things like resumable or multipart uploads](https://cloud.google.com/storage/docs/json_api/v1/how-tos/resumable-upload).

        Particularly for customers that deal with a lot of user-generated content, it's common to expect quite a few abandoned uploads. To keep those abandoned uploads from cluttering up your asset lists, we don't create an asset for you until the upload is complete. Once that asset is created, you can expect all of the normal asset-related webhooks.
        """
        return AsyncUploadsResourceWithRawResponse(self._video.uploads)

    @cached_property
    def drm_configurations(self) -> AsyncDRMConfigurationsResourceWithRawResponse:
        """
        DRM Configurations allow you to adjust the security level of content delivered through Mux Video's Digital Rights Management (DRM) feature.
        """
        return AsyncDRMConfigurationsResourceWithRawResponse(self._video.drm_configurations)

    @cached_property
    def playback(self) -> AsyncPlaybackResourceWithRawResponse:
        return AsyncPlaybackResourceWithRawResponse(self._video.playback)


class VideoResourceWithStreamingResponse:
    def __init__(self, video: VideoResource) -> None:
        self._video = video

    @cached_property
    def assets(self) -> AssetsResourceWithStreamingResponse:
        """
        An asset refers to a piece of media content that is stored or is being live streamed through the Mux system. An asset always has a duration and one or more tracks (audio, video, and text data).

        The media content of an asset cannot be updated once created, however an asset can be used to create another asset, and can be modified within that process.
        """
        return AssetsResourceWithStreamingResponse(self._video.assets)

    @cached_property
    def delivery_usage(self) -> DeliveryUsageResourceWithStreamingResponse:
        """
        The Delivery Usage API allows you to get delivery/streaming usage details for each asset and across all assets. Delivery usage details are aggregated every hour at the top of the hour and can be requested for a specified time window within the last 90 days starting at 12 hours prior to when the request is made.

        Assets are ordered by delivery usage starting with the one with the highest usage. Only assets with delivery usage greater than 0 seconds are returned in the response.
        """
        return DeliveryUsageResourceWithStreamingResponse(self._video.delivery_usage)

    @cached_property
    def live_streams(self) -> LiveStreamsResourceWithStreamingResponse:
        """A Live Stream represents a unique live stream of video being pushed to Mux.

        It includes configuration details (a Stream Key) for live broadcasting software/hardware and a Playback ID for playing the stream anywhere. Currently, RTMP is the only supported method of ingesting video. Use rtmp://global-live.mux.com:5222/app with the Live Stream's Stream Key for getting the video into Mux, and use https://stream.mux.com with the Live Stream's Playback ID for playback.

        A Live Stream can be used once for a specific event, or re-used forever. If you're building an application like Facebook Live or Twitch, you could create one Live Stream per user. This allows them to configure their broadcasting software once, and the Live Stream Playback ID will always show their latest stream.

        Each RTMP session creates a new video asset automatically. You can set up a webhook to be notified each time a broadcast (or Live Stream RTMP session) begins or ends with the video.live_stream.active and video.live_stream.idle events respectively. Assets that are created from a Live Stream have the same behavior as other Assets you create.

        Learn more about [how to go live in our guides](https://docs.mux.com/guides/start-live-streaming).
        """
        return LiveStreamsResourceWithStreamingResponse(self._video.live_streams)

    @cached_property
    def playback_ids(self) -> PlaybackIdsResourceWithStreamingResponse:
        """
        Operations related to the manipulation of playback IDs, through which users are able to stream videos and live streams from Mux.
        """
        return PlaybackIdsResourceWithStreamingResponse(self._video.playback_ids)

    @cached_property
    def playback_restrictions(self) -> PlaybackRestrictionsResourceWithStreamingResponse:
        """Playback Restrictions allows you to set additional rules for playing videos.

        You can set the domains/hostnames allowed to play your videos. For instance, viewers can play videos embedded on the `https://example.com` website when you set the Playback Restrictions with `example.com` as an allowed domain. Any Video requests from other websites are denied. Additionally, you can set rules for what user agents to allow. Please see [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation) for more details on this feature.
        """
        return PlaybackRestrictionsResourceWithStreamingResponse(self._video.playback_restrictions)

    @cached_property
    def transcription_vocabularies(self) -> TranscriptionVocabulariesResourceWithStreamingResponse:
        """
        Transcription Vocabularies allows you to provide collections of phrases like proper nouns, technical jargon, and uncommon words as part of captioning workflows. When using Auto-Generated Captions, Transcription Vocabularies increase the likelihood of correct speech recognition for these words and phrases.
        """
        return TranscriptionVocabulariesResourceWithStreamingResponse(self._video.transcription_vocabularies)

    @cached_property
    def uploads(self) -> UploadsResourceWithStreamingResponse:
        """
        Direct upload allows you to push assets directly to Mux storage instead of needing to go through your own first. When you create a new direct upload, we'll give you back a signed URL for a Google Cloud Storage bucket. Their storage API is S3 compatible, so whatever tool you use to upload to either GCS or S3 should work, just remember you're probably uploading large video files and should [take advantage of things like resumable or multipart uploads](https://cloud.google.com/storage/docs/json_api/v1/how-tos/resumable-upload).

        Particularly for customers that deal with a lot of user-generated content, it's common to expect quite a few abandoned uploads. To keep those abandoned uploads from cluttering up your asset lists, we don't create an asset for you until the upload is complete. Once that asset is created, you can expect all of the normal asset-related webhooks.
        """
        return UploadsResourceWithStreamingResponse(self._video.uploads)

    @cached_property
    def drm_configurations(self) -> DRMConfigurationsResourceWithStreamingResponse:
        """
        DRM Configurations allow you to adjust the security level of content delivered through Mux Video's Digital Rights Management (DRM) feature.
        """
        return DRMConfigurationsResourceWithStreamingResponse(self._video.drm_configurations)

    @cached_property
    def playback(self) -> PlaybackResourceWithStreamingResponse:
        return PlaybackResourceWithStreamingResponse(self._video.playback)


class AsyncVideoResourceWithStreamingResponse:
    def __init__(self, video: AsyncVideoResource) -> None:
        self._video = video

    @cached_property
    def assets(self) -> AsyncAssetsResourceWithStreamingResponse:
        """
        An asset refers to a piece of media content that is stored or is being live streamed through the Mux system. An asset always has a duration and one or more tracks (audio, video, and text data).

        The media content of an asset cannot be updated once created, however an asset can be used to create another asset, and can be modified within that process.
        """
        return AsyncAssetsResourceWithStreamingResponse(self._video.assets)

    @cached_property
    def delivery_usage(self) -> AsyncDeliveryUsageResourceWithStreamingResponse:
        """
        The Delivery Usage API allows you to get delivery/streaming usage details for each asset and across all assets. Delivery usage details are aggregated every hour at the top of the hour and can be requested for a specified time window within the last 90 days starting at 12 hours prior to when the request is made.

        Assets are ordered by delivery usage starting with the one with the highest usage. Only assets with delivery usage greater than 0 seconds are returned in the response.
        """
        return AsyncDeliveryUsageResourceWithStreamingResponse(self._video.delivery_usage)

    @cached_property
    def live_streams(self) -> AsyncLiveStreamsResourceWithStreamingResponse:
        """A Live Stream represents a unique live stream of video being pushed to Mux.

        It includes configuration details (a Stream Key) for live broadcasting software/hardware and a Playback ID for playing the stream anywhere. Currently, RTMP is the only supported method of ingesting video. Use rtmp://global-live.mux.com:5222/app with the Live Stream's Stream Key for getting the video into Mux, and use https://stream.mux.com with the Live Stream's Playback ID for playback.

        A Live Stream can be used once for a specific event, or re-used forever. If you're building an application like Facebook Live or Twitch, you could create one Live Stream per user. This allows them to configure their broadcasting software once, and the Live Stream Playback ID will always show their latest stream.

        Each RTMP session creates a new video asset automatically. You can set up a webhook to be notified each time a broadcast (or Live Stream RTMP session) begins or ends with the video.live_stream.active and video.live_stream.idle events respectively. Assets that are created from a Live Stream have the same behavior as other Assets you create.

        Learn more about [how to go live in our guides](https://docs.mux.com/guides/start-live-streaming).
        """
        return AsyncLiveStreamsResourceWithStreamingResponse(self._video.live_streams)

    @cached_property
    def playback_ids(self) -> AsyncPlaybackIdsResourceWithStreamingResponse:
        """
        Operations related to the manipulation of playback IDs, through which users are able to stream videos and live streams from Mux.
        """
        return AsyncPlaybackIdsResourceWithStreamingResponse(self._video.playback_ids)

    @cached_property
    def playback_restrictions(self) -> AsyncPlaybackRestrictionsResourceWithStreamingResponse:
        """Playback Restrictions allows you to set additional rules for playing videos.

        You can set the domains/hostnames allowed to play your videos. For instance, viewers can play videos embedded on the `https://example.com` website when you set the Playback Restrictions with `example.com` as an allowed domain. Any Video requests from other websites are denied. Additionally, you can set rules for what user agents to allow. Please see [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation) for more details on this feature.
        """
        return AsyncPlaybackRestrictionsResourceWithStreamingResponse(self._video.playback_restrictions)

    @cached_property
    def transcription_vocabularies(self) -> AsyncTranscriptionVocabulariesResourceWithStreamingResponse:
        """
        Transcription Vocabularies allows you to provide collections of phrases like proper nouns, technical jargon, and uncommon words as part of captioning workflows. When using Auto-Generated Captions, Transcription Vocabularies increase the likelihood of correct speech recognition for these words and phrases.
        """
        return AsyncTranscriptionVocabulariesResourceWithStreamingResponse(self._video.transcription_vocabularies)

    @cached_property
    def uploads(self) -> AsyncUploadsResourceWithStreamingResponse:
        """
        Direct upload allows you to push assets directly to Mux storage instead of needing to go through your own first. When you create a new direct upload, we'll give you back a signed URL for a Google Cloud Storage bucket. Their storage API is S3 compatible, so whatever tool you use to upload to either GCS or S3 should work, just remember you're probably uploading large video files and should [take advantage of things like resumable or multipart uploads](https://cloud.google.com/storage/docs/json_api/v1/how-tos/resumable-upload).

        Particularly for customers that deal with a lot of user-generated content, it's common to expect quite a few abandoned uploads. To keep those abandoned uploads from cluttering up your asset lists, we don't create an asset for you until the upload is complete. Once that asset is created, you can expect all of the normal asset-related webhooks.
        """
        return AsyncUploadsResourceWithStreamingResponse(self._video.uploads)

    @cached_property
    def drm_configurations(self) -> AsyncDRMConfigurationsResourceWithStreamingResponse:
        """
        DRM Configurations allow you to adjust the security level of content delivered through Mux Video's Digital Rights Management (DRM) feature.
        """
        return AsyncDRMConfigurationsResourceWithStreamingResponse(self._video.drm_configurations)

    @cached_property
    def playback(self) -> AsyncPlaybackResourceWithStreamingResponse:
        return AsyncPlaybackResourceWithStreamingResponse(self._video.playback)
