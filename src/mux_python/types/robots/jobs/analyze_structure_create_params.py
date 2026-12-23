# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .analyze_structure_job_parameters_param import AnalyzeStructureJobParametersParam

__all__ = ["AnalyzeStructureCreateParams"]


class AnalyzeStructureCreateParams(TypedDict, total=False):
    parameters: Required[AnalyzeStructureJobParametersParam]

    passthrough: str
    """Arbitrary string stored with the job and returned in responses.

    Useful for correlating jobs with your own systems.
    """
