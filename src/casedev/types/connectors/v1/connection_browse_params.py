# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["ConnectionBrowseParams"]


class ConnectionBrowseParams(TypedDict, total=False):
    container: str
    """Container id to list, or the container containing parent"""

    cursor: str
    """
    The cursor from the previous page of this listing, passed back exactly as
    received. Cursors expire after an hour; an expired or mismatched cursor returns
    400 invalid_cursor.
    """

    page_size: int

    parent: str
    """Folder id to list"""

    query: str
    """Optional provider-supported search text"""

    site: str
    """Site id to list"""

    x_case_connector_subject: Annotated[str, PropertyInfo(alias="x-case-connector-subject")]
