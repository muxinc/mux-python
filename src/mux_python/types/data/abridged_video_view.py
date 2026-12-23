# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["AbridgedVideoView"]


class AbridgedVideoView(BaseModel):
    id: str

    country_code: Optional[str] = None

    error_type_id: Optional[int] = None

    playback_failure: bool

    player_error_code: Optional[str] = None

    player_error_message: Optional[str] = None

    total_row_count: int

    video_title: Optional[str] = None

    view_end: str

    view_start: str

    viewer_application_name: Optional[str] = None

    viewer_experience_score: Optional[float] = None

    viewer_os_family: Optional[str] = None

    watch_time: Optional[int] = None
