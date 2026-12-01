# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict
from typing_extensions import Literal, Required, TypedDict

__all__ = ["V1ProcessParams", "Features", "FeaturesTables"]


class V1ProcessParams(TypedDict, total=False):
    document_url: Required[str]
    """
    HTTP(S) URL of the document to process, or the s3:// path of a vault object in
    your organization
    """

    callback_url: str
    """URL to receive completion webhook"""

    document_id: str
    """Optional custom document identifier"""

    engine: Literal["doctr", "paddleocr"]
    """OCR engine to use"""

    features: Features
    """Additional processing options"""

    result_bucket: str
    """No longer supported.

    Results are stored by Case.dev and fetched with the download endpoints; requests
    that set this field are rejected with 400.
    """

    result_prefix: str
    """No longer supported.

    Results are stored by Case.dev and fetched with the download endpoints; requests
    that set this field are rejected with 400.
    """


class FeaturesTables(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    """Extract tables as structured data"""

    format: Literal["csv", "json"]
    """Output format for extracted tables"""


class Features(TypedDict, total=False):
    """Additional processing options"""

    embed: Dict[str, object]
    """Generate searchable PDF with text layer"""

    forms: Dict[str, object]
    """Detect and extract form fields"""

    tables: FeaturesTables
    """Extract tables as structured data"""
