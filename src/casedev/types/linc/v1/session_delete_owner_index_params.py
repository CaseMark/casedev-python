# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["SessionDeleteOwnerIndexParams"]


class SessionDeleteOwnerIndexParams(TypedDict, total=False):
    owner_key: Required[Annotated[str, PropertyInfo(alias="ownerKey")]]
    """Opaque ownerKey whose indexed chunks should be purged."""
