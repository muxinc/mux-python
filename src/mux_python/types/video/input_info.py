# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel
from .input_settings import InputSettings

__all__ = ["InputInfo", "File", "FileTrack"]


class FileTrack(BaseModel):
    type: str

    channels: Optional[int] = None

    duration: Optional[float] = None

    encoding: Optional[str] = None

    frame_rate: Optional[float] = None

    height: Optional[int] = None

    sample_rate: Optional[int] = None

    sample_size: Optional[int] = None

    width: Optional[int] = None


class File(BaseModel):
    container_format: Optional[str] = None

    tracks: Optional[List[FileTrack]] = None


class InputInfo(BaseModel):
    file: Optional[File] = None

    settings: Optional[InputSettings] = None
    """
    An array of objects that each describe an input file to be used to create the
    asset. As a shortcut, `input` can also be a string URL for a file when only one
    input file is used. See `input[].url` for requirements.
    """
