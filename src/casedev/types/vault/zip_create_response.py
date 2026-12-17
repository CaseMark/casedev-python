# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["ZipCreateResponse"]


class ZipCreateResponse(BaseModel):
    id: Optional[str] = None

    client_reference: Optional[str] = FieldInfo(alias="clientReference", default=None)

    entry_count: Optional[int] = FieldInfo(alias="entryCount", default=None)

    status: Optional[Literal["queued", "processing", "completed", "failed", "expired"]] = None
