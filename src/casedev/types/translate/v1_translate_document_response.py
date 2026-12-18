# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["V1TranslateDocumentResponse"]


class V1TranslateDocumentResponse(BaseModel):
    id: str
    """Translation job ID"""

    engine: Literal["interpres"]
    """Translation engine"""

    status: Literal["queued"]
    """Initial job status"""

    status_url: str = FieldInfo(alias="statusUrl")
    """URL of the job status endpoint"""
