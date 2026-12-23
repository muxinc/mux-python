# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ...._models import BaseModel
from .translate_audio_captions_replace_existing_tracks import TranslateAudioCaptionsReplaceExistingTracks

__all__ = ["TranslateAudioCaptions"]


class TranslateAudioCaptions(BaseModel):
    """Optional subtitle attachment settings.

    Omitting this object or its upload_to_mux disables caption upload; the dub's WebVTT download remains available when retrieval succeeds.
    """

    replace_existing_tracks: Optional[TranslateAudioCaptionsReplaceExistingTracks] = None
    """Subtitle conflict policy.

    Defaults to fail. Conflicts under this policy prevent subtitle attachment and
    omit caption_track_id without failing the dubbing job. replace_generated deletes
    only Mux-generated subtitles; uploaded tracks, including earlier Robots outputs,
    block it. replace_all deletes every conflicting subtitle or same-name text
    track. Conflicts match language ignoring region or name ignoring case. A
    deleting policy requires captions.upload_to_mux to be true. This policy never
    applies to audio tracks.
    """

    track_name: Optional[str] = None
    """Name for the dubbed subtitle track.

    Defaults to {Language} (dub), e.g. Spanish (dub). Independent of the audio
    track_name.
    """

    upload_to_mux: Optional[bool] = None
    """Whether to attach the dub's translated WebVTT as a subtitle track.

    Defaults to false, independently of the audio upload_to_mux. Caption conflicts
    and other attachment failures omit caption_track_id without failing the
    completed dub.
    """
