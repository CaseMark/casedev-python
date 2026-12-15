# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["SessionIndexParams"]


class SessionIndexParams(TypedDict, total=False):
    force_reindex: Annotated[bool, PropertyInfo(alias="forceReindex")]

    owner_key: Annotated[Optional[str], PropertyInfo(alias="ownerKey")]

    sync: bool

    tags: Optional[Dict[str, str]]
