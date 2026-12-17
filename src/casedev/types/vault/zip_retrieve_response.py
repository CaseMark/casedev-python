# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["ZipRetrieveResponse", "Error"]


class Error(BaseModel):
    code: Optional[str] = None

    entry_index: Optional[int] = FieldInfo(alias="entryIndex", default=None)

    message: Optional[str] = None

    retryable: Optional[bool] = None


class ZipRetrieveResponse(BaseModel):
    id: Optional[str] = None

    client_reference: Optional[str] = FieldInfo(alias="clientReference", default=None)

    download_url: Optional[str] = FieldInfo(alias="downloadUrl", default=None)

    entry_count: Optional[int] = FieldInfo(alias="entryCount", default=None)

    error: Optional[Error] = None

    expires_at: Optional[datetime] = FieldInfo(alias="expiresAt", default=None)

    filename: Optional[str] = None

    sha256: Optional[str] = None

    size_bytes: Optional[int] = FieldInfo(alias="sizeBytes", default=None)

    source_bytes: Optional[int] = FieldInfo(alias="sourceBytes", default=None)

    status: Optional[Literal["queued", "processing", "completed", "failed", "expired"]] = None

    vault_id: Optional[str] = FieldInfo(alias="vaultId", default=None)
