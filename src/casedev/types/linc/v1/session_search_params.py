# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypedDict

from ...._types import SequenceNotStr
from ...._utils import PropertyInfo

__all__ = ["SessionSearchParams"]


class SessionSearchParams(TypedDict, total=False):
    query: Required[str]
    """Search query (concepts, ideas, decisions, or hard numbers)."""

    exclude_session_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="excludeSessionIds")]
    """Optional Linc session IDs to exclude (for example, the active session)."""

    max_chunks_per_session: Annotated[int, PropertyInfo(alias="maxChunksPerSession")]

    method: Literal["hybrid", "vector", "lexical"]

    owner_key: Annotated[str, PropertyInfo(alias="ownerKey")]
    """Optional opaque owner scope set at session creation."""

    session_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="sessionIds")]
    """Optional allowlist of Linc session IDs to search."""

    since: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Optional inclusive lower bound on chunk message timestamp (ISO-8601)."""

    tags: Dict[str, str]
    """Optional flat key-value tag filter (JSONB containment)."""

    top_k: Annotated[int, PropertyInfo(alias="topK")]

    until: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Optional inclusive upper bound on chunk message timestamp (ISO-8601)."""
