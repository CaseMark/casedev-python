# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ObjectCreatePresignedURLParams"]


class ObjectCreatePresignedURLParams(TypedDict, total=False):
    id: Required[str]

    content_disposition: Annotated[str, PropertyInfo(alias="contentDisposition")]
    """Content-Disposition the S3 response carries for GET (e.g.

    `attachment; filename="report.pdf"`), so browsers save the file instead of
    opening it. GET only.
    """

    content_type: Annotated[str, PropertyInfo(alias="contentType")]
    """Content type for PUT operations (optional, defaults to object's content type)"""

    expires_in: Annotated[int, PropertyInfo(alias="expiresIn")]
    """URL expiration time in seconds (1 minute to 7 days)"""

    operation: Literal["GET", "PUT", "DELETE", "HEAD"]
    """The S3 operation to generate URL for"""

    size_bytes: Annotated[int, PropertyInfo(alias="sizeBytes")]
    """File size in bytes (optional, max 5GB for single PUT uploads).

    When provided for PUT operations, enforces exact file size at S3 level.
    """

    variant: Literal["original", "view"]
    """Which file to sign for GET and HEAD.

    'view' returns the PDF's fast-opening viewing copy when it has one, and the
    original otherwise. Use it only to display a PDF; downloads and exports should
    use the original.
    """
