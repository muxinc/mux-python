# Video

## Assets

Types:

```python
from mux_python.types.video import (
    Asset,
    AssetGeneratedSubtitleSettings,
    AssetMetadata,
    AssetOptions,
    AssetProgress,
    AssetResponse,
    AssetShots,
    CreateStaticRenditionRequest,
    Directive,
    InputInfo,
    InputSettings,
    StaticRendition,
    Track,
    AssetGenerateSubtitlesResponse,
    AssetRetrieveInputInfoResponse,
)
```

Methods:

- <code title="post /video/v1/assets">client.video.assets.<a href="./assets.py">create</a>(\*\*<a href="../../types/video/asset_create_params.py">params</a>) -> <a href="../../types/video/asset.py">Asset</a></code>
- <code title="get /video/v1/assets/{ASSET_ID}">client.video.assets.<a href="./assets.py">retrieve</a>(asset_id) -> <a href="../../types/video/asset.py">Asset</a></code>
- <code title="patch /video/v1/assets/{ASSET_ID}">client.video.assets.<a href="./assets.py">update</a>(asset_id, \*\*<a href="../../types/video/asset_update_params.py">params</a>) -> <a href="../../types/video/asset.py">Asset</a></code>
- <code title="get /video/v1/assets">client.video.assets.<a href="./assets.py">list</a>(\*\*<a href="../../types/video/asset_list_params.py">params</a>) -> <a href="../../types/video/asset.py">SyncCursorPage[Asset]</a></code>
- <code title="delete /video/v1/assets/{ASSET_ID}">client.video.assets.<a href="./assets.py">delete</a>(asset_id) -> None</code>
- <code title="post /video/v1/assets/{ASSET_ID}/playback-ids">client.video.assets.<a href="./assets.py">create_playback_id</a>(asset_id, \*\*<a href="../../types/video/asset_create_playback_id_params.py">params</a>) -> <a href="../../types/shared/playback_id.py">PlaybackId</a></code>
- <code title="post /video/v1/assets/{ASSET_ID}/static-renditions">client.video.assets.<a href="./assets.py">create_static_rendition</a>(asset_id, \*\*<a href="../../types/video/asset_create_static_rendition_params.py">params</a>) -> <a href="../../types/video/static_rendition.py">StaticRendition</a></code>
- <code title="post /video/v1/assets/{ASSET_ID}/tracks">client.video.assets.<a href="./assets.py">create_track</a>(asset_id, \*\*<a href="../../types/video/asset_create_track_params.py">params</a>) -> <a href="../../types/video/track.py">Track</a></code>
- <code title="delete /video/v1/assets/{ASSET_ID}/playback-ids/{PLAYBACK_ID}">client.video.assets.<a href="./assets.py">delete_playback_id</a>(asset_id, playback_id) -> None</code>
- <code title="delete /video/v1/assets/{ASSET_ID}/shots">client.video.assets.<a href="./assets.py">delete_shots</a>(asset_id) -> None</code>
- <code title="delete /video/v1/assets/{ASSET_ID}/static-renditions/{STATIC_RENDITION_ID}">client.video.assets.<a href="./assets.py">delete_static_rendition</a>(asset_id, static_rendition_id) -> None</code>
- <code title="delete /video/v1/assets/{ASSET_ID}/thumbnail-time">client.video.assets.<a href="./assets.py">delete_thumbnail_time</a>(asset_id) -> None</code>
- <code title="delete /video/v1/assets/{ASSET_ID}/tracks/{TRACK_ID}">client.video.assets.<a href="./assets.py">delete_track</a>(asset_id, track_id) -> None</code>
- <code title="post /video/v1/assets/{ASSET_ID}/shots">client.video.assets.<a href="./assets.py">generate_shots</a>(asset_id) -> <a href="../../types/video/asset_shots.py">AssetShots</a></code>
- <code title="post /video/v1/assets/{ASSET_ID}/tracks/{TRACK_ID}/generate-subtitles">client.video.assets.<a href="./assets.py">generate_subtitles</a>(asset_id, track_id, \*\*<a href="../../types/video/asset_generate_subtitles_params.py">params</a>) -> <a href="../../types/video/asset_generate_subtitles_response.py">AssetGenerateSubtitlesResponse</a></code>
- <code title="get /video/v1/assets/{ASSET_ID}/input-info">client.video.assets.<a href="./assets.py">retrieve_input_info</a>(asset_id) -> <a href="../../types/video/asset_retrieve_input_info_response.py">AssetRetrieveInputInfoResponse</a></code>
- <code title="get /video/v1/assets/{ASSET_ID}/playback-ids/{PLAYBACK_ID}">client.video.assets.<a href="./assets.py">retrieve_playback_id</a>(asset_id, playback_id) -> <a href="../../types/shared/playback_id.py">PlaybackId</a></code>
- <code title="get /video/v1/assets/{ASSET_ID}/shots">client.video.assets.<a href="./assets.py">retrieve_shots</a>(asset_id) -> <a href="../../types/video/asset_shots.py">AssetShots</a></code>
- <code title="put /video/v1/assets/{ASSET_ID}/master-access">client.video.assets.<a href="./assets.py">update_master_access</a>(asset_id, \*\*<a href="../../types/video/asset_update_master_access_params.py">params</a>) -> <a href="../../types/video/asset.py">Asset</a></code>
- <code title="put /video/v1/assets/{ASSET_ID}/mp4-support">client.video.assets.<a href="./assets.py">update_mp4_support</a>(asset_id, \*\*<a href="../../types/video/asset_update_mp4_support_params.py">params</a>) -> <a href="../../types/video/asset.py">Asset</a></code>
- <code title="patch /video/v1/assets/{ASSET_ID}/tracks/{TRACK_ID}">client.video.assets.<a href="./assets.py">update_track</a>(asset_id, track_id, \*\*<a href="../../types/video/asset_update_track_params.py">params</a>) -> <a href="../../types/video/track.py">Track</a></code>

## DeliveryUsage

Types:

```python
from mux_python.types.video import DeliveryReport
```

Methods:

- <code title="get /video/v1/delivery-usage">client.video.delivery_usage.<a href="./delivery_usage.py">list</a>(\*\*<a href="../../types/video/delivery_usage_list_params.py">params</a>) -> <a href="../../types/video/delivery_report.py">SyncPageWithTimeframe[DeliveryReport]</a></code>

## LiveStreams

Types:

```python
from mux_python.types.video import (
    LiveStream,
    LiveStreamEmbeddedSubtitleSettings,
    LiveStreamGeneratedSubtitleSettings,
    LiveStreamMetadata,
    SimulcastTarget,
)
```

Methods:

- <code title="post /video/v1/live-streams">client.video.live_streams.<a href="./live_streams.py">create</a>(\*\*<a href="../../types/video/live_stream_create_params.py">params</a>) -> <a href="../../types/video/live_stream.py">LiveStream</a></code>
- <code title="get /video/v1/live-streams/{LIVE_STREAM_ID}">client.video.live_streams.<a href="./live_streams.py">retrieve</a>(live_stream_id) -> <a href="../../types/video/live_stream.py">LiveStream</a></code>
- <code title="patch /video/v1/live-streams/{LIVE_STREAM_ID}">client.video.live_streams.<a href="./live_streams.py">update</a>(live_stream_id, \*\*<a href="../../types/video/live_stream_update_params.py">params</a>) -> <a href="../../types/video/live_stream.py">LiveStream</a></code>
- <code title="get /video/v1/live-streams">client.video.live_streams.<a href="./live_streams.py">list</a>(\*\*<a href="../../types/video/live_stream_list_params.py">params</a>) -> <a href="../../types/video/live_stream.py">SyncBasePage[LiveStream]</a></code>
- <code title="delete /video/v1/live-streams/{LIVE_STREAM_ID}">client.video.live_streams.<a href="./live_streams.py">delete</a>(live_stream_id) -> None</code>
- <code title="put /video/v1/live-streams/{LIVE_STREAM_ID}/complete">client.video.live_streams.<a href="./live_streams.py">complete</a>(live_stream_id) -> None</code>
- <code title="post /video/v1/live-streams/{LIVE_STREAM_ID}/playback-ids">client.video.live_streams.<a href="./live_streams.py">create_playback_id</a>(live_stream_id, \*\*<a href="../../types/video/live_stream_create_playback_id_params.py">params</a>) -> <a href="../../types/shared/playback_id.py">PlaybackId</a></code>
- <code title="post /video/v1/live-streams/{LIVE_STREAM_ID}/simulcast-targets">client.video.live_streams.<a href="./live_streams.py">create_simulcast_target</a>(live_stream_id, \*\*<a href="../../types/video/live_stream_create_simulcast_target_params.py">params</a>) -> <a href="../../types/video/simulcast_target.py">SimulcastTarget</a></code>
- <code title="delete /video/v1/live-streams/{LIVE_STREAM_ID}/new-asset-settings/static-renditions">client.video.live_streams.<a href="./live_streams.py">delete_new_asset_settings_static_renditions</a>(live_stream_id) -> None</code>
- <code title="delete /video/v1/live-streams/{LIVE_STREAM_ID}/playback-ids/{PLAYBACK_ID}">client.video.live_streams.<a href="./live_streams.py">delete_playback_id</a>(live_stream_id, playback_id) -> None</code>
- <code title="delete /video/v1/live-streams/{LIVE_STREAM_ID}/simulcast-targets/{SIMULCAST_TARGET_ID}">client.video.live_streams.<a href="./live_streams.py">delete_simulcast_target</a>(live_stream_id, simulcast_target_id) -> None</code>
- <code title="put /video/v1/live-streams/{LIVE_STREAM_ID}/disable">client.video.live_streams.<a href="./live_streams.py">disable</a>(live_stream_id) -> None</code>
- <code title="put /video/v1/live-streams/{LIVE_STREAM_ID}/enable">client.video.live_streams.<a href="./live_streams.py">enable</a>(live_stream_id) -> None</code>
- <code title="post /video/v1/live-streams/{LIVE_STREAM_ID}/reset-stream-key">client.video.live_streams.<a href="./live_streams.py">reset_stream_key</a>(live_stream_id) -> <a href="../../types/video/live_stream.py">LiveStream</a></code>
- <code title="get /video/v1/live-streams/{LIVE_STREAM_ID}/playback-ids/{PLAYBACK_ID}">client.video.live_streams.<a href="./live_streams.py">retrieve_playback_id</a>(live_stream_id, playback_id) -> <a href="../../types/shared/playback_id.py">PlaybackId</a></code>
- <code title="get /video/v1/live-streams/{LIVE_STREAM_ID}/simulcast-targets/{SIMULCAST_TARGET_ID}">client.video.live_streams.<a href="./live_streams.py">retrieve_simulcast_target</a>(live_stream_id, simulcast_target_id) -> <a href="../../types/video/simulcast_target.py">SimulcastTarget</a></code>
- <code title="put /video/v1/live-streams/{LIVE_STREAM_ID}/embedded-subtitles">client.video.live_streams.<a href="./live_streams.py">update_embedded_subtitles</a>(live_stream_id, \*\*<a href="../../types/video/live_stream_update_embedded_subtitles_params.py">params</a>) -> <a href="../../types/video/live_stream.py">LiveStream</a></code>
- <code title="put /video/v1/live-streams/{LIVE_STREAM_ID}/generated-subtitles">client.video.live_streams.<a href="./live_streams.py">update_generated_subtitles</a>(live_stream_id, \*\*<a href="../../types/video/live_stream_update_generated_subtitles_params.py">params</a>) -> <a href="../../types/video/live_stream.py">LiveStream</a></code>
- <code title="put /video/v1/live-streams/{LIVE_STREAM_ID}/new-asset-settings/static-renditions">client.video.live_streams.<a href="./live_streams.py">update_new_asset_settings_static_renditions</a>(live_stream_id, \*\*<a href="../../types/video/live_stream_update_new_asset_settings_static_renditions_params.py">params</a>) -> <a href="../../types/video/live_stream.py">LiveStream</a></code>

## PlaybackIds

Types:

```python
from mux_python.types.video import PlaybackIdsRetrieveResponse
```

Methods:

- <code title="get /video/v1/playback-ids/{PLAYBACK_ID}">client.video.playback_ids.<a href="./playback_ids.py">retrieve</a>(playback_id) -> <a href="../../types/video/playback_ids_retrieve_response.py">PlaybackIdsRetrieveResponse</a></code>

## PlaybackRestrictions

Types:

```python
from mux_python.types.video import (
    PlaybackRestriction,
    PlaybackRestrictionResponse,
    ReferrerDomainRestrictionSettings,
    UserAgentRestrictionSettings,
)
```

Methods:

- <code title="post /video/v1/playback-restrictions">client.video.playback_restrictions.<a href="./playback_restrictions.py">create</a>(\*\*<a href="../../types/video/playback_restriction_create_params.py">params</a>) -> <a href="../../types/video/playback_restriction.py">PlaybackRestriction</a></code>
- <code title="get /video/v1/playback-restrictions/{PLAYBACK_RESTRICTION_ID}">client.video.playback_restrictions.<a href="./playback_restrictions.py">retrieve</a>(playback_restriction_id) -> <a href="../../types/video/playback_restriction.py">PlaybackRestriction</a></code>
- <code title="get /video/v1/playback-restrictions">client.video.playback_restrictions.<a href="./playback_restrictions.py">list</a>(\*\*<a href="../../types/video/playback_restriction_list_params.py">params</a>) -> <a href="../../types/video/playback_restriction.py">SyncBasePage[PlaybackRestriction]</a></code>
- <code title="delete /video/v1/playback-restrictions/{PLAYBACK_RESTRICTION_ID}">client.video.playback_restrictions.<a href="./playback_restrictions.py">delete</a>(playback_restriction_id) -> None</code>
- <code title="put /video/v1/playback-restrictions/{PLAYBACK_RESTRICTION_ID}/referrer">client.video.playback_restrictions.<a href="./playback_restrictions.py">update_referrer</a>(playback_restriction_id, \*\*<a href="../../types/video/playback_restriction_update_referrer_params.py">params</a>) -> <a href="../../types/video/playback_restriction.py">PlaybackRestriction</a></code>
- <code title="put /video/v1/playback-restrictions/{PLAYBACK_RESTRICTION_ID}/user_agent">client.video.playback_restrictions.<a href="./playback_restrictions.py">update_user_agent</a>(playback_restriction_id, \*\*<a href="../../types/video/playback_restriction_update_user_agent_params.py">params</a>) -> <a href="../../types/video/playback_restriction.py">PlaybackRestriction</a></code>

## TranscriptionVocabularies

Types:

```python
from mux_python.types.video import TranscriptionVocabulary, TranscriptionVocabularyResponse
```

Methods:

- <code title="post /video/v1/transcription-vocabularies">client.video.transcription_vocabularies.<a href="./transcription_vocabularies.py">create</a>(\*\*<a href="../../types/video/transcription_vocabulary_create_params.py">params</a>) -> <a href="../../types/video/transcription_vocabulary.py">TranscriptionVocabulary</a></code>
- <code title="get /video/v1/transcription-vocabularies/{TRANSCRIPTION_VOCABULARY_ID}">client.video.transcription_vocabularies.<a href="./transcription_vocabularies.py">retrieve</a>(transcription_vocabulary_id) -> <a href="../../types/video/transcription_vocabulary.py">TranscriptionVocabulary</a></code>
- <code title="put /video/v1/transcription-vocabularies/{TRANSCRIPTION_VOCABULARY_ID}">client.video.transcription_vocabularies.<a href="./transcription_vocabularies.py">update</a>(transcription_vocabulary_id, \*\*<a href="../../types/video/transcription_vocabulary_update_params.py">params</a>) -> <a href="../../types/video/transcription_vocabulary.py">TranscriptionVocabulary</a></code>
- <code title="get /video/v1/transcription-vocabularies">client.video.transcription_vocabularies.<a href="./transcription_vocabularies.py">list</a>(\*\*<a href="../../types/video/transcription_vocabulary_list_params.py">params</a>) -> <a href="../../types/video/transcription_vocabulary.py">SyncBasePage[TranscriptionVocabulary]</a></code>
- <code title="delete /video/v1/transcription-vocabularies/{TRANSCRIPTION_VOCABULARY_ID}">client.video.transcription_vocabularies.<a href="./transcription_vocabularies.py">delete</a>(transcription_vocabulary_id) -> None</code>

## Uploads

Types:

```python
from mux_python.types.video import Upload, UploadResponse
```

Methods:

- <code title="post /video/v1/uploads">client.video.uploads.<a href="./uploads.py">create</a>(\*\*<a href="../../types/video/upload_create_params.py">params</a>) -> <a href="../../types/video/upload.py">Upload</a></code>
- <code title="get /video/v1/uploads/{UPLOAD_ID}">client.video.uploads.<a href="./uploads.py">retrieve</a>(upload_id) -> <a href="../../types/video/upload.py">Upload</a></code>
- <code title="get /video/v1/uploads">client.video.uploads.<a href="./uploads.py">list</a>(\*\*<a href="../../types/video/upload_list_params.py">params</a>) -> <a href="../../types/video/upload.py">SyncBasePage[Upload]</a></code>
- <code title="put /video/v1/uploads/{UPLOAD_ID}/cancel">client.video.uploads.<a href="./uploads.py">cancel</a>(upload_id) -> <a href="../../types/video/upload.py">Upload</a></code>

## DRMConfigurations

Types:

```python
from mux_python.types.video import DRMConfiguration
```

Methods:

- <code title="get /video/v1/drm-configurations/{DRM_CONFIGURATION_ID}">client.video.drm_configurations.<a href="./drm_configurations.py">retrieve</a>(drm_configuration_id) -> <a href="../../types/video/drm_configuration.py">DRMConfiguration</a></code>
- <code title="get /video/v1/drm-configurations">client.video.drm_configurations.<a href="./drm_configurations.py">list</a>(\*\*<a href="../../types/video/drm_configuration_list_params.py">params</a>) -> <a href="../../types/video/drm_configuration.py">SyncBasePage[DRMConfiguration]</a></code>

## Playback

Types:

```python
from mux_python.types.video import (
    HlsChapter,
    HlsChapterImage,
    HlsChapterMetadata,
    HlsChapterTitle,
    StoryboardMetadata,
    StoryboardTile,
    PlaybackChaptersResponse,
    PlaybackStoryboardVttResponse,
    PlaybackTrackResponse,
    PlaybackTranscriptResponse,
)
```

Methods:

- <code title="get /{PLAYBACK_ID}/animated.{EXTENSION}">client.video.playback.<a href="./playback.py">animated</a>(playback_id, extension, \*\*<a href="../../types/video/playback_animated_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /{PLAYBACK_ID}/chapters/{TRACK_ID}.json">client.video.playback.<a href="./playback.py">chapters</a>(playback_id, track_id, \*\*<a href="../../types/video/playback_chapters_params.py">params</a>) -> <a href="../../types/video/playback_chapters_response.py">PlaybackChaptersResponse</a></code>
- <code title="get /{PLAYBACK_ID}.m3u8">client.video.playback.<a href="./playback.py">hls</a>(playback_id, \*\*<a href="../../types/video/playback_hls_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /{PLAYBACK_ID}/{FILENAME}">client.video.playback.<a href="./playback.py">static_rendition</a>(playback_id, filename, \*\*<a href="../../types/video/playback_static_rendition_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /{PLAYBACK_ID}/storyboard.{EXTENSION}">client.video.playback.<a href="./playback.py">storyboard</a>(playback_id, extension, \*\*<a href="../../types/video/playback_storyboard_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /{PLAYBACK_ID}/storyboard.json">client.video.playback.<a href="./playback.py">storyboard_meta</a>(playback_id, \*\*<a href="../../types/video/playback_storyboard_meta_params.py">params</a>) -> <a href="../../types/video/storyboard_metadata.py">StoryboardMetadata</a></code>
- <code title="get /{PLAYBACK_ID}/storyboard.vtt">client.video.playback.<a href="./playback.py">storyboard_vtt</a>(playback_id, \*\*<a href="../../types/video/playback_storyboard_vtt_params.py">params</a>) -> str</code>
- <code title="get /{PLAYBACK_ID}/thumbnail.{EXTENSION}">client.video.playback.<a href="./playback.py">thumbnail</a>(playback_id, extension, \*\*<a href="../../types/video/playback_thumbnail_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /{PLAYBACK_ID}/text/{TRACK_ID}.vtt">client.video.playback.<a href="./playback.py">track</a>(playback_id, track_id, \*\*<a href="../../types/video/playback_track_params.py">params</a>) -> str</code>
- <code title="get /{PLAYBACK_ID}/text/{TRACK_ID}.txt">client.video.playback.<a href="./playback.py">transcript</a>(playback_id, track_id, \*\*<a href="../../types/video/playback_transcript_params.py">params</a>) -> str</code>
