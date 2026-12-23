# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel
from .utility_whoami_response import UtilityWhoamiResponse

__all__ = ["WhoamiResponse"]


class WhoamiResponse(BaseModel):
    data: UtilityWhoamiResponse
