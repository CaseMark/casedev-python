# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ...._models import BaseModel

__all__ = ["JobRetrieveResponse", "Document", "Result", "ResultTranslation", "Usage"]


class Document(BaseModel):
    """Document jobs only"""

    download_url: Optional[str] = FieldInfo(alias="downloadUrl", default=None)
    """GET this URL for the translated file once the job completes"""

    filename: Optional[str] = None

    mime_type: Optional[str] = FieldInfo(alias="mimeType", default=None)

    output_filename: Optional[str] = FieldInfo(alias="outputFilename", default=None)

    output_mime_type: Optional[str] = FieldInfo(alias="outputMimeType", default=None)

    output_size_bytes: Optional[int] = FieldInfo(alias="outputSizeBytes", default=None)


class ResultTranslation(BaseModel):
    detected_source_language: Optional[str] = FieldInfo(alias="detectedSourceLanguage", default=None)

    model: Optional[str] = None

    translated_text: Optional[str] = FieldInfo(alias="translatedText", default=None)


class Result(BaseModel):
    """Text jobs only.

    Contains translations in input order once completed, otherwise null.
    """

    translations: Optional[List[ResultTranslation]] = None


class Usage(BaseModel):
    completion_tokens: Optional[int] = FieldInfo(alias="completionTokens", default=None)

    google_characters: Optional[int] = FieldInfo(alias="googleCharacters", default=None)

    prompt_tokens: Optional[int] = FieldInfo(alias="promptTokens", default=None)

    total_tokens: Optional[int] = FieldInfo(alias="totalTokens", default=None)


class JobRetrieveResponse(BaseModel):
    id: str
    """Translation job ID"""

    created_at: datetime = FieldInfo(alias="createdAt")

    currency: Literal["USD"]

    engine: Literal["interpres"]

    kind: Literal["text", "document"]

    status: Literal["queued", "processing", "completed", "failed"]

    target_language: str = FieldInfo(alias="targetLanguage")

    completed_at: Optional[datetime] = FieldInfo(alias="completedAt", default=None)

    cost: Optional[float] = None
    """Translation charge once completed. OCR is billed separately."""

    detected_source_language: Optional[str] = FieldInfo(alias="detectedSourceLanguage", default=None)

    document: Optional[Document] = None
    """Document jobs only"""

    error: Optional[str] = None

    result: Optional[Result] = None
    """Text jobs only.

    Contains translations in input order once completed, otherwise null.
    """

    source_language: Optional[str] = FieldInfo(alias="sourceLanguage", default=None)

    started_at: Optional[datetime] = FieldInfo(alias="startedAt", default=None)

    usage: Optional[Usage] = None
