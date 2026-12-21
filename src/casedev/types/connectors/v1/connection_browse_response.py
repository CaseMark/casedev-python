# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["ConnectionBrowseResponse", "Item"]


class Item(BaseModel):
    id: Optional[str] = None

    browse_ref: Optional[object] = None

    container_id: Optional[str] = None

    description: Optional[str] = None

    import_ref: Optional[object] = None
    """Importable container root, when different from its browse reference."""

    kind: Optional[Literal["my_drive", "shared_drive", "matter", "site", "document_library", "folder", "file"]] = None

    mime_type: Optional[str] = None

    modified_at: Optional[str] = None

    name: Optional[str] = None

    open_ref: Optional[str] = None
    """Signed reference to this file for POST /connectors/v1/fetch.

    Null for folders and providers without single-file fetch. Pass it back exactly
    as received.
    """

    parent_ids: Optional[List[str]] = None

    path: Optional[str] = None

    size_bytes: Optional[int] = None


class ConnectionBrowseResponse(BaseModel):
    cursor: Optional[str] = None
    """Opaque handle for the next page, valid for one hour; null on the last page."""

    items: Optional[List[Item]] = None
