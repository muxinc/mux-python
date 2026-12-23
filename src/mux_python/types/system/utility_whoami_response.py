# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel

__all__ = ["UtilityWhoamiResponse"]


class UtilityWhoamiResponse(BaseModel):
    access_token_name: str

    environment_id: str

    environment_name: str

    environment_type: str

    organization_id: str

    organization_name: str

    permissions: List[str]
