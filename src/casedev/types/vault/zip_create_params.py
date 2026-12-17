# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ZipCreateParams", "Entry"]


class ZipCreateParams(TypedDict, total=False):
    entries: Required[Iterable[Entry]]
    """Objects to include, in zip order. At most 100 GiB in total."""

    filename: Required[str]
    """Download name for the zip. ".zip" is added if missing."""

    idempotency_key: Required[Annotated[str, PropertyInfo(alias="Idempotency-Key")]]

    client_reference: Annotated[str, PropertyInfo(alias="clientReference")]
    """Your own reference, echoed in responses and webhooks."""


class Entry(TypedDict, total=False):
    object_id: Required[Annotated[str, PropertyInfo(alias="objectId")]]

    path: Required[str]
    """Path inside the zip, such as "Exhibits/Exhibit 1.pdf".

    Relative, unique ignoring case, without "." or ".." segments.
    """

    vault_id: Annotated[str, PropertyInfo(alias="vaultId")]
    """Vault holding the object, when it is another vault of your organization.

    Defaults to this vault. The zip is stored, signed and reported under this vault.
    """
