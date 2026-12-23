# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ...._models import BaseModel
from .generate_premium_captions_replace_existing_tracks import GeneratePremiumCaptionsReplaceExistingTracks

__all__ = ["GeneratePremiumCaptionsJobParameters"]


class GeneratePremiumCaptionsJobParameters(BaseModel):
    asset_id: str
    """The Mux asset ID of the video to caption."""

    include_speakers: Optional[bool] = None
    """When true, speaker labels are identified and added to each caption cue.

    Useful for interviews, podcasts, and multi-speaker content.
    """

    include_words: Optional[bool] = None
    """
    When true, word-level timestamps are exported as a JSON file accessible via
    temporary_words_url in the job outputs. The URL expires 7 days after the job
    completes. Billed at a higher unit rate.
    """

    language_code: Optional[str] = None
    """BCP 47 language code of the audio (e.g.

    "en", "es"). A best-effort hint that biases transcription toward this language —
    it is not verified against the audio and does not guarantee the output language.
    When supplied, language detection is skipped and the captions are labeled with
    this code. The language will be auto-detected when omitted; existing tracks are
    then checked against `replace_existing_tracks` after transcription, so a
    same-language conflict errors the job at track creation instead of being
    rejected up front, and a deleting policy only applies when the detection is
    confident.
    """

    phrases: Optional[List[str]] = None
    """
    Best-effort list of words or short phrases (proper nouns, product names, jargon)
    likely to appear in the audio, used to bias recognition toward correct
    spellings. Does not guarantee exact output. Each phrase may contain at most 49
    characters and 5 words, and must not contain the characters <, >, {, }, [, ], or
    \\..
    """

    replace_existing_tracks: Optional[GeneratePremiumCaptionsReplaceExistingTracks] = None
    """
    What to do when the asset already has a text track in the same language as, or
    with the same name as, the new caption track. Defaults to `fail`, which rejects
    the request before any work is billed. `replace_all` deletes every such track
    first. `replace_generated` deletes only Mux Video auto-generated tracks and
    rejects if an uploaded track is in the way. Existing tracks are matched by
    language ignoring region subtags, and by name ignoring case, in any status. When
    `language_code` is omitted the detected language is used, and tracks are only
    deleted when the detection is confident; otherwise the job behaves as `fail`.
    """

    track_name: Optional[str] = None
    """Custom name for the uploaded Mux text track.

    Defaults to "{Language} (Generated)", e.g. "English (Generated)". Mux requires
    text track names to be unique on an asset.
    """

    upload_to_mux: Optional[bool] = None
    """Whether to upload the generated SRT to the Mux asset as a new text track.

    Defaults to true. When false, no track is created and `replace_existing_tracks`
    must be `fail`; the generated SRT remains available via `temporary_srt_url`.
    """
