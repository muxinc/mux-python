# Robots

## Jobs

Types:

```python
from mux_python.types.robots import (
    JobDirectiveContext,
    JobError,
    JobResources,
    JobStatus,
    JobSummary,
    OutputSteeringScope,
    OutputSteeringTaxonomy,
    OutputSteeringTaxonomyValue,
    ReplacedTrackIDs,
    SlimlineAsset,
)
```

Methods:

- <code title="get /robots/v1/jobs">client.robots.jobs.<a href="./jobs/jobs.py">list</a>(\*\*<a href="../../types/robots/job_list_params.py">params</a>) -> <a href="../../types/robots/job_summary.py">SyncBasePage[JobSummary]</a></code>
- <code title="post /robots/v1/jobs/{JOB_ID}/cancel">client.robots.jobs.<a href="./jobs/jobs.py">cancel</a>(job_id) -> <a href="../../types/robots/job_summary.py">JobSummary</a></code>

### AnalyzeStructure

Types:

```python
from mux_python.types.robots.jobs import (
    AnalyzeStructureJob,
    AnalyzeStructureJobOutputs,
    AnalyzeStructureJobParameters,
    AnalyzeStructureOutputSteering,
)
```

Methods:

- <code title="post /robots/v1/jobs/analyze-structure">client.robots.jobs.analyze_structure.<a href="./jobs/analyze_structure.py">create</a>(\*\*<a href="../../types/robots/jobs/analyze_structure_create_params.py">params</a>) -> <a href="../../types/robots/jobs/analyze_structure_job.py">AnalyzeStructureJob</a></code>
- <code title="get /robots/v1/jobs/analyze-structure/{JOB_ID}">client.robots.jobs.analyze_structure.<a href="./jobs/analyze_structure.py">retrieve</a>(job_id) -> <a href="../../types/robots/jobs/analyze_structure_job.py">AnalyzeStructureJob</a></code>

### AskQuestions

Types:

```python
from mux_python.types.robots.jobs import (
    AskQuestionsJob,
    AskQuestionsJobOutputs,
    AskQuestionsJobParameters,
    AskQuestionsOutputSteering,
)
```

Methods:

- <code title="post /robots/v1/jobs/ask-questions">client.robots.jobs.ask_questions.<a href="./jobs/ask_questions.py">create</a>(\*\*<a href="../../types/robots/jobs/ask_question_create_params.py">params</a>) -> <a href="../../types/robots/jobs/ask_questions_job.py">AskQuestionsJob</a></code>
- <code title="get /robots/v1/jobs/ask-questions/{JOB_ID}">client.robots.jobs.ask_questions.<a href="./jobs/ask_questions.py">retrieve</a>(job_id) -> <a href="../../types/robots/jobs/ask_questions_job.py">AskQuestionsJob</a></code>

### GenerateChapters

Types:

```python
from mux_python.types.robots.jobs import (
    GenerateChaptersJob,
    GenerateChaptersJobOutputs,
    GenerateChaptersJobParameters,
    GenerateChaptersOutputSteering,
)
```

Methods:

- <code title="post /robots/v1/jobs/generate-chapters">client.robots.jobs.generate_chapters.<a href="./jobs/generate_chapters.py">create</a>(\*\*<a href="../../types/robots/jobs/generate_chapter_create_params.py">params</a>) -> <a href="../../types/robots/jobs/generate_chapters_job.py">GenerateChaptersJob</a></code>
- <code title="get /robots/v1/jobs/generate-chapters/{JOB_ID}">client.robots.jobs.generate_chapters.<a href="./jobs/generate_chapters.py">retrieve</a>(job_id) -> <a href="../../types/robots/jobs/generate_chapters_job.py">GenerateChaptersJob</a></code>

### FindKeyMoments

Types:

```python
from mux_python.types.robots.jobs import (
    FindKeyMomentsJob,
    FindKeyMomentsJobOutputs,
    FindKeyMomentsJobParameters,
    FindKeyMomentsOutputSteering,
    FindKeyMomentsTargetDuration,
)
```

Methods:

- <code title="post /robots/v1/jobs/find-key-moments">client.robots.jobs.find_key_moments.<a href="./jobs/find_key_moments.py">create</a>(\*\*<a href="../../types/robots/jobs/find_key_moment_create_params.py">params</a>) -> <a href="../../types/robots/jobs/find_key_moments_job.py">FindKeyMomentsJob</a></code>
- <code title="get /robots/v1/jobs/find-key-moments/{JOB_ID}">client.robots.jobs.find_key_moments.<a href="./jobs/find_key_moments.py">retrieve</a>(job_id) -> <a href="../../types/robots/jobs/find_key_moments_job.py">FindKeyMomentsJob</a></code>

### Moderate

Types:

```python
from mux_python.types.robots.jobs import (
    ActionOnFlagged,
    ModerateJob,
    ModerateJobOutputs,
    ModerateJobParameters,
    ModerateOutputSteering,
)
```

Methods:

- <code title="post /robots/v1/jobs/moderate">client.robots.jobs.moderate.<a href="./jobs/moderate.py">create</a>(\*\*<a href="../../types/robots/jobs/moderate_create_params.py">params</a>) -> <a href="../../types/robots/jobs/moderate_job.py">ModerateJob</a></code>
- <code title="get /robots/v1/jobs/moderate/{JOB_ID}">client.robots.jobs.moderate.<a href="./jobs/moderate.py">retrieve</a>(job_id) -> <a href="../../types/robots/jobs/moderate_job.py">ModerateJob</a></code>

### Summarize

Types:

```python
from mux_python.types.robots.jobs import (
    SummarizeJob,
    SummarizeJobOutputs,
    SummarizeJobParameters,
    SummarizeOutputSteering,
    SummaryTagTaxonomy,
)
```

Methods:

- <code title="post /robots/v1/jobs/summarize">client.robots.jobs.summarize.<a href="./jobs/summarize.py">create</a>(\*\*<a href="../../types/robots/jobs/summarize_create_params.py">params</a>) -> <a href="../../types/robots/jobs/summarize_job.py">SummarizeJob</a></code>
- <code title="get /robots/v1/jobs/summarize/{JOB_ID}">client.robots.jobs.summarize.<a href="./jobs/summarize.py">retrieve</a>(job_id) -> <a href="../../types/robots/jobs/summarize_job.py">SummarizeJob</a></code>

### TranslateCaptions

Types:

```python
from mux_python.types.robots.jobs import (
    TranslateCaptionsJob,
    TranslateCaptionsJobOutputs,
    TranslateCaptionsJobParameters,
    TranslateCaptionsReplaceExistingTracks,
)
```

Methods:

- <code title="post /robots/v1/jobs/translate-captions">client.robots.jobs.translate_captions.<a href="./jobs/translate_captions.py">create</a>(\*\*<a href="../../types/robots/jobs/translate_caption_create_params.py">params</a>) -> <a href="../../types/robots/jobs/translate_captions_job.py">TranslateCaptionsJob</a></code>
- <code title="get /robots/v1/jobs/translate-captions/{JOB_ID}">client.robots.jobs.translate_captions.<a href="./jobs/translate_captions.py">retrieve</a>(job_id) -> <a href="../../types/robots/jobs/translate_captions_job.py">TranslateCaptionsJob</a></code>

### EditCaptions

Types:

```python
from mux_python.types.robots.jobs import (
    EditCaptionsJob,
    EditCaptionsJobOutputs,
    EditCaptionsJobParameters,
    EditCaptionsSpeakerReplacement,
)
```

Methods:

- <code title="post /robots/v1/jobs/edit-captions">client.robots.jobs.edit_captions.<a href="./jobs/edit_captions.py">create</a>(\*\*<a href="../../types/robots/jobs/edit_caption_create_params.py">params</a>) -> <a href="../../types/robots/jobs/edit_captions_job.py">EditCaptionsJob</a></code>
- <code title="get /robots/v1/jobs/edit-captions/{JOB_ID}">client.robots.jobs.edit_captions.<a href="./jobs/edit_captions.py">retrieve</a>(job_id) -> <a href="../../types/robots/jobs/edit_captions_job.py">EditCaptionsJob</a></code>

### FindBestThumbnails

Types:

```python
from mux_python.types.robots.jobs import (
    FindBestThumbnailsJob,
    FindBestThumbnailsJobOutputs,
    FindBestThumbnailsJobParameters,
    FindBestThumbnailsOutputSteering,
)
```

Methods:

- <code title="post /robots/v1/jobs/find-best-thumbnails">client.robots.jobs.find_best_thumbnails.<a href="./jobs/find_best_thumbnails.py">create</a>(\*\*<a href="../../types/robots/jobs/find_best_thumbnail_create_params.py">params</a>) -> <a href="../../types/robots/jobs/find_best_thumbnails_job.py">FindBestThumbnailsJob</a></code>
- <code title="get /robots/v1/jobs/find-best-thumbnails/{JOB_ID}">client.robots.jobs.find_best_thumbnails.<a href="./jobs/find_best_thumbnails.py">retrieve</a>(job_id) -> <a href="../../types/robots/jobs/find_best_thumbnails_job.py">FindBestThumbnailsJob</a></code>

### GenerateContextualText

Types:

```python
from mux_python.types.robots.jobs import (
    GenerateContextualTextArtifact,
    GenerateContextualTextCharacterMaxLength,
    GenerateContextualTextJob,
    GenerateContextualTextJobOutputs,
    GenerateContextualTextJobParameters,
    GenerateContextualTextOutputSteering,
    GenerateContextualTextVariant,
    GenerateContextualTextWordMaxLength,
)
```

Methods:

- <code title="post /robots/v1/jobs/generate-contextual-text">client.robots.jobs.generate_contextual_text.<a href="./jobs/generate_contextual_text.py">create</a>(\*\*<a href="../../types/robots/jobs/generate_contextual_text_create_params.py">params</a>) -> <a href="../../types/robots/jobs/generate_contextual_text_job.py">GenerateContextualTextJob</a></code>
- <code title="get /robots/v1/jobs/generate-contextual-text/{JOB_ID}">client.robots.jobs.generate_contextual_text.<a href="./jobs/generate_contextual_text.py">retrieve</a>(job_id) -> <a href="../../types/robots/jobs/generate_contextual_text_job.py">GenerateContextualTextJob</a></code>

### GenerateEngagementInsights

Types:

```python
from mux_python.types.robots.jobs import (
    GenerateEngagementInsightsJob,
    GenerateEngagementInsightsJobOutputs,
    GenerateEngagementInsightsJobParameters,
)
```

Methods:

- <code title="post /robots/v1/jobs/generate-engagement-insights">client.robots.jobs.generate_engagement_insights.<a href="./jobs/generate_engagement_insights.py">create</a>(\*\*<a href="../../types/robots/jobs/generate_engagement_insight_create_params.py">params</a>) -> <a href="../../types/robots/jobs/generate_engagement_insights_job.py">GenerateEngagementInsightsJob</a></code>
- <code title="get /robots/v1/jobs/generate-engagement-insights/{JOB_ID}">client.robots.jobs.generate_engagement_insights.<a href="./jobs/generate_engagement_insights.py">retrieve</a>(job_id) -> <a href="../../types/robots/jobs/generate_engagement_insights_job.py">GenerateEngagementInsightsJob</a></code>

### GeneratePremiumCaptions

Types:

```python
from mux_python.types.robots.jobs import (
    GeneratePremiumCaptionsJob,
    GeneratePremiumCaptionsJobOutputs,
    GeneratePremiumCaptionsJobParameters,
    GeneratePremiumCaptionsReplaceExistingTracks,
)
```

Methods:

- <code title="post /robots/v1/jobs/generate-premium-captions">client.robots.jobs.generate_premium_captions.<a href="./jobs/generate_premium_captions.py">create</a>(\*\*<a href="../../types/robots/jobs/generate_premium_caption_create_params.py">params</a>) -> <a href="../../types/robots/jobs/generate_premium_captions_job.py">GeneratePremiumCaptionsJob</a></code>
- <code title="get /robots/v1/jobs/generate-premium-captions/{JOB_ID}">client.robots.jobs.generate_premium_captions.<a href="./jobs/generate_premium_captions.py">retrieve</a>(job_id) -> <a href="../../types/robots/jobs/generate_premium_captions_job.py">GeneratePremiumCaptionsJob</a></code>

### TranslateAudio

Types:

```python
from mux_python.types.robots.jobs import (
    TranslateAudioCaptions,
    TranslateAudioCaptionsReplaceExistingTracks,
    TranslateAudioJob,
    TranslateAudioJobOutputs,
    TranslateAudioJobParameters,
    TranslateAudioReplaceExistingTracks,
)
```

Methods:

- <code title="post /robots/v1/jobs/translate-audio">client.robots.jobs.translate_audio.<a href="./jobs/translate_audio.py">create</a>(\*\*<a href="../../types/robots/jobs/translate_audio_create_params.py">params</a>) -> <a href="../../types/robots/jobs/translate_audio_job.py">TranslateAudioJob</a></code>
- <code title="get /robots/v1/jobs/translate-audio/{JOB_ID}">client.robots.jobs.translate_audio.<a href="./jobs/translate_audio.py">retrieve</a>(job_id) -> <a href="../../types/robots/jobs/translate_audio_job.py">TranslateAudioJob</a></code>

## Directives

Types:

```python
from mux_python.types.robots import (
    Directive,
    DirectiveAutomation,
    DirectiveBinding,
    DirectiveCondition,
    DirectiveConditionAnd,
    DirectiveConditionOr,
    DirectiveLinks,
    DirectiveNumberPredicate,
    DirectiveSelfLink,
    DirectiveShotsResource,
    DirectiveStringPredicate,
    DirectiveSubject,
    DirectiveTrackResource,
    DirectiveListResponse,
)
```

Methods:

- <code title="post /robots/v1/directives">client.robots.directives.<a href="./directives/directives.py">create</a>(\*\*<a href="../../types/robots/directive_create_params.py">params</a>) -> <a href="../../types/robots/directive.py">Directive</a></code>
- <code title="get /robots/v1/directives/{DIRECTIVE_ID}">client.robots.directives.<a href="./directives/directives.py">retrieve</a>(directive_id) -> <a href="../../types/robots/directive.py">Directive</a></code>
- <code title="patch /robots/v1/directives/{DIRECTIVE_ID}">client.robots.directives.<a href="./directives/directives.py">update</a>(directive_id, \*\*<a href="../../types/robots/directive_update_params.py">params</a>) -> <a href="../../types/robots/directive.py">Directive</a></code>
- <code title="get /robots/v1/directives">client.robots.directives.<a href="./directives/directives.py">list</a>(\*\*<a href="../../types/robots/directive_list_params.py">params</a>) -> <a href="../../types/robots/directive_list_response.py">SyncBasePage[DirectiveListResponse]</a></code>
- <code title="delete /robots/v1/directives/{DIRECTIVE_ID}">client.robots.directives.<a href="./directives/directives.py">delete</a>(directive_id) -> None</code>

### Runs

Types:

```python
from mux_python.types.robots.directives import (
    DirectiveNodeState,
    DirectiveRun,
    DirectiveRunTriggerSource,
)
```

Methods:

- <code title="post /robots/v1/directives/{DIRECTIVE_ID}/runs">client.robots.directives.runs.<a href="./directives/runs.py">create</a>(directive_id, \*\*<a href="../../types/robots/directives/run_create_params.py">params</a>) -> <a href="../../types/robots/directives/directive_run.py">DirectiveRun</a></code>
- <code title="get /robots/v1/directives/{DIRECTIVE_ID}/runs/{RUN_ID}">client.robots.directives.runs.<a href="./directives/runs.py">retrieve</a>(directive_id, run_id) -> <a href="../../types/robots/directives/directive_run.py">DirectiveRun</a></code>
- <code title="get /robots/v1/directives/{DIRECTIVE_ID}/runs">client.robots.directives.runs.<a href="./directives/runs.py">list</a>(directive_id, \*\*<a href="../../types/robots/directives/run_list_params.py">params</a>) -> <a href="../../types/robots/directives/directive_run.py">SyncBasePage[DirectiveRun]</a></code>
