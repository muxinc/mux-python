# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import Annotated, TypeAlias

from ..._utils import PropertyInfo
from .video_asset_ready_webhook_event import VideoAssetReadyWebhookEvent
from .video_asset_created_webhook_event import VideoAssetCreatedWebhookEvent
from .video_asset_deleted_webhook_event import VideoAssetDeletedWebhookEvent
from .video_asset_errored_webhook_event import VideoAssetErroredWebhookEvent
from .video_asset_updated_webhook_event import VideoAssetUpdatedWebhookEvent
from .video_asset_warning_webhook_event import VideoAssetWarningWebhookEvent
from .video_upload_created_webhook_event import VideoUploadCreatedWebhookEvent
from .video_upload_errored_webhook_event import VideoUploadErroredWebhookEvent
from .video_live_stream_idle_webhook_event import VideoLiveStreamIdleWebhookEvent
from .video_upload_cancelled_webhook_event import VideoUploadCancelledWebhookEvent
from .video_asset_shots_ready_webhook_event import VideoAssetShotsReadyWebhookEvent
from .video_asset_track_ready_webhook_event import VideoAssetTrackReadyWebhookEvent
from .video_asset_master_ready_webhook_event import VideoAssetMasterReadyWebhookEvent
from .video_live_stream_active_webhook_event import VideoLiveStreamActiveWebhookEvent
from .video_asset_shots_created_webhook_event import VideoAssetShotsCreatedWebhookEvent
from .video_asset_shots_deleted_webhook_event import VideoAssetShotsDeletedWebhookEvent
from .video_asset_shots_errored_webhook_event import VideoAssetShotsErroredWebhookEvent
from .video_asset_shots_skipped_webhook_event import VideoAssetShotsSkippedWebhookEvent
from .video_asset_track_created_webhook_event import VideoAssetTrackCreatedWebhookEvent
from .video_asset_track_deleted_webhook_event import VideoAssetTrackDeletedWebhookEvent
from .video_asset_track_errored_webhook_event import VideoAssetTrackErroredWebhookEvent
from .video_asset_track_skipped_webhook_event import VideoAssetTrackSkippedWebhookEvent
from .video_live_stream_created_webhook_event import VideoLiveStreamCreatedWebhookEvent
from .video_live_stream_deleted_webhook_event import VideoLiveStreamDeletedWebhookEvent
from .video_live_stream_enabled_webhook_event import VideoLiveStreamEnabledWebhookEvent
from .video_live_stream_updated_webhook_event import VideoLiveStreamUpdatedWebhookEvent
from .video_live_stream_warning_webhook_event import VideoLiveStreamWarningWebhookEvent
from .video_asset_master_deleted_webhook_event import VideoAssetMasterDeletedWebhookEvent
from .video_asset_master_errored_webhook_event import VideoAssetMasterErroredWebhookEvent
from .video_live_stream_disabled_webhook_event import VideoLiveStreamDisabledWebhookEvent
from .video_upload_asset_created_webhook_event import VideoUploadAssetCreatedWebhookEvent
from .video_delivery_high_traffic_webhook_event import VideoDeliveryHighTrafficWebhookEvent
from .video_live_stream_connected_webhook_event import VideoLiveStreamConnectedWebhookEvent
from .video_live_stream_recording_webhook_event import VideoLiveStreamRecordingWebhookEvent
from .video_asset_master_preparing_webhook_event import VideoAssetMasterPreparingWebhookEvent
from .robots_v1_job_moderate_errored_webhook_event import RobotsV1JobModerateErroredWebhookEvent
from .robots_v1_job_moderate_pending_webhook_event import RobotsV1JobModeratePendingWebhookEvent
from .video_live_stream_disconnected_webhook_event import VideoLiveStreamDisconnectedWebhookEvent
from .robots_v1_directive_run_created_webhook_event import RobotsV1DirectiveRunCreatedWebhookEvent
from .robots_v1_directive_run_errored_webhook_event import RobotsV1DirectiveRunErroredWebhookEvent
from .robots_v1_directive_run_partial_webhook_event import RobotsV1DirectiveRunPartialWebhookEvent
from .robots_v1_job_summarize_errored_webhook_event import RobotsV1JobSummarizeErroredWebhookEvent
from .robots_v1_job_summarize_pending_webhook_event import RobotsV1JobSummarizePendingWebhookEvent
from .robots_v1_job_moderate_cancelled_webhook_event import RobotsV1JobModerateCancelledWebhookEvent
from .robots_v1_job_moderate_completed_webhook_event import RobotsV1JobModerateCompletedWebhookEvent
from .robots_v1_directive_run_completed_webhook_event import RobotsV1DirectiveRunCompletedWebhookEvent
from .robots_v1_job_moderate_processing_webhook_event import RobotsV1JobModerateProcessingWebhookEvent
from .robots_v1_job_summarize_cancelled_webhook_event import RobotsV1JobSummarizeCancelledWebhookEvent
from .robots_v1_job_summarize_completed_webhook_event import RobotsV1JobSummarizeCompletedWebhookEvent
from .video_asset_live_stream_completed_webhook_event import VideoAssetLiveStreamCompletedWebhookEvent
from .robots_v1_job_summarize_processing_webhook_event import RobotsV1JobSummarizeProcessingWebhookEvent
from .video_asset_static_rendition_ready_webhook_event import VideoAssetStaticRenditionReadyWebhookEvent
from .robots_v1_job_ask_questions_errored_webhook_event import RobotsV1JobAskQuestionsErroredWebhookEvent
from .robots_v1_job_ask_questions_pending_webhook_event import RobotsV1JobAskQuestionsPendingWebhookEvent
from .robots_v1_job_edit_captions_errored_webhook_event import RobotsV1JobEditCaptionsErroredWebhookEvent
from .robots_v1_job_edit_captions_pending_webhook_event import RobotsV1JobEditCaptionsPendingWebhookEvent
from .video_asset_static_renditions_ready_webhook_event import VideoAssetStaticRenditionsReadyWebhookEvent
from .video_asset_static_rendition_created_webhook_event import VideoAssetStaticRenditionCreatedWebhookEvent
from .video_asset_static_rendition_deleted_webhook_event import VideoAssetStaticRenditionDeletedWebhookEvent
from .video_asset_static_rendition_errored_webhook_event import VideoAssetStaticRenditionErroredWebhookEvent
from .video_asset_static_rendition_skipped_webhook_event import VideoAssetStaticRenditionSkippedWebhookEvent
from .robots_v1_job_ask_questions_cancelled_webhook_event import RobotsV1JobAskQuestionsCancelledWebhookEvent
from .robots_v1_job_ask_questions_completed_webhook_event import RobotsV1JobAskQuestionsCompletedWebhookEvent
from .robots_v1_job_edit_captions_cancelled_webhook_event import RobotsV1JobEditCaptionsCancelledWebhookEvent
from .robots_v1_job_edit_captions_completed_webhook_event import RobotsV1JobEditCaptionsCompletedWebhookEvent
from .robots_v1_job_translate_audio_errored_webhook_event import RobotsV1JobTranslateAudioErroredWebhookEvent
from .robots_v1_job_translate_audio_pending_webhook_event import RobotsV1JobTranslateAudioPendingWebhookEvent
from .video_asset_static_renditions_deleted_webhook_event import VideoAssetStaticRenditionsDeletedWebhookEvent
from .video_asset_static_renditions_errored_webhook_event import VideoAssetStaticRenditionsErroredWebhookEvent
from .robots_v1_job_ask_questions_processing_webhook_event import RobotsV1JobAskQuestionsProcessingWebhookEvent
from .robots_v1_job_edit_captions_processing_webhook_event import RobotsV1JobEditCaptionsProcessingWebhookEvent
from .robots_v1_job_find_key_moments_errored_webhook_event import RobotsV1JobFindKeyMomentsErroredWebhookEvent
from .robots_v1_job_find_key_moments_pending_webhook_event import RobotsV1JobFindKeyMomentsPendingWebhookEvent
from .robots_v1_job_analyze_structure_errored_webhook_event import RobotsV1JobAnalyzeStructureErroredWebhookEvent
from .robots_v1_job_analyze_structure_pending_webhook_event import RobotsV1JobAnalyzeStructurePendingWebhookEvent
from .robots_v1_job_generate_chapters_errored_webhook_event import RobotsV1JobGenerateChaptersErroredWebhookEvent
from .robots_v1_job_generate_chapters_pending_webhook_event import RobotsV1JobGenerateChaptersPendingWebhookEvent
from .robots_v1_job_translate_audio_cancelled_webhook_event import RobotsV1JobTranslateAudioCancelledWebhookEvent
from .robots_v1_job_translate_audio_completed_webhook_event import RobotsV1JobTranslateAudioCompletedWebhookEvent
from .video_asset_non_standard_input_detected_webhook_event import VideoAssetNonStandardInputDetectedWebhookEvent
from .video_asset_static_renditions_preparing_webhook_event import VideoAssetStaticRenditionsPreparingWebhookEvent
from .video_live_stream_simulcast_target_idle_webhook_event import VideoLiveStreamSimulcastTargetIdleWebhookEvent
from .robots_v1_job_find_key_moments_cancelled_webhook_event import RobotsV1JobFindKeyMomentsCancelledWebhookEvent
from .robots_v1_job_find_key_moments_completed_webhook_event import RobotsV1JobFindKeyMomentsCompletedWebhookEvent
from .robots_v1_job_translate_audio_processing_webhook_event import RobotsV1JobTranslateAudioProcessingWebhookEvent
from .robots_v1_job_translate_captions_errored_webhook_event import RobotsV1JobTranslateCaptionsErroredWebhookEvent
from .robots_v1_job_translate_captions_pending_webhook_event import RobotsV1JobTranslateCaptionsPendingWebhookEvent
from .robots_v1_job_analyze_structure_cancelled_webhook_event import RobotsV1JobAnalyzeStructureCancelledWebhookEvent
from .robots_v1_job_analyze_structure_completed_webhook_event import RobotsV1JobAnalyzeStructureCompletedWebhookEvent
from .robots_v1_job_find_key_moments_processing_webhook_event import RobotsV1JobFindKeyMomentsProcessingWebhookEvent
from .robots_v1_job_generate_chapters_cancelled_webhook_event import RobotsV1JobGenerateChaptersCancelledWebhookEvent
from .robots_v1_job_generate_chapters_completed_webhook_event import RobotsV1JobGenerateChaptersCompletedWebhookEvent
from .robots_v1_job_analyze_structure_processing_webhook_event import RobotsV1JobAnalyzeStructureProcessingWebhookEvent
from .robots_v1_job_find_best_thumbnails_errored_webhook_event import RobotsV1JobFindBestThumbnailsErroredWebhookEvent
from .robots_v1_job_find_best_thumbnails_pending_webhook_event import RobotsV1JobFindBestThumbnailsPendingWebhookEvent
from .robots_v1_job_generate_chapters_processing_webhook_event import RobotsV1JobGenerateChaptersProcessingWebhookEvent
from .robots_v1_job_translate_captions_cancelled_webhook_event import RobotsV1JobTranslateCaptionsCancelledWebhookEvent
from .robots_v1_job_translate_captions_completed_webhook_event import RobotsV1JobTranslateCaptionsCompletedWebhookEvent
from .video_live_stream_simulcast_target_created_webhook_event import VideoLiveStreamSimulcastTargetCreatedWebhookEvent
from .video_live_stream_simulcast_target_deleted_webhook_event import VideoLiveStreamSimulcastTargetDeletedWebhookEvent
from .video_live_stream_simulcast_target_errored_webhook_event import VideoLiveStreamSimulcastTargetErroredWebhookEvent
from .video_live_stream_simulcast_target_updated_webhook_event import VideoLiveStreamSimulcastTargetUpdatedWebhookEvent
from .robots_v1_job_translate_captions_processing_webhook_event import (
    RobotsV1JobTranslateCaptionsProcessingWebhookEvent,
)
from .video_live_stream_simulcast_target_starting_webhook_event import (
    VideoLiveStreamSimulcastTargetStartingWebhookEvent,
)
from .robots_v1_job_find_best_thumbnails_cancelled_webhook_event import (
    RobotsV1JobFindBestThumbnailsCancelledWebhookEvent,
)
from .robots_v1_job_find_best_thumbnails_completed_webhook_event import (
    RobotsV1JobFindBestThumbnailsCompletedWebhookEvent,
)
from .robots_v1_job_find_best_thumbnails_processing_webhook_event import (
    RobotsV1JobFindBestThumbnailsProcessingWebhookEvent,
)
from .robots_v1_job_generate_contextual_text_errored_webhook_event import (
    RobotsV1JobGenerateContextualTextErroredWebhookEvent,
)
from .robots_v1_job_generate_contextual_text_pending_webhook_event import (
    RobotsV1JobGenerateContextualTextPendingWebhookEvent,
)
from .robots_v1_job_generate_premium_captions_errored_webhook_event import (
    RobotsV1JobGeneratePremiumCaptionsErroredWebhookEvent,
)
from .robots_v1_job_generate_premium_captions_pending_webhook_event import (
    RobotsV1JobGeneratePremiumCaptionsPendingWebhookEvent,
)
from .video_live_stream_simulcast_target_broadcasting_webhook_event import (
    VideoLiveStreamSimulcastTargetBroadcastingWebhookEvent,
)
from .robots_v1_job_generate_contextual_text_cancelled_webhook_event import (
    RobotsV1JobGenerateContextualTextCancelledWebhookEvent,
)
from .robots_v1_job_generate_contextual_text_completed_webhook_event import (
    RobotsV1JobGenerateContextualTextCompletedWebhookEvent,
)
from .robots_v1_job_generate_contextual_text_processing_webhook_event import (
    RobotsV1JobGenerateContextualTextProcessingWebhookEvent,
)
from .robots_v1_job_generate_premium_captions_cancelled_webhook_event import (
    RobotsV1JobGeneratePremiumCaptionsCancelledWebhookEvent,
)
from .robots_v1_job_generate_premium_captions_completed_webhook_event import (
    RobotsV1JobGeneratePremiumCaptionsCompletedWebhookEvent,
)
from .robots_v1_job_generate_engagement_insights_errored_webhook_event import (
    RobotsV1JobGenerateEngagementInsightsErroredWebhookEvent,
)
from .robots_v1_job_generate_engagement_insights_pending_webhook_event import (
    RobotsV1JobGenerateEngagementInsightsPendingWebhookEvent,
)
from .robots_v1_job_generate_premium_captions_processing_webhook_event import (
    RobotsV1JobGeneratePremiumCaptionsProcessingWebhookEvent,
)
from .robots_v1_job_generate_engagement_insights_cancelled_webhook_event import (
    RobotsV1JobGenerateEngagementInsightsCancelledWebhookEvent,
)
from .robots_v1_job_generate_engagement_insights_completed_webhook_event import (
    RobotsV1JobGenerateEngagementInsightsCompletedWebhookEvent,
)
from .robots_v1_job_generate_engagement_insights_processing_webhook_event import (
    RobotsV1JobGenerateEngagementInsightsProcessingWebhookEvent,
)

__all__ = ["UnwrapWebhookEvent"]

UnwrapWebhookEvent: TypeAlias = Annotated[
    Union[
        VideoAssetCreatedWebhookEvent,
        VideoAssetReadyWebhookEvent,
        VideoAssetErroredWebhookEvent,
        VideoAssetUpdatedWebhookEvent,
        VideoAssetDeletedWebhookEvent,
        VideoAssetLiveStreamCompletedWebhookEvent,
        VideoAssetStaticRenditionsReadyWebhookEvent,
        VideoAssetStaticRenditionsPreparingWebhookEvent,
        VideoAssetStaticRenditionsDeletedWebhookEvent,
        VideoAssetStaticRenditionsErroredWebhookEvent,
        VideoAssetMasterReadyWebhookEvent,
        VideoAssetMasterPreparingWebhookEvent,
        VideoAssetMasterDeletedWebhookEvent,
        VideoAssetMasterErroredWebhookEvent,
        VideoAssetTrackCreatedWebhookEvent,
        VideoAssetTrackReadyWebhookEvent,
        VideoAssetTrackErroredWebhookEvent,
        VideoAssetTrackSkippedWebhookEvent,
        VideoAssetTrackDeletedWebhookEvent,
        VideoAssetShotsCreatedWebhookEvent,
        VideoAssetShotsReadyWebhookEvent,
        VideoAssetShotsSkippedWebhookEvent,
        VideoAssetShotsErroredWebhookEvent,
        VideoAssetShotsDeletedWebhookEvent,
        VideoAssetStaticRenditionCreatedWebhookEvent,
        VideoAssetStaticRenditionReadyWebhookEvent,
        VideoAssetStaticRenditionErroredWebhookEvent,
        VideoAssetStaticRenditionDeletedWebhookEvent,
        VideoAssetStaticRenditionSkippedWebhookEvent,
        VideoAssetWarningWebhookEvent,
        VideoAssetNonStandardInputDetectedWebhookEvent,
        VideoUploadAssetCreatedWebhookEvent,
        VideoUploadCancelledWebhookEvent,
        VideoUploadCreatedWebhookEvent,
        VideoUploadErroredWebhookEvent,
        VideoLiveStreamCreatedWebhookEvent,
        VideoLiveStreamConnectedWebhookEvent,
        VideoLiveStreamRecordingWebhookEvent,
        VideoLiveStreamActiveWebhookEvent,
        VideoLiveStreamDisconnectedWebhookEvent,
        VideoLiveStreamIdleWebhookEvent,
        VideoLiveStreamUpdatedWebhookEvent,
        VideoLiveStreamEnabledWebhookEvent,
        VideoLiveStreamDisabledWebhookEvent,
        VideoLiveStreamDeletedWebhookEvent,
        VideoLiveStreamWarningWebhookEvent,
        VideoLiveStreamSimulcastTargetCreatedWebhookEvent,
        VideoLiveStreamSimulcastTargetIdleWebhookEvent,
        VideoLiveStreamSimulcastTargetStartingWebhookEvent,
        VideoLiveStreamSimulcastTargetBroadcastingWebhookEvent,
        VideoLiveStreamSimulcastTargetErroredWebhookEvent,
        VideoLiveStreamSimulcastTargetDeletedWebhookEvent,
        VideoLiveStreamSimulcastTargetUpdatedWebhookEvent,
        VideoDeliveryHighTrafficWebhookEvent,
        RobotsV1DirectiveRunCompletedWebhookEvent,
        RobotsV1DirectiveRunCreatedWebhookEvent,
        RobotsV1DirectiveRunErroredWebhookEvent,
        RobotsV1DirectiveRunPartialWebhookEvent,
        RobotsV1JobAnalyzeStructureCancelledWebhookEvent,
        RobotsV1JobAnalyzeStructureCompletedWebhookEvent,
        RobotsV1JobAnalyzeStructureErroredWebhookEvent,
        RobotsV1JobAnalyzeStructurePendingWebhookEvent,
        RobotsV1JobAnalyzeStructureProcessingWebhookEvent,
        RobotsV1JobAskQuestionsCancelledWebhookEvent,
        RobotsV1JobAskQuestionsCompletedWebhookEvent,
        RobotsV1JobAskQuestionsErroredWebhookEvent,
        RobotsV1JobAskQuestionsPendingWebhookEvent,
        RobotsV1JobAskQuestionsProcessingWebhookEvent,
        RobotsV1JobEditCaptionsCancelledWebhookEvent,
        RobotsV1JobEditCaptionsCompletedWebhookEvent,
        RobotsV1JobEditCaptionsErroredWebhookEvent,
        RobotsV1JobEditCaptionsPendingWebhookEvent,
        RobotsV1JobEditCaptionsProcessingWebhookEvent,
        RobotsV1JobFindBestThumbnailsCancelledWebhookEvent,
        RobotsV1JobFindBestThumbnailsCompletedWebhookEvent,
        RobotsV1JobFindBestThumbnailsErroredWebhookEvent,
        RobotsV1JobFindBestThumbnailsPendingWebhookEvent,
        RobotsV1JobFindBestThumbnailsProcessingWebhookEvent,
        RobotsV1JobFindKeyMomentsCancelledWebhookEvent,
        RobotsV1JobFindKeyMomentsCompletedWebhookEvent,
        RobotsV1JobFindKeyMomentsErroredWebhookEvent,
        RobotsV1JobFindKeyMomentsPendingWebhookEvent,
        RobotsV1JobFindKeyMomentsProcessingWebhookEvent,
        RobotsV1JobGenerateChaptersCancelledWebhookEvent,
        RobotsV1JobGenerateChaptersCompletedWebhookEvent,
        RobotsV1JobGenerateChaptersErroredWebhookEvent,
        RobotsV1JobGenerateChaptersPendingWebhookEvent,
        RobotsV1JobGenerateChaptersProcessingWebhookEvent,
        RobotsV1JobGenerateContextualTextCancelledWebhookEvent,
        RobotsV1JobGenerateContextualTextCompletedWebhookEvent,
        RobotsV1JobGenerateContextualTextErroredWebhookEvent,
        RobotsV1JobGenerateContextualTextPendingWebhookEvent,
        RobotsV1JobGenerateContextualTextProcessingWebhookEvent,
        RobotsV1JobGenerateEngagementInsightsCancelledWebhookEvent,
        RobotsV1JobGenerateEngagementInsightsCompletedWebhookEvent,
        RobotsV1JobGenerateEngagementInsightsErroredWebhookEvent,
        RobotsV1JobGenerateEngagementInsightsPendingWebhookEvent,
        RobotsV1JobGenerateEngagementInsightsProcessingWebhookEvent,
        RobotsV1JobGeneratePremiumCaptionsCancelledWebhookEvent,
        RobotsV1JobGeneratePremiumCaptionsCompletedWebhookEvent,
        RobotsV1JobGeneratePremiumCaptionsErroredWebhookEvent,
        RobotsV1JobGeneratePremiumCaptionsPendingWebhookEvent,
        RobotsV1JobGeneratePremiumCaptionsProcessingWebhookEvent,
        RobotsV1JobModerateCancelledWebhookEvent,
        RobotsV1JobModerateCompletedWebhookEvent,
        RobotsV1JobModerateErroredWebhookEvent,
        RobotsV1JobModeratePendingWebhookEvent,
        RobotsV1JobModerateProcessingWebhookEvent,
        RobotsV1JobSummarizeCancelledWebhookEvent,
        RobotsV1JobSummarizeCompletedWebhookEvent,
        RobotsV1JobSummarizeErroredWebhookEvent,
        RobotsV1JobSummarizePendingWebhookEvent,
        RobotsV1JobSummarizeProcessingWebhookEvent,
        RobotsV1JobTranslateAudioCancelledWebhookEvent,
        RobotsV1JobTranslateAudioCompletedWebhookEvent,
        RobotsV1JobTranslateAudioErroredWebhookEvent,
        RobotsV1JobTranslateAudioPendingWebhookEvent,
        RobotsV1JobTranslateAudioProcessingWebhookEvent,
        RobotsV1JobTranslateCaptionsCancelledWebhookEvent,
        RobotsV1JobTranslateCaptionsCompletedWebhookEvent,
        RobotsV1JobTranslateCaptionsErroredWebhookEvent,
        RobotsV1JobTranslateCaptionsPendingWebhookEvent,
        RobotsV1JobTranslateCaptionsProcessingWebhookEvent,
    ],
    PropertyInfo(discriminator="type"),
]
