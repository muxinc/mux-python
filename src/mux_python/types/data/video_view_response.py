# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional

from ..._models import BaseModel

__all__ = ["VideoViewResponse", "Data", "DataEvent"]


class DataEvent(BaseModel):
    details: Dict[str, object]

    event_time: int

    name: str

    playback_time: int

    viewer_time: int


class Data(BaseModel):
    id: str

    ad_attempt_count: Optional[int] = None

    ad_break_count: Optional[int] = None

    ad_break_error_count: Optional[int] = None

    ad_break_error_percentage: Optional[str] = None

    ad_error_count: Optional[int] = None

    ad_error_percentage: Optional[str] = None

    ad_exit_before_start_count: Optional[int] = None

    ad_exit_before_start_percentage: Optional[str] = None

    ad_impression_count: Optional[int] = None

    ad_playback_failure_error_type_id: Optional[int] = None

    ad_preroll_startup_time: Optional[int] = None

    ad_startup_error_count: Optional[int] = None

    ad_startup_error_percentage: Optional[str] = None

    asn: Optional[int] = None

    asn_name: Optional[str] = None

    asset_id: Optional[str] = None

    audio_codec: Optional[str] = None

    audio_codec_initial: Optional[str] = None

    buffering_count: Optional[int] = None

    buffering_duration: Optional[int] = None

    buffering_rate: Optional[str] = None

    cdn: Optional[str] = None

    city: Optional[str] = None

    client_application_name: Optional[str] = None

    client_application_version: Optional[str] = None

    continent_code: Optional[str] = None

    country_code: Optional[str] = None

    country_name: Optional[str] = None

    custom_1: Optional[str] = None

    custom_10: Optional[str] = None

    custom_2: Optional[str] = None

    custom_3: Optional[str] = None

    custom_4: Optional[str] = None

    custom_5: Optional[str] = None

    custom_6: Optional[str] = None

    custom_7: Optional[str] = None

    custom_8: Optional[str] = None

    custom_9: Optional[str] = None

    environment_id: str

    error_type_id: Optional[int] = None

    events: List[DataEvent]

    exit_before_video_start: bool

    experiment_name: Optional[str] = None

    inserted_at: str

    isp: Optional[str] = None

    latitude: Optional[str] = None

    live_stream_id: Optional[str] = None

    live_stream_latency: Optional[int] = None

    long_rebuffering: bool

    long_resume: bool

    longitude: Optional[str] = None

    metro: Optional[str] = None

    mux_api_version: str

    mux_embed: Optional[str] = None

    mux_embed_version: Optional[str] = None

    mux_viewer_id: str

    page_load_time: Optional[int] = None

    page_type: Optional[str] = None

    page_url: Optional[str] = None

    platform_description: Optional[str] = None

    platform_summary: Optional[str] = None

    playback_business_exception_error_type_id: Optional[int] = None

    playback_failure: bool

    playback_failure_error_type_id: Optional[int] = None

    playback_id: Optional[str] = None

    playback_score: Optional[str] = None

    player_autoplay: bool

    player_error_code: Optional[str] = None

    player_error_message: Optional[str] = None

    player_height: Optional[int] = None

    player_instance_id: Optional[str] = None

    player_language: Optional[str] = None

    player_load_time: Optional[int] = None

    player_mux_plugin_name: Optional[str] = None

    player_mux_plugin_version: Optional[str] = None

    player_name: Optional[str] = None

    player_poster: Optional[str] = None

    player_preload: bool

    player_remote_played: Optional[bool] = None

    player_software: Optional[str] = None

    player_software_version: Optional[str] = None

    player_source_domain: Optional[str] = None

    player_source_duration: Optional[int] = None

    player_source_height: Optional[int] = None

    player_source_host_name: Optional[str] = None

    player_source_stream_type: Optional[str] = None

    player_source_type: Optional[str] = None

    player_source_url: Optional[str] = None

    player_source_width: Optional[int] = None

    player_startup_time: Optional[int] = None

    player_version: Optional[str] = None

    player_view_count: Optional[int] = None

    player_width: Optional[int] = None

    preroll_ad_asset_hostname: Optional[str] = None

    preroll_ad_tag_hostname: Optional[str] = None

    preroll_played: Optional[bool] = None

    preroll_requested: Optional[bool] = None

    property_id: int

    quality_score: Optional[str] = None

    rebuffer_percentage: Optional[str] = None

    rebuffering_score: Optional[str] = None

    region: Optional[str] = None

    rendition_change_count: Optional[int] = None

    rendition_downshift_count: Optional[int] = None

    rendition_upshift_count: Optional[int] = None

    requests_for_first_preroll: Optional[int] = None

    session_id: str

    short_time: str

    startup_score: Optional[str] = None

    sub_property_id: Optional[str] = None

    time_shift_enabled: bool

    time_to_first_frame: Optional[int] = None

    updated_at: str

    used_captions: bool

    used_fullscreen: bool

    used_pip: bool

    video_affiliate: Optional[str] = None

    video_brand: Optional[str] = None

    video_cdn_trace: List[str]

    video_codec: Optional[str] = None

    video_codec_initial: Optional[str] = None

    video_content_type: Optional[str] = None

    video_creator_id: Optional[str] = None

    video_duration: Optional[int] = None

    video_dynamic_range_type: Optional[str] = None

    video_dynamic_range_type_initial: Optional[str] = None

    video_encoding_variant: Optional[str] = None

    video_id: Optional[str] = None

    video_language: Optional[str] = None

    video_producer: Optional[str] = None

    video_series: Optional[str] = None

    video_source_bitrate: Optional[int] = None

    video_source_bitrate_initial: Optional[int] = None

    video_source_fps: Optional[float] = None

    video_source_fps_initial: Optional[float] = None

    video_source_height: Optional[int] = None

    video_source_height_initial: Optional[int] = None

    video_source_width: Optional[int] = None

    video_source_width_initial: Optional[int] = None

    video_startup_business_exception_error_type_id: Optional[int] = None

    video_startup_failure: bool

    video_startup_preroll_load_time: Optional[int] = None

    video_startup_preroll_request_time: Optional[int] = None

    video_stream_type: Optional[str] = None

    video_title: Optional[str] = None

    video_variant_id: Optional[str] = None

    video_variant_name: Optional[str] = None

    view_average_request_latency: Optional[int] = None

    view_average_request_throughput: Optional[int] = None

    view_cdn_edge_pop: Optional[str] = None

    view_cdn_origin: Optional[str] = None

    view_content_startup_time: Optional[int] = None

    view_drm_level: Optional[str] = None

    view_drm_type: Optional[str] = None

    view_dropped: bool

    view_dropped_frame_count: Optional[int] = None

    view_end: str

    view_error_id: Optional[int] = None

    view_has_ad: bool

    view_id: str

    view_max_downscale_percentage: Optional[str] = None

    view_max_playhead_position: Optional[str] = None

    view_max_request_latency: Optional[int] = None

    view_max_upscale_percentage: Optional[str] = None

    view_playing_time: Optional[str] = None

    view_seek_count: Optional[int] = None

    view_seek_duration: Optional[int] = None

    view_session_id: Optional[str] = None

    view_start: str

    view_total_content_playback_time: Optional[int] = None

    view_total_downscaling: Optional[str] = None

    view_total_upscaling: Optional[str] = None

    viewer_application_engine: Optional[str] = None

    viewer_application_name: Optional[str] = None

    viewer_application_version: Optional[str] = None

    viewer_connection_type: Optional[str] = None

    viewer_device_category: Optional[str] = None

    viewer_device_manufacturer: Optional[str] = None

    viewer_device_model: Optional[str] = None

    viewer_device_name: Optional[str] = None

    viewer_experience_score: Optional[str] = None

    viewer_os_architecture: Optional[str] = None

    viewer_os_family: Optional[str] = None

    viewer_os_version: Optional[str] = None

    viewer_plan: Optional[str] = None

    viewer_plan_category: Optional[str] = None

    viewer_plan_status: Optional[str] = None

    viewer_user_agent: Optional[str] = None

    viewer_user_id: Optional[str] = None

    watch_time: Optional[int] = None

    watched: bool

    weighted_average_bitrate: Optional[float] = None

    player_error_context: Optional[str] = None


class VideoViewResponse(BaseModel):
    data: Data

    timeframe: List[int]

    total_row_count: Optional[int] = None
