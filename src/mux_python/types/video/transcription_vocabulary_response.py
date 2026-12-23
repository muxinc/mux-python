# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel
from .transcription_vocabulary import TranscriptionVocabulary

__all__ = ["TranscriptionVocabularyResponse"]


class TranscriptionVocabularyResponse(BaseModel):
    data: TranscriptionVocabulary
