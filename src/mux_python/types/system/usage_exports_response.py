# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .usage_export import UsageExport
from .usage_exports_meta import UsageExportsMeta

__all__ = ["UsageExportsResponse"]


class UsageExportsResponse(BaseModel):
    data: List[UsageExport]

    meta: UsageExportsMeta
