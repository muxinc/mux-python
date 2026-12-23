# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ...._models import BaseModel
from ..job_error import JobError
from ..job_status import JobStatus
from ..job_resources import JobResources
from ..job_directive_context import JobDirectiveContext
from .generate_engagement_insights_job_outputs import GenerateEngagementInsightsJobOutputs
from .generate_engagement_insights_job_parameters import GenerateEngagementInsightsJobParameters

__all__ = ["GenerateEngagementInsightsJob"]


class GenerateEngagementInsightsJob(BaseModel):
    id: str
    """Unique job identifier."""

    created_at: int
    """Unix timestamp (seconds) when the job was created."""

    parameters: GenerateEngagementInsightsJobParameters

    status: JobStatus
    """Current job status."""

    units_consumed: int
    """Number of Mux AI units consumed by this job."""

    updated_at: int
    """Unix timestamp (seconds) of the job's last state transition (e.g.

    when it started processing or reached a terminal state).
    """

    workflow: Literal["generate-engagement-insights"]

    directive: Optional[JobDirectiveContext] = None
    """The directive run that dispatched this job.

    Absent for jobs created via direct API POST.
    """

    errors: Optional[List[JobError]] = None
    """Error details. Present when status is 'errored'."""

    outputs: Optional[GenerateEngagementInsightsJobOutputs] = None
    """Workflow results. Present when status is completed."""

    passthrough: Optional[str] = None
    """Arbitrary string supplied at creation, returned as-is."""

    resources: Optional[JobResources] = None
    """Related Mux resources linked to this job."""
