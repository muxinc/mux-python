# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal, Annotated, TypeAlias

from ..._utils import PropertyInfo
from ..._models import BaseModel
from .jobs.action_on_flagged import ActionOnFlagged
from .jobs.moderate_output_steering import ModerateOutputSteering
from .jobs.translate_audio_captions import TranslateAudioCaptions
from .jobs.summarize_output_steering import SummarizeOutputSteering
from .jobs.ask_questions_output_steering import AskQuestionsOutputSteering
from .jobs.find_key_moments_output_steering import FindKeyMomentsOutputSteering
from .jobs.find_key_moments_target_duration import FindKeyMomentsTargetDuration
from .jobs.generate_contextual_text_variant import GenerateContextualTextVariant
from .jobs.analyze_structure_output_steering import AnalyzeStructureOutputSteering
from .jobs.edit_captions_speaker_replacement import EditCaptionsSpeakerReplacement
from .jobs.generate_chapters_output_steering import GenerateChaptersOutputSteering
from .jobs.generate_contextual_text_artifact import GenerateContextualTextArtifact
from .jobs.find_best_thumbnails_output_steering import FindBestThumbnailsOutputSteering
from .jobs.translate_audio_replace_existing_tracks import TranslateAudioReplaceExistingTracks
from .jobs.generate_contextual_text_output_steering import GenerateContextualTextOutputSteering
from .jobs.translate_captions_replace_existing_tracks import TranslateCaptionsReplaceExistingTracks
from .jobs.generate_premium_captions_replace_existing_tracks import GeneratePremiumCaptionsReplaceExistingTracks

__all__ = [
    "DirectiveBinding",
    "AnalyzeStructureDirectiveBinding",
    "AnalyzeStructureDirectiveBindingParameters",
    "SummarizeDirectiveBinding",
    "SummarizeDirectiveBindingParameters",
    "ModerateDirectiveBinding",
    "ModerateDirectiveBindingParameters",
    "ModerateDirectiveBindingParametersThresholds",
    "GenerateChaptersDirectiveBinding",
    "GenerateChaptersDirectiveBindingParameters",
    "GenerateContextualTextDirectiveBinding",
    "GenerateContextualTextDirectiveBindingParameters",
    "EditCaptionsDirectiveBinding",
    "EditCaptionsDirectiveBindingParameters",
    "EditCaptionsDirectiveBindingParametersAutoCensorProfanity",
    "EditCaptionsDirectiveBindingParametersReplacement",
    "TranslateCaptionsDirectiveBinding",
    "TranslateCaptionsDirectiveBindingParameters",
    "TranslateAudioDirectiveBinding",
    "TranslateAudioDirectiveBindingParameters",
    "AskQuestionsDirectiveBinding",
    "AskQuestionsDirectiveBindingParameters",
    "AskQuestionsDirectiveBindingParametersQuestion",
    "FindKeyMomentsDirectiveBinding",
    "FindKeyMomentsDirectiveBindingParameters",
    "GenerateEngagementInsightsDirectiveBinding",
    "GenerateEngagementInsightsDirectiveBindingParameters",
    "GeneratePremiumCaptionsDirectiveBinding",
    "GeneratePremiumCaptionsDirectiveBindingParameters",
    "FindBestThumbnailsDirectiveBinding",
    "FindBestThumbnailsDirectiveBindingParameters",
]


class AnalyzeStructureDirectiveBindingParameters(BaseModel):
    """
    Parameters for analyze-structure, excluding engine-supplied asset_id and source track_id where applicable.
    """

    language_code: Optional[str] = None
    """BCP 47 language code of the caption source.

    An explicit language must match a ready source exactly, including case; for
    example, en does not match en-US. Translation target exclusion and track
    replacement instead compare base languages case-insensitively. When omitted,
    automatic selection applies. Uses the first ready subtitle in asset track order
    without English preference. Audio-only assets with one ready text track lacking
    subtitle metadata can use that legacy transcript.
    """

    output_language_code: Optional[str] = None
    """BCP 47 language code for generated text.

    Auto-detected from available evidence when omitted. Transcript cues and verbatim
    quotes remain in their source language.
    """

    output_steering: Optional[AnalyzeStructureOutputSteering] = None
    """
    Curated controls that restrict Analyze Structure execution or guide its
    generated metadata without exposing raw prompt editing. The scope start is
    inclusive, the end is exclusive, and returned timestamps remain absolute.
    """

    update_asset_chapters: Optional[bool] = None
    """When true, replaces or creates the asset's chapters track after analysis.

    Defaults to false. Best-effort: a chapters-write failure does not fail the
    analysis. Check outputs.asset_updates.chapters for the outcome.
    """

    update_asset_meta: Optional[bool] = None
    """When true, writes the generated title to asset.meta.title after analysis.

    Defaults to false. Best-effort: a metadata-write failure does not fail the
    analysis. Check outputs.asset_updates.title for the outcome.
    """


class AnalyzeStructureDirectiveBinding(BaseModel):
    reference_id: str
    """Binding identifier, unique within the directive.

    Producer references point to this identifier.
    """

    workflow: Literal["analyze-structure"]
    """Workflow identifier used by POST /robots/v1/jobs/analyze-structure."""

    inputs: Optional[List[str]] = None
    """Resource reference IDs that must become ready before dispatch."""

    parameters: Optional[AnalyzeStructureDirectiveBindingParameters] = None
    """
    Parameters for analyze-structure, excluding engine-supplied asset_id and source
    track_id where applicable.
    """


class SummarizeDirectiveBindingParameters(BaseModel):
    """
    Parameters for summarize, excluding engine-supplied asset_id and source track_id where applicable.
    """

    description_length: Optional[int] = None
    """Maximum description length in words."""

    language_code: Optional[str] = None
    """BCP 47 language code of the caption source.

    An explicit language must match a ready source exactly, including case; for
    example, en does not match en-US. Translation target exclusion and track
    replacement instead compare base languages case-insensitively. When omitted,
    automatic selection applies. Uses the first ready subtitle in asset track order
    without English preference. Audio-only assets with one ready text track lacking
    subtitle metadata can use that legacy transcript.
    """

    output_language_code: Optional[str] = None
    """BCP 47 language code for the generated summary output (e.g.

    "en", "fr", "ja"). Auto-detected from the transcript if omitted.
    """

    output_steering: Optional[SummarizeOutputSteering] = None
    """
    Curated output_steering controls for execution scope, summary style, audience,
    brand terminology, and tag taxonomy. Scope is enforced; other controls guide
    model behavior but do not guarantee exact output.
    """

    tag_count: Optional[int] = None
    """Maximum number of tags to include in the generated output. Defaults to 10."""

    title_length: Optional[int] = None
    """Maximum title length in words."""

    tone: Optional[Literal["neutral", "playful", "professional"]] = None
    """Tone for the generated summary.

    "neutral" for straightforward analysis, "playful" for witty and conversational,
    "professional" for executive-level reporting.
    """

    update_asset_meta: Optional[bool] = None
    """
    When true, the generated title is written to the Mux asset's metadata
    (asset.meta.title) once the summary completes. Defaults to false. Best-effort: a
    metadata-write failure does not fail the summary. Check
    outputs.asset_updates.title for the outcome.
    """


class SummarizeDirectiveBinding(BaseModel):
    reference_id: str
    """Binding identifier, unique within the directive.

    Producer references point to this identifier.
    """

    workflow: Literal["summarize"]
    """Workflow identifier used by POST /robots/v1/jobs/summarize."""

    inputs: Optional[List[str]] = None
    """Resource reference IDs that must become ready before dispatch."""

    parameters: Optional[SummarizeDirectiveBindingParameters] = None
    """
    Parameters for summarize, excluding engine-supplied asset_id and source track_id
    where applicable.
    """


class ModerateDirectiveBindingParametersThresholds(BaseModel):
    """Score thresholds that determine whether content is flagged.

    When combined with sampling_interval or max_samples, the exceeds_threshold flag reflects whether any category's highest observed score exceeds its configured threshold. Defaults to {sexual: 0.7, violence: 0.8}.
    """

    sexual: Optional[float] = None
    """Score threshold for sexual content.

    Content scoring above this value triggers exceeds_threshold.
    """

    violence: Optional[float] = None
    """Score threshold for violent content.

    Content scoring above this value triggers exceeds_threshold.
    """


class ModerateDirectiveBindingParameters(BaseModel):
    """
    Parameters for moderate, excluding engine-supplied asset_id and source track_id where applicable.
    """

    include_transcript: Optional[bool] = None
    """
    Whether to moderate the asset's caption transcript in addition to sampled
    thumbnails. Applies to video assets with a ready caption track; audio-only
    assets are always moderated on their transcript. Set to false to moderate
    thumbnails only.
    """

    language_code: Optional[str] = None
    """BCP 47 language code of the caption source.

    An explicit language must match a ready source exactly, including case; for
    example, en does not match en-US. Translation target exclusion and track
    replacement instead compare base languages case-insensitively. When omitted,
    automatic selection applies. Uses the first ready subtitle in asset track order
    without English preference. Audio-only assets with one ready text track lacking
    subtitle metadata can use that legacy transcript. If no ready track matches, the
    request is rejected. Ignored for video assets when include_transcript is false.
    """

    max_samples: Optional[int] = None
    """Maximum number of thumbnails to sample.

    Acts as a cap — if sampling_interval produces fewer samples than this limit, the
    interval is respected; otherwise samples are evenly distributed with first and
    last frames pinned.
    """

    on_flagged: Optional[ActionOnFlagged] = None
    """Optional action taken automatically when exceeds_threshold is true.

    When omitted, the job only reports scores and takes no action. Note: in a
    directive run that targets the same asset with other workflows, deleting
    playback IDs can break sibling workflows that need a playback ID.
    """

    output_steering: Optional[ModerateOutputSteering] = None
    """Curated controls that optionally restrict moderation to an asset time range."""

    sampling_interval: Optional[int] = None
    """Interval, in seconds, between sampled thumbnails.

    Minimum 5 seconds. When max_samples is also set, the actual sampling density is
    the more restrictive of the two constraints.
    """

    thresholds: Optional[ModerateDirectiveBindingParametersThresholds] = None
    """Score thresholds that determine whether content is flagged.

    When combined with sampling_interval or max_samples, the exceeds_threshold flag
    reflects whether any category's highest observed score exceeds its configured
    threshold. Defaults to {sexual: 0.7, violence: 0.8}.
    """


class ModerateDirectiveBinding(BaseModel):
    reference_id: str
    """Binding identifier, unique within the directive.

    Producer references point to this identifier.
    """

    workflow: Literal["moderate"]
    """Workflow identifier used by POST /robots/v1/jobs/moderate."""

    inputs: Optional[List[str]] = None
    """Resource reference IDs that must become ready before dispatch."""

    parameters: Optional[ModerateDirectiveBindingParameters] = None
    """
    Parameters for moderate, excluding engine-supplied asset_id and source track_id
    where applicable.
    """


class GenerateChaptersDirectiveBindingParameters(BaseModel):
    """
    Parameters for generate-chapters, excluding engine-supplied asset_id and source track_id where applicable.
    """

    language_code: Optional[str] = None
    """BCP 47 language code of the caption source.

    An explicit language must match a ready source exactly, including case; for
    example, en does not match en-US. Translation target exclusion and track
    replacement instead compare base languages case-insensitively. When omitted,
    automatic selection applies. Uses the first ready subtitle in asset track order
    without English preference. Audio-only assets with one ready text track lacking
    subtitle metadata can use that legacy transcript.
    """

    output_language_code: Optional[str] = None
    """BCP 47 language code for the output chapter titles.

    Auto-detected from the transcript if omitted.
    """

    output_steering: Optional[GenerateChaptersOutputSteering] = None
    """
    Curated output_steering controls for chapter style, granularity, audience, and
    brand terminology. These controls guide model behavior but do not guarantee
    exact output.
    """

    update_asset_chapters: Optional[bool] = None
    """
    When true, the generated chapters are written back to the Mux asset as a
    chapters text track once the job completes, making them deliverable with the
    asset. Overwrites existing chapters: an asset holds a single chapters track, so
    any chapters track already on the asset is deleted and replaced — including one
    in a different language, and one you created yourself. Best-effort — a failed
    write does not fail the job — so check `asset_updates.chapters` in the job
    outputs for the outcome.
    """


class GenerateChaptersDirectiveBinding(BaseModel):
    reference_id: str
    """Binding identifier, unique within the directive.

    Producer references point to this identifier.
    """

    workflow: Literal["generate-chapters"]
    """Workflow identifier used by POST /robots/v1/jobs/generate-chapters."""

    inputs: Optional[List[str]] = None
    """Resource reference IDs that must become ready before dispatch."""

    parameters: Optional[GenerateChaptersDirectiveBindingParameters] = None
    """
    Parameters for generate-chapters, excluding engine-supplied asset_id and source
    track_id where applicable.
    """


class GenerateContextualTextDirectiveBindingParameters(BaseModel):
    """
    Parameters for generate-contextual-text, excluding engine-supplied asset_id and source track_id where applicable.
    """

    artifacts: List[GenerateContextualTextArtifact]
    """The deliverables to create.

    Every variant produces each artifact. Supports 1-5 artifacts with unique keys.
    """

    variants: List[GenerateContextualTextVariant]
    """Named versions of the complete artifact set.

    Every variant produces every artifact. Supports 1-5 variants with unique keys.
    """

    language_code: Optional[str] = None
    """BCP 47 language code of the caption source.

    An explicit language must match a ready source exactly, including case; for
    example, en does not match en-US. Translation target exclusion and track
    replacement instead compare base languages case-insensitively. When omitted,
    automatic selection applies. Uses the first ready subtitle in asset track order
    without English preference. Audio-only assets with one ready text track lacking
    subtitle metadata can use that legacy transcript.
    """

    output_language_code: Optional[str] = None
    """BCP 47 language code for generated text.

    Defaults to the selected transcript track's language when available.
    """

    output_steering: Optional[GenerateContextualTextOutputSteering] = None
    """Curated controls that apply to every generated artifact in every variant.

    Scope bounds execution; the other fields are best-effort writing guidance. To
    vary voice or audience between variants, use variant instructions.
    """

    use_shots: Optional[bool] = None
    """
    When true for a video asset, generate or reuse Mux shots and attach a bounded
    sample of shot frames as additional visual evidence. Video assets always include
    a storyboard; the transcript remains authoritative. Not supported for audio-only
    assets.
    """


class GenerateContextualTextDirectiveBinding(BaseModel):
    parameters: GenerateContextualTextDirectiveBindingParameters
    """
    Parameters for generate-contextual-text, excluding engine-supplied asset_id and
    source track_id where applicable.
    """

    reference_id: str
    """Binding identifier, unique within the directive.

    Producer references point to this identifier.
    """

    workflow: Literal["generate-contextual-text"]
    """Workflow identifier used by POST /robots/v1/jobs/generate-contextual-text."""

    inputs: Optional[List[str]] = None
    """Resource reference IDs that must become ready before dispatch."""


class EditCaptionsDirectiveBindingParametersAutoCensorProfanity(BaseModel):
    """
    Optional LLM-driven profanity detection and censorship rules applied to the selected caption track.
    """

    always_censor: Optional[List[str]] = None
    """
    Additional words or short phrases that should always be censored even if the
    model does not detect them.
    """

    detection_method: Optional[Literal["llm"]] = None
    """How profanity is detected.

    Currently only `llm` is supported, which uses an LLM to identify profanity in
    cue text.
    """

    mode: Optional[Literal["blank", "remove", "mask"]] = None
    """
    Replacement strategy for detected profanity: blank inserts bracketed
    underscores, remove drops the match, and mask replaces characters with question
    marks. Defaults to "blank".
    """

    never_censor: Optional[List[str]] = None
    """
    Words or short phrases that should never be censored even if the model flags
    them.
    """


class EditCaptionsDirectiveBindingParametersReplacement(BaseModel):
    find: str
    """Exact word or phrase to replace in cue text."""

    replace: str
    """Replacement text to insert when a match is found.

    Use an empty string to delete the match.
    """

    case_sensitive: Optional[bool] = None
    """When true, `find` is matched only with exact case.

    Defaults to false (case-insensitive matching), so "gonna" also matches "Gonna"
    and "GONNA".
    """


class EditCaptionsDirectiveBindingParameters(BaseModel):
    """
    Parameters for edit-captions, excluding engine-supplied asset_id and source track_id where applicable. The engine selects the first ready subtitle in asset track order, or the single ready legacy text transcript on an audio-only asset.
    """

    auto_censor_profanity: Optional[EditCaptionsDirectiveBindingParametersAutoCensorProfanity] = None
    """
    Optional LLM-driven profanity detection and censorship rules applied to the
    selected caption track.
    """

    replace_existing_tracks: Optional[Literal["replace", "fail"]] = None
    """What to do with the source track.

    Defaults to `replace`: the source is deleted and the edited track takes its
    place under the same name, language and closed-captions setting; no other track
    is touched, and the source is restored if the edited track can't be added.
    `fail` deletes nothing and adds the edited track alongside the source, so it
    requires a `track_name` different from the source's. Either way the request is
    rejected if a track other than the source already has the edited track's name.
    `replace` requires `upload_to_mux` to be true.
    """

    replacements: Optional[List[EditCaptionsDirectiveBindingParametersReplacement]] = None
    """Optional static word or phrase replacements applied directly to cue text."""

    speaker_replacements: Optional[List[EditCaptionsSpeakerReplacement]] = None
    """Optional replacements for bracketed speaker labels at the start of caption cues.

    Values omit the surrounding square brackets, and matching spoken text is not
    changed.
    """

    track_name: Optional[str] = None
    """Name for the edited Mux text track.

    Defaults to the source track's name. Required and must differ from the source's
    name when `replace_existing_tracks` is `fail`. Mux requires text track names to
    be unique on an asset.
    """

    upload_to_mux: Optional[bool] = None
    """Whether to upload the edited VTT back to the Mux asset as a text track.

    Defaults to true.
    """


class EditCaptionsDirectiveBinding(BaseModel):
    reference_id: str
    """Binding identifier, unique within the directive.

    Producer references point to this identifier.
    """

    workflow: Literal["edit-captions"]
    """Workflow identifier used by POST /robots/v1/jobs/edit-captions."""

    inputs: Optional[List[str]] = None
    """Resource reference IDs that must become ready before dispatch."""

    parameters: Optional[EditCaptionsDirectiveBindingParameters] = None
    """
    Parameters for edit-captions, excluding engine-supplied asset_id and source
    track_id where applicable. The engine selects the first ready subtitle in asset
    track order, or the single ready legacy text transcript on an audio-only asset.
    """


class TranslateCaptionsDirectiveBindingParameters(BaseModel):
    """
    Parameters for translate-captions, excluding engine-supplied asset_id and source track_id where applicable. The engine selects the first eligible ready subtitle in asset track order, or the single ready legacy text transcript on an audio-only asset, whose language differs from output_language_code. Target-language comparison ignores case and region subtags, matching the track replacement rules.
    """

    output_language_code: str
    """BCP 47 language code for the translated output (e.g.

    "es", "ja"). Unless replace_existing_tracks allows replacement, the asset must
    not already have a text track for this language.
    """

    never_translate: Optional[List[str]] = None
    """
    Best-effort list of terms (brand names, proper nouns) to preserve verbatim in
    the translated captions. Does not guarantee exact output. Terms must not contain
    '<' or '>', invisible characters, or characters altered by Unicode
    normalization.
    """

    replace_existing_tracks: Optional[TranslateCaptionsReplaceExistingTracks] = None
    """
    What to do when the asset already has a text track in the same language as, or
    with the same name as, the translated track. Defaults to `fail`, which rejects
    the request before any translation is billed. `replace_all` deletes every such
    track first. `replace_generated` deletes only Mux Video auto-generated tracks
    and rejects if an uploaded track is in the way. Any value other than `fail`
    requires `upload_to_mux` to be true. Existing tracks are matched by language
    ignoring region subtags, and by name ignoring case, in any status.
    """

    track_name: Optional[str] = None
    """Name for the translated Mux text track.

    Defaults to "{Language} (Auto-translated)", e.g. "Spanish (Auto-translated)".
    Mux requires text track names to be unique on an asset, and an existing track
    with this name is handled according to `replace_existing_tracks`.
    """

    upload_to_mux: Optional[bool] = None
    """
    Whether to upload the translated VTT and attach it as a text track on the Mux
    asset. Defaults to true.
    """


class TranslateCaptionsDirectiveBinding(BaseModel):
    parameters: TranslateCaptionsDirectiveBindingParameters
    """
    Parameters for translate-captions, excluding engine-supplied asset_id and source
    track_id where applicable. The engine selects the first eligible ready subtitle
    in asset track order, or the single ready legacy text transcript on an
    audio-only asset, whose language differs from output_language_code.
    Target-language comparison ignores case and region subtags, matching the track
    replacement rules.
    """

    reference_id: str
    """Binding identifier, unique within the directive.

    Producer references point to this identifier.
    """

    workflow: Literal["translate-captions"]
    """Workflow identifier used by POST /robots/v1/jobs/translate-captions."""

    inputs: Optional[List[str]] = None
    """Resource reference IDs that must become ready before dispatch."""


class TranslateAudioDirectiveBindingParameters(BaseModel):
    """
    Parameters for translate-audio, excluding engine-supplied asset_id and source track_id where applicable.
    """

    output_language_code: str
    """BCP 47 language tag for the target audio (e.g.

    "es", "ur", "yue"). See
    [supported languages](https://www.mux.com/docs/guides/robots-supported-languages#translate-audio).
    Known ISO 639-3 aliases are accepted. Region and script subtags are retained on
    Mux tracks, but dubbing uses the base language.
    """

    captions: Optional[TranslateAudioCaptions] = None
    """Optional subtitle attachment settings.

    Omitting this object or its upload_to_mux disables caption upload; the dub's
    WebVTT download remains available when retrieval succeeds.
    """

    replace_existing_tracks: Optional[TranslateAudioReplaceExistingTracks] = None
    """
    What to do when the asset already has an audio track in the same language as, or
    with the same name as, the new dubbed track. Defaults to `fail`, which rejects
    the request before any dubbing is billed. `replace_all` deletes every such track
    first. Audio tracks are never auto-generated by Mux Video, so
    `replace_generated` behaves as `fail` here. The asset's primary audio track is
    never deleted. Any value other than `fail` requires `upload_to_mux` to be true.
    Existing tracks are matched by language ignoring region subtags, and by name
    ignoring case, in any status.
    """

    track_name: Optional[str] = None
    """Name for the dubbed Mux audio track.

    Defaults to "{Language} (Auto-dubbed)", e.g. "Spanish (Auto-dubbed)". Mux
    requires audio track names to be unique on an asset, and an existing track with
    this name is handled according to `replace_existing_tracks`.
    """

    upload_to_mux: Optional[bool] = None
    """Whether to automatically upload the translated audio track to the Mux asset.

    Defaults to true. Must be false for audio-only assets, clips, and assets created
    from live streams, because Mux cannot add audio tracks to them; the job then
    returns downloadable audio instead. To keep a clip's dub on Mux, dub its source
    asset.
    """


class TranslateAudioDirectiveBinding(BaseModel):
    parameters: TranslateAudioDirectiveBindingParameters
    """
    Parameters for translate-audio, excluding engine-supplied asset_id and source
    track_id where applicable.
    """

    reference_id: str
    """Binding identifier, unique within the directive.

    Producer references point to this identifier.
    """

    workflow: Literal["translate-audio"]
    """Workflow identifier used by POST /robots/v1/jobs/translate-audio."""

    inputs: Optional[List[str]] = None
    """Resource reference IDs that must become ready before dispatch."""


class AskQuestionsDirectiveBindingParametersQuestion(BaseModel):
    question: str
    """The question to ask about the video content. Maximum 600 characters."""

    answer_options: Optional[List[str]] = None
    """Allowed answer values for this question.

    Defaults to ["yes", "no"] when omitted and free_form_reply is not true. Mutually
    exclusive with free_form_reply. Each option is a short label of at most 150
    characters.
    """

    free_form_reply: Optional[bool] = None
    """
    When true, the model replies with free-form prose instead of selecting from
    answer_options. Mutually exclusive with answer_options. Treat the answer as
    untrusted model output.
    """


class AskQuestionsDirectiveBindingParameters(BaseModel):
    """
    Parameters for ask-questions, excluding engine-supplied asset_id and source track_id where applicable.
    """

    questions: List[AskQuestionsDirectiveBindingParametersQuestion]
    """One or more questions to ask about the video, up to 50.

    Each question can either select from answer_options (defaults to yes/no) or, by
    setting free_form_reply: true, receive a free-form prose answer.
    """

    language_code: Optional[str] = None
    """BCP 47 language code of the caption source.

    An explicit language must match a ready source exactly, including case; for
    example, en does not match en-US. Translation target exclusion and track
    replacement instead compare base languages case-insensitively. When omitted,
    automatic selection applies. Uses the first ready subtitle in asset track order
    without English preference. Audio-only assets with one ready text track lacking
    subtitle metadata can use that legacy transcript.
    """

    max_free_form_answer_length: Optional[int] = None
    """Max character length for free-form answers, between 1 and 1000.

    Ignored unless at least one question sets free_form_reply: true.
    """

    output_steering: Optional[AskQuestionsOutputSteering] = None
    """
    Curated controls that optionally restrict question answering to an asset time
    range.
    """


class AskQuestionsDirectiveBinding(BaseModel):
    parameters: AskQuestionsDirectiveBindingParameters
    """
    Parameters for ask-questions, excluding engine-supplied asset_id and source
    track_id where applicable.
    """

    reference_id: str
    """Binding identifier, unique within the directive.

    Producer references point to this identifier.
    """

    workflow: Literal["ask-questions"]
    """Workflow identifier used by POST /robots/v1/jobs/ask-questions."""

    inputs: Optional[List[str]] = None
    """Resource reference IDs that must become ready before dispatch."""


class FindKeyMomentsDirectiveBindingParameters(BaseModel):
    """
    Parameters for find-key-moments, excluding engine-supplied asset_id and source track_id where applicable.
    """

    max_moments: Optional[int] = None
    """Maximum number of key moments to extract.

    When omitted, defaults to 10 for assets up to one hour and 25 for longer assets.
    """

    output_steering: Optional[FindKeyMomentsOutputSteering] = None
    """
    Curated output_steering controls for execution scope, selection strategy, title
    style, audience, taxonomy, and rubric tie-breakers. Scope is enforced; other
    controls guide model behavior but do not guarantee exact output.
    """

    target_duration: Optional[FindKeyMomentsTargetDuration] = None
    """Preferred highlight duration range in seconds.

    Best-effort guidance, with millisecond precision.
    """

    use_shots: Optional[bool] = None
    """Controls whether video assets are analyzed using Mux shots.

    When true, shots are generated or reused and visual evidence drives selection.
    When false or omitted, selection uses transcript evidence and the asset must
    have a caption track. Not supported for audio-only assets.
    """


class FindKeyMomentsDirectiveBinding(BaseModel):
    reference_id: str
    """Binding identifier, unique within the directive.

    Producer references point to this identifier.
    """

    workflow: Literal["find-key-moments"]
    """Workflow identifier used by POST /robots/v1/jobs/find-key-moments."""

    inputs: Optional[List[str]] = None
    """Resource reference IDs that must become ready before dispatch."""

    parameters: Optional[FindKeyMomentsDirectiveBindingParameters] = None
    """
    Parameters for find-key-moments, excluding engine-supplied asset_id and source
    track_id where applicable.
    """


class GenerateEngagementInsightsDirectiveBindingParameters(BaseModel):
    """
    Parameters for generate-engagement-insights, excluding engine-supplied asset_id and source track_id where applicable.
    """

    pass


class GenerateEngagementInsightsDirectiveBinding(BaseModel):
    reference_id: str
    """Binding identifier, unique within the directive.

    Producer references point to this identifier.
    """

    workflow: Literal["generate-engagement-insights"]
    """Workflow identifier used by POST /robots/v1/jobs/generate-engagement-insights."""

    inputs: Optional[List[str]] = None
    """Resource reference IDs that must become ready before dispatch."""

    parameters: Optional[GenerateEngagementInsightsDirectiveBindingParameters] = None
    """
    Parameters for generate-engagement-insights, excluding engine-supplied asset_id
    and source track_id where applicable.
    """


class GeneratePremiumCaptionsDirectiveBindingParameters(BaseModel):
    """
    Parameters for generate-premium-captions, excluding engine-supplied asset_id and source track_id where applicable.
    """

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


class GeneratePremiumCaptionsDirectiveBinding(BaseModel):
    reference_id: str
    """Binding identifier, unique within the directive.

    Producer references point to this identifier.
    """

    workflow: Literal["generate-premium-captions"]
    """Workflow identifier used by POST /robots/v1/jobs/generate-premium-captions."""

    inputs: Optional[List[str]] = None
    """Resource reference IDs that must become ready before dispatch."""

    parameters: Optional[GeneratePremiumCaptionsDirectiveBindingParameters] = None
    """
    Parameters for generate-premium-captions, excluding engine-supplied asset_id and
    source track_id where applicable.
    """


class FindBestThumbnailsDirectiveBindingParameters(BaseModel):
    """
    Parameters for find-best-thumbnails, excluding engine-supplied asset_id and source track_id where applicable.
    """

    max_thumbnails: Optional[int] = None
    """Maximum number of candidate thumbnails to return (1-5). Defaults to 5."""

    output_steering: Optional[FindBestThumbnailsOutputSteering] = None
    """
    Curated output_steering controls for execution scope, thumbnail scoring
    strategy, explicit user intent, audience, campaign style, and scoring
    priorities. Scope is enforced; other controls guide model behavior but do not
    guarantee exact output.
    """

    update_asset_thumbnail: Optional[bool] = None
    """
    When true, the highest-scoring thumbnail's timestamp is written to the Mux
    asset's thumbnail_time once the job completes, making that frame the asset's
    default poster image. The new thumbnail will appear for some clients sooner than
    others, depending on local cache settings. Defaults to false.
    """


class FindBestThumbnailsDirectiveBinding(BaseModel):
    reference_id: str
    """Binding identifier, unique within the directive.

    Producer references point to this identifier.
    """

    workflow: Literal["find-best-thumbnails"]
    """Workflow identifier used by POST /robots/v1/jobs/find-best-thumbnails."""

    inputs: Optional[List[str]] = None
    """Resource reference IDs that must become ready before dispatch."""

    parameters: Optional[FindBestThumbnailsDirectiveBindingParameters] = None
    """
    Parameters for find-best-thumbnails, excluding engine-supplied asset_id and
    source track_id where applicable.
    """


DirectiveBinding: TypeAlias = Annotated[
    Union[
        AnalyzeStructureDirectiveBinding,
        SummarizeDirectiveBinding,
        ModerateDirectiveBinding,
        GenerateChaptersDirectiveBinding,
        GenerateContextualTextDirectiveBinding,
        EditCaptionsDirectiveBinding,
        TranslateCaptionsDirectiveBinding,
        TranslateAudioDirectiveBinding,
        AskQuestionsDirectiveBinding,
        FindKeyMomentsDirectiveBinding,
        GenerateEngagementInsightsDirectiveBinding,
        GeneratePremiumCaptionsDirectiveBinding,
        FindBestThumbnailsDirectiveBinding,
    ],
    PropertyInfo(discriminator="workflow"),
]
