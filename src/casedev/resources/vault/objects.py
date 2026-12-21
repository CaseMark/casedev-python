# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable, Optional
from typing_extensions import Literal, overload

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, required_args, maybe_transform, strip_not_given, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    BinaryAPIResponse,
    AsyncBinaryAPIResponse,
    StreamedBinaryAPIResponse,
    AsyncStreamedBinaryAPIResponse,
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    to_custom_raw_response_wrapper,
    async_to_streamed_response_wrapper,
    to_custom_streamed_response_wrapper,
    async_to_custom_raw_response_wrapper,
    async_to_custom_streamed_response_wrapper,
)
from ...types.vault import (
    object_list_params,
    object_move_params,
    object_merge_params,
    object_append_params,
    object_delete_params,
    object_to_pdf_params,
    object_update_params,
    object_download_params,
    object_organize_params,
    object_get_pages_params,
    object_get_chunks_params,
    object_get_ocr_words_params,
    object_create_presigned_url_params,
)
from ..._base_client import make_request_options
from ...types.vault.object_list_response import ObjectListResponse
from ...types.vault.object_move_response import ObjectMoveResponse
from ...types.vault.object_merge_response import ObjectMergeResponse
from ...types.vault.object_append_response import ObjectAppendResponse
from ...types.vault.object_delete_response import ObjectDeleteResponse
from ...types.vault.object_update_response import ObjectUpdateResponse
from ...types.vault.object_get_text_response import ObjectGetTextResponse
from ...types.vault.object_organize_response import ObjectOrganizeResponse
from ...types.vault.object_retrieve_response import ObjectRetrieveResponse
from ...types.vault.object_get_pages_response import ObjectGetPagesResponse
from ...types.vault.object_get_chunks_response import ObjectGetChunksResponse
from ...types.vault.object_get_ocr_words_response import ObjectGetOcrWordsResponse
from ...types.vault.object_create_presigned_url_response import ObjectCreatePresignedURLResponse

__all__ = ["ObjectsResource", "AsyncObjectsResource"]


class ObjectsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ObjectsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/CaseMark/casedev-python#accessing-raw-response-data-eg-headers
        """
        return ObjectsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ObjectsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/CaseMark/casedev-python#with_streaming_response
        """
        return ObjectsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        object_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectRetrieveResponse:
        """
        Retrieves metadata for a specific document in a vault and generates a temporary
        download URL. The download URL expires after 1 hour for security. This endpoint
        also updates the file size if it wasn't previously calculated.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return self._get(
            path_template("/vault/{id}/objects/{object_id}", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectRetrieveResponse,
        )

    def update(
        self,
        object_id: str,
        *,
        id: str,
        filename: str | Omit = omit,
        metadata: object | Omit = omit,
        path: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectUpdateResponse:
        """Update a document's filename, folder path, or metadata.

        Use this to rename files
        or organize them into virtual folders. The path is a folder, not a complete file
        path, and is stored separately from the filename.

        Args:
          filename: New filename for the document (affects display name and downloads)

          metadata: Additional metadata to merge with existing metadata

          path: Folder path, excluding the filename, for hierarchy preservation (e.g.,
              '/Discovery/Depositions'). Set to null or empty string to remove.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return self._patch(
            path_template("/vault/{id}/objects/{object_id}", id=id, object_id=object_id),
            body=maybe_transform(
                {
                    "filename": filename,
                    "metadata": metadata,
                    "path": path,
                },
                object_update_params.ObjectUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectUpdateResponse,
        )

    def list(
        self,
        id: str,
        *,
        cursor: str | Omit = omit,
        file_origin: str | Omit = omit,
        include_totals: bool | Omit = omit,
        include_unconfirmed: bool | Omit = omit,
        limit: int | Omit = omit,
        query: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectListResponse:
        """
        Retrieve the objects stored in a specific vault, oldest first, including
        document metadata, ingestion status, and processing statistics. Pass `limit` to
        page through large vaults: when `pagination.has_more` is true, the response is
        incomplete and `pagination.next_cursor` fetches the rest.

        Args:
          cursor: Opaque continuation cursor from `pagination.next_cursor` of the previous page.
              Must be replayed with the same API key scope and the same `query`, `file_origin`
              and `includeUnconfirmed` values that produced it.

          file_origin: JSON-encoded provenance object used as a partial match. For example,
              {"provider":"clio"} returns objects whose file_origin contains that value.

          include_totals: When `true`, adds `totals` covering every object matching the filters, not just
              this page. Request it once per filter change rather than on every page.

          include_unconfirmed: Include placeholders for uploads that were never completed (awaiting_upload) or
              were cancelled (aborted). Excluded by default.

          limit: Objects per page (1-200). Omit to receive every object. Supplying a cursor
              without a limit uses 50.

          query: Case-insensitive substring match on the filename.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/vault/{id}/objects", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "file_origin": file_origin,
                        "include_totals": include_totals,
                        "include_unconfirmed": include_unconfirmed,
                        "limit": limit,
                        "query": query,
                    },
                    object_list_params.ObjectListParams,
                ),
            ),
            cast_to=ObjectListResponse,
        )

    def delete(
        self,
        object_id: str,
        *,
        id: str,
        force: Literal["true"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectDeleteResponse:
        """
        Permanently deletes a document from the vault including all associated vectors,
        chunks, graph data, and the original file. This operation cannot be undone.

        Args:
          force: Force delete a stuck document that is still in 'processing' state. Use this if a
              document got stuck during ingestion (e.g., OCR timeout).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return self._delete(
            path_template("/vault/{id}/objects/{object_id}", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"force": force}, object_delete_params.ObjectDeleteParams),
            ),
            cast_to=ObjectDeleteResponse,
        )

    def append(
        self,
        object_id: str,
        *,
        id: str,
        append_object_ids: SequenceNotStr[str],
        back_links: bool | Omit = omit,
        back_links_text: str | Omit = omit,
        bates: object_append_params.Bates | Omit = omit,
        client_reference: str | Omit = omit,
        mode: Literal["sync", "async"] | Omit = omit,
        rewrite_links: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectAppendResponse:
        """
        Merges one or more PDF vault objects onto the end of an existing PDF vault
        object. Sync mode is the default and overwrites the target in place before
        returning. Async mode returns 202 immediately and reports completion through
        vault.object.append webhooks. Optionally rewrites citation links in the original
        target into internal PDF jumps and adds back links on appended pages. The target
        object’s ingestion state is not affected; appended pages are not searchable.

        Args:
          append_object_ids: Vault object IDs whose pages will be appended onto the target object, in order.
              Must not include the target object itself. Sync mode accepts at most 20; async
              mode accepts at most 1000.

          back_links: Adds back links on appended pages

          back_links_text: Label text for the back link. Used only when backLinks is true and rendered
              centered at the bottom of each appended page.

          bates: Optional Bates stamping for appended source PDFs. Numbering is deterministic
              across appendObjectIds order and does not stamp the target report pages.

          client_reference: Caller-provided correlation value returned in async responses and webhooks.

          mode: Use async to return immediately and receive completion through
              vault.object.append webhooks.

          rewrite_links: When true, rewrites links in the target object to internal PDF jumps when the
              URL contains exactly one appended object ID as a standalone query parameter
              value or decoded path segment.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            path_template("/vault/{id}/objects/{object_id}/append", id=id, object_id=object_id),
            body=maybe_transform(
                {
                    "append_object_ids": append_object_ids,
                    "back_links": back_links,
                    "back_links_text": back_links_text,
                    "bates": bates,
                    "client_reference": client_reference,
                    "mode": mode,
                    "rewrite_links": rewrite_links,
                },
                object_append_params.ObjectAppendParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectAppendResponse,
        )

    def create_presigned_url(
        self,
        object_id: str,
        *,
        id: str,
        content_disposition: str | Omit = omit,
        content_type: str | Omit = omit,
        expires_in: int | Omit = omit,
        operation: Literal["GET", "PUT", "DELETE", "HEAD"] | Omit = omit,
        size_bytes: int | Omit = omit,
        variant: Literal["original", "view"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectCreatePresignedURLResponse:
        """
        Generate presigned URLs for direct S3 operations (GET, PUT, DELETE, HEAD) on
        vault objects. This allows secure, time-limited access to files without proxying
        through the API. Essential for large document uploads/downloads in legal
        workflows.

        Args:
          content_disposition: Content-Disposition the S3 response carries for GET (e.g.
              `attachment; filename="report.pdf"`), so browsers save the file instead of
              opening it. GET only.

          content_type: Content type for PUT operations (optional, defaults to object's content type)

          expires_in: URL expiration time in seconds (1 minute to 7 days)

          operation: The S3 operation to generate URL for

          size_bytes: File size in bytes (optional, max 5GB for single PUT uploads). When provided for
              PUT operations, enforces exact file size at S3 level.

          variant: Which file to sign for GET and HEAD. 'view' returns the PDF's fast-opening
              viewing copy when it has one, and the original otherwise. Use it only to display
              a PDF; downloads and exports should use the original.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return self._post(
            path_template("/vault/{id}/objects/{object_id}/presigned-url", id=id, object_id=object_id),
            body=maybe_transform(
                {
                    "content_disposition": content_disposition,
                    "content_type": content_type,
                    "expires_in": expires_in,
                    "operation": operation,
                    "size_bytes": size_bytes,
                    "variant": variant,
                },
                object_create_presigned_url_params.ObjectCreatePresignedURLParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectCreatePresignedURLResponse,
        )

    def download(
        self,
        object_id: str,
        *,
        id: str,
        format: Literal["original", "pdf"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        """
        Downloads a file from a vault by redirecting to a short-lived presigned S3 URL.
        Useful for retrieving contracts, depositions, case files, and other legal
        documents stored in your vault. With format=pdf, a spreadsheet or presentation
        downloads as its PDF version (see POST /vault/{id}/objects/{objectId}/pdf); a
        PDF downloads as usual.

        Args:
          format: original (default) returns the file as uploaded. pdf returns a spreadsheet's PDF
              version, or a PDF as usual.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        extra_headers = {"Accept": "application/octet-stream", **(extra_headers or {})}
        return self._get(
            path_template("/vault/{id}/objects/{object_id}/download", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"format": format}, object_download_params.ObjectDownloadParams),
            ),
            cast_to=BinaryAPIResponse,
        )

    def get_chunks(
        self,
        object_id: str,
        *,
        id: str,
        end: int | Omit = omit,
        start: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectGetChunksResponse:
        """Retrieves full extracted chunk text for a processed vault object.

        Use this after
        search when a truncated preview is not enough and you need the exact chunk text
        or adjacent chunks for surrounding context such as tables, exhibit lists, or
        multi-part passages.

        Args:
          end: The last chunk index to return (inclusive). If omitted, only the `start` chunk
              is returned. Ranges are limited to 10 chunks.

          start: The first chunk index to return (0-based). Defaults to 0.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return self._get(
            path_template("/vault/{id}/objects/{object_id}/chunks", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "end": end,
                        "start": start,
                    },
                    object_get_chunks_params.ObjectGetChunksParams,
                ),
            ),
            cast_to=ObjectGetChunksResponse,
        )

    def get_ocr_words(
        self,
        object_id: str,
        *,
        id: str,
        page: int | Omit = omit,
        word_end: int | Omit = omit,
        word_start: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectGetOcrWordsResponse:
        """Retrieves word-level OCR bounding box data for a processed PDF document.

        Each
        word includes its text, normalized bounding box coordinates (0-1 range),
        confidence score, and global word index. Use this data to highlight specific
        text ranges in a PDF viewer based on word indices from search results.

        Args:
          page: Filter to a specific page number (1-indexed). If omitted, returns all pages.

          word_end: Filter to words ending at this index (inclusive). Useful for retrieving words
              for a specific chunk.

          word_start: Filter to words starting at this index (inclusive). Useful for retrieving words
              for a specific chunk.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return self._get(
            path_template("/vault/{id}/objects/{object_id}/ocr-words", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page": page,
                        "word_end": word_end,
                        "word_start": word_start,
                    },
                    object_get_ocr_words_params.ObjectGetOcrWordsParams,
                ),
            ),
            cast_to=ObjectGetOcrWordsResponse,
        )

    def get_pages(
        self,
        object_id: str,
        *,
        id: str,
        end: int | Omit = omit,
        start: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectGetPagesResponse:
        """Retrieves the raw text of a processed vault object split by page.

        The object
        must have completed ingestion before pages can be retrieved — for PDFs this
        requires the OCR pipeline to have finished writing the per-page sidecar, so
        freshly uploaded PDFs return 400 with the current `ingestionStatus` until
        processing completes. For PDFs this returns the per-page OCR text. For plain
        text files (txt, md, source code, court reporter transcripts) the text is split
        using right-aligned page-number markers when present (preserving the original
        document numbering, including continuations like Volume 2 starting at page 234),
        falling back to form-feed (\f) page-break characters, and finally a single page
        if neither signal is present. Use the optional `start` and `end` query
        parameters to fetch a specific inclusive page range. Pages with no text are
        omitted.

        Args:
          end: Last page to return (inclusive, 1-indexed). If omitted, returns through the last
              page with text.

          start: First page to return (inclusive, 1-indexed). If omitted, starts at the first
              page with text.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return self._get(
            path_template("/vault/{id}/objects/{object_id}/pages", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "end": end,
                        "start": start,
                    },
                    object_get_pages_params.ObjectGetPagesParams,
                ),
            ),
            cast_to=ObjectGetPagesResponse,
        )

    def get_text(
        self,
        object_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectGetTextResponse:
        """
        Retrieves the full extracted text content from a processed vault object,
        page-numbered (--- Page N --- markers) when the source document is paginated.
        Useful for document review, analysis, or export. The object must have completed
        processing before text can be retrieved.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return self._get(
            path_template("/vault/{id}/objects/{object_id}/text", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectGetTextResponse,
        )

    def merge(
        self,
        id: str,
        *,
        filename: str,
        source_object_ids: SequenceNotStr[str],
        source_rendition: Literal["original", "searchable_pdf"],
        idempotency_key: str,
        bates: object_merge_params.Bates | Omit = omit,
        client_reference: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectMergeResponse:
        """Starts an asynchronous merge that creates a new PDF vault object.

        Source objects
        are unchanged. Missing searchable PDF renditions are generated on demand before
        combining. Completion is reported through vault.object.merge webhooks.

        Args:
          filename: Output PDF filename

          source_object_ids: Source object IDs in output order

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Idempotency-Key": idempotency_key, **(extra_headers or {})}
        return self._post(
            path_template("/vault/{id}/objects/merge", id=id),
            body=maybe_transform(
                {
                    "filename": filename,
                    "source_object_ids": source_object_ids,
                    "source_rendition": source_rendition,
                    "bates": bates,
                    "client_reference": client_reference,
                },
                object_merge_params.ObjectMergeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectMergeResponse,
        )

    def move(
        self,
        id: str,
        *,
        destination_vault_id: str,
        mode: Literal["move", "copy"],
        object_ids: SequenceNotStr[str],
        idempotency_key: str,
        path: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectMoveResponse:
        """
        Copies storage and search data without downloading the file through the client.
        Moves preserve object IDs; copies return new IDs. Extracted ZIP children travel
        with their parent. Retry failed objects with the same Idempotency-Key;
        successful objects are replayed without transfer. Object ID order does not
        affect the key.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Idempotency-Key": idempotency_key, **(extra_headers or {})}
        return self._post(
            path_template("/vault/{id}/objects/move", id=id),
            body=maybe_transform(
                {
                    "destination_vault_id": destination_vault_id,
                    "mode": mode,
                    "object_ids": object_ids,
                    "path": path,
                },
                object_move_params.ObjectMoveParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectMoveResponse,
        )

    @overload
    def organize(
        self,
        id: str,
        *,
        object_ids: SequenceNotStr[str],
        path: str,
        expected_paths: Dict[str, str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectOrganizeResponse:
        """Atomically moves up to 500 files to a folder.

        Authoritative transcription
        results follow source media. Selecting a transcription result requires selecting
        its source media too. Source and destination folders remain durable even when
        empty. Metadata only; requires vault-wide write access and vault ownership.

        Args:
          expected_paths: Optional current folder preconditions for the supplied object IDs only.
              Automatically included transcription results do not require entries; supplied
              result entries are checked.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def organize(
        self,
        id: str,
        *,
        moves: Iterable[object_organize_params.Variant1Move],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectOrganizeResponse:
        """Atomically moves up to 500 files to a folder.

        Authoritative transcription
        results follow source media. Selecting a transcription result requires selecting
        its source media too. Source and destination folders remain durable even when
        empty. Metadata only; requires vault-wide write access and vault ownership.

        Args:
          moves: Restore confirmed move receipts with optimistic concurrency checks. Include
              every receipt for each media/transcription family. Cannot combine with objectIds
              or path.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["object_ids", "path"], ["moves"])
    def organize(
        self,
        id: str,
        *,
        object_ids: SequenceNotStr[str] | Omit = omit,
        path: str | Omit = omit,
        expected_paths: Dict[str, str] | Omit = omit,
        moves: Iterable[object_organize_params.Variant1Move] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectOrganizeResponse:
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/vault/{id}/objects/organize", id=id),
            body=maybe_transform(
                {
                    "object_ids": object_ids,
                    "path": path,
                    "expected_paths": expected_paths,
                    "moves": moves,
                },
                object_organize_params.ObjectOrganizeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectOrganizeResponse,
        )

    def to_pdf(
        self,
        object_id: str,
        *,
        id: str,
        force: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Starts making the PDF version of a spreadsheet (.xlsx, .xlsm, .xlsb, .xls, .ods,
        .numbers, .csv, .tsv), presentation (.pptx, .pptm, .ppt, .odp) or Word document
        (.docx, .docm, .doc, .rtf, .odt). Spreadsheets and presentations get one
        automatically when ingested. Word documents get one only on request. You can
        also request a PDF for objects stored without ingestion. Use force=true to
        remake a completed PDF. Each visible sheet prints on landscape Letter at 100%
        scale, down the rows and then across the columns, with no repeated header rows.
        Hidden sheets, rows and columns are left out and listed. A presentation prints
        one page per visible slide at the slide's own size, without speaker notes.
        Hidden slides are left out, and `sheets` is empty. A Word document prints every
        page at its own page size, without comments. Its `sheets` list is empty and
        nothing is skipped. The PDF is a copy. The object, its text and its search index
        are unchanged. Completion is reported through vault.object.pdf.completed or
        vault.object.pdf.failed. Download it with GET
        /vault/{id}/objects/{objectId}/download?format=pdf.

        Args:
          force: Make the PDF version again even when one is ready

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/vault/{id}/objects/{object_id}/pdf", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"force": force}, object_to_pdf_params.ObjectToPdfParams),
            ),
            cast_to=NoneType,
        )


class AsyncObjectsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncObjectsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/CaseMark/casedev-python#accessing-raw-response-data-eg-headers
        """
        return AsyncObjectsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncObjectsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/CaseMark/casedev-python#with_streaming_response
        """
        return AsyncObjectsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        object_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectRetrieveResponse:
        """
        Retrieves metadata for a specific document in a vault and generates a temporary
        download URL. The download URL expires after 1 hour for security. This endpoint
        also updates the file size if it wasn't previously calculated.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return await self._get(
            path_template("/vault/{id}/objects/{object_id}", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectRetrieveResponse,
        )

    async def update(
        self,
        object_id: str,
        *,
        id: str,
        filename: str | Omit = omit,
        metadata: object | Omit = omit,
        path: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectUpdateResponse:
        """Update a document's filename, folder path, or metadata.

        Use this to rename files
        or organize them into virtual folders. The path is a folder, not a complete file
        path, and is stored separately from the filename.

        Args:
          filename: New filename for the document (affects display name and downloads)

          metadata: Additional metadata to merge with existing metadata

          path: Folder path, excluding the filename, for hierarchy preservation (e.g.,
              '/Discovery/Depositions'). Set to null or empty string to remove.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return await self._patch(
            path_template("/vault/{id}/objects/{object_id}", id=id, object_id=object_id),
            body=await async_maybe_transform(
                {
                    "filename": filename,
                    "metadata": metadata,
                    "path": path,
                },
                object_update_params.ObjectUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectUpdateResponse,
        )

    async def list(
        self,
        id: str,
        *,
        cursor: str | Omit = omit,
        file_origin: str | Omit = omit,
        include_totals: bool | Omit = omit,
        include_unconfirmed: bool | Omit = omit,
        limit: int | Omit = omit,
        query: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectListResponse:
        """
        Retrieve the objects stored in a specific vault, oldest first, including
        document metadata, ingestion status, and processing statistics. Pass `limit` to
        page through large vaults: when `pagination.has_more` is true, the response is
        incomplete and `pagination.next_cursor` fetches the rest.

        Args:
          cursor: Opaque continuation cursor from `pagination.next_cursor` of the previous page.
              Must be replayed with the same API key scope and the same `query`, `file_origin`
              and `includeUnconfirmed` values that produced it.

          file_origin: JSON-encoded provenance object used as a partial match. For example,
              {"provider":"clio"} returns objects whose file_origin contains that value.

          include_totals: When `true`, adds `totals` covering every object matching the filters, not just
              this page. Request it once per filter change rather than on every page.

          include_unconfirmed: Include placeholders for uploads that were never completed (awaiting_upload) or
              were cancelled (aborted). Excluded by default.

          limit: Objects per page (1-200). Omit to receive every object. Supplying a cursor
              without a limit uses 50.

          query: Case-insensitive substring match on the filename.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/vault/{id}/objects", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cursor": cursor,
                        "file_origin": file_origin,
                        "include_totals": include_totals,
                        "include_unconfirmed": include_unconfirmed,
                        "limit": limit,
                        "query": query,
                    },
                    object_list_params.ObjectListParams,
                ),
            ),
            cast_to=ObjectListResponse,
        )

    async def delete(
        self,
        object_id: str,
        *,
        id: str,
        force: Literal["true"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectDeleteResponse:
        """
        Permanently deletes a document from the vault including all associated vectors,
        chunks, graph data, and the original file. This operation cannot be undone.

        Args:
          force: Force delete a stuck document that is still in 'processing' state. Use this if a
              document got stuck during ingestion (e.g., OCR timeout).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return await self._delete(
            path_template("/vault/{id}/objects/{object_id}", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"force": force}, object_delete_params.ObjectDeleteParams),
            ),
            cast_to=ObjectDeleteResponse,
        )

    async def append(
        self,
        object_id: str,
        *,
        id: str,
        append_object_ids: SequenceNotStr[str],
        back_links: bool | Omit = omit,
        back_links_text: str | Omit = omit,
        bates: object_append_params.Bates | Omit = omit,
        client_reference: str | Omit = omit,
        mode: Literal["sync", "async"] | Omit = omit,
        rewrite_links: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectAppendResponse:
        """
        Merges one or more PDF vault objects onto the end of an existing PDF vault
        object. Sync mode is the default and overwrites the target in place before
        returning. Async mode returns 202 immediately and reports completion through
        vault.object.append webhooks. Optionally rewrites citation links in the original
        target into internal PDF jumps and adds back links on appended pages. The target
        object’s ingestion state is not affected; appended pages are not searchable.

        Args:
          append_object_ids: Vault object IDs whose pages will be appended onto the target object, in order.
              Must not include the target object itself. Sync mode accepts at most 20; async
              mode accepts at most 1000.

          back_links: Adds back links on appended pages

          back_links_text: Label text for the back link. Used only when backLinks is true and rendered
              centered at the bottom of each appended page.

          bates: Optional Bates stamping for appended source PDFs. Numbering is deterministic
              across appendObjectIds order and does not stamp the target report pages.

          client_reference: Caller-provided correlation value returned in async responses and webhooks.

          mode: Use async to return immediately and receive completion through
              vault.object.append webhooks.

          rewrite_links: When true, rewrites links in the target object to internal PDF jumps when the
              URL contains exactly one appended object ID as a standalone query parameter
              value or decoded path segment.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            path_template("/vault/{id}/objects/{object_id}/append", id=id, object_id=object_id),
            body=await async_maybe_transform(
                {
                    "append_object_ids": append_object_ids,
                    "back_links": back_links,
                    "back_links_text": back_links_text,
                    "bates": bates,
                    "client_reference": client_reference,
                    "mode": mode,
                    "rewrite_links": rewrite_links,
                },
                object_append_params.ObjectAppendParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectAppendResponse,
        )

    async def create_presigned_url(
        self,
        object_id: str,
        *,
        id: str,
        content_disposition: str | Omit = omit,
        content_type: str | Omit = omit,
        expires_in: int | Omit = omit,
        operation: Literal["GET", "PUT", "DELETE", "HEAD"] | Omit = omit,
        size_bytes: int | Omit = omit,
        variant: Literal["original", "view"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectCreatePresignedURLResponse:
        """
        Generate presigned URLs for direct S3 operations (GET, PUT, DELETE, HEAD) on
        vault objects. This allows secure, time-limited access to files without proxying
        through the API. Essential for large document uploads/downloads in legal
        workflows.

        Args:
          content_disposition: Content-Disposition the S3 response carries for GET (e.g.
              `attachment; filename="report.pdf"`), so browsers save the file instead of
              opening it. GET only.

          content_type: Content type for PUT operations (optional, defaults to object's content type)

          expires_in: URL expiration time in seconds (1 minute to 7 days)

          operation: The S3 operation to generate URL for

          size_bytes: File size in bytes (optional, max 5GB for single PUT uploads). When provided for
              PUT operations, enforces exact file size at S3 level.

          variant: Which file to sign for GET and HEAD. 'view' returns the PDF's fast-opening
              viewing copy when it has one, and the original otherwise. Use it only to display
              a PDF; downloads and exports should use the original.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return await self._post(
            path_template("/vault/{id}/objects/{object_id}/presigned-url", id=id, object_id=object_id),
            body=await async_maybe_transform(
                {
                    "content_disposition": content_disposition,
                    "content_type": content_type,
                    "expires_in": expires_in,
                    "operation": operation,
                    "size_bytes": size_bytes,
                    "variant": variant,
                },
                object_create_presigned_url_params.ObjectCreatePresignedURLParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectCreatePresignedURLResponse,
        )

    async def download(
        self,
        object_id: str,
        *,
        id: str,
        format: Literal["original", "pdf"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        """
        Downloads a file from a vault by redirecting to a short-lived presigned S3 URL.
        Useful for retrieving contracts, depositions, case files, and other legal
        documents stored in your vault. With format=pdf, a spreadsheet or presentation
        downloads as its PDF version (see POST /vault/{id}/objects/{objectId}/pdf); a
        PDF downloads as usual.

        Args:
          format: original (default) returns the file as uploaded. pdf returns a spreadsheet's PDF
              version, or a PDF as usual.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        extra_headers = {"Accept": "application/octet-stream", **(extra_headers or {})}
        return await self._get(
            path_template("/vault/{id}/objects/{object_id}/download", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"format": format}, object_download_params.ObjectDownloadParams),
            ),
            cast_to=AsyncBinaryAPIResponse,
        )

    async def get_chunks(
        self,
        object_id: str,
        *,
        id: str,
        end: int | Omit = omit,
        start: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectGetChunksResponse:
        """Retrieves full extracted chunk text for a processed vault object.

        Use this after
        search when a truncated preview is not enough and you need the exact chunk text
        or adjacent chunks for surrounding context such as tables, exhibit lists, or
        multi-part passages.

        Args:
          end: The last chunk index to return (inclusive). If omitted, only the `start` chunk
              is returned. Ranges are limited to 10 chunks.

          start: The first chunk index to return (0-based). Defaults to 0.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return await self._get(
            path_template("/vault/{id}/objects/{object_id}/chunks", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "end": end,
                        "start": start,
                    },
                    object_get_chunks_params.ObjectGetChunksParams,
                ),
            ),
            cast_to=ObjectGetChunksResponse,
        )

    async def get_ocr_words(
        self,
        object_id: str,
        *,
        id: str,
        page: int | Omit = omit,
        word_end: int | Omit = omit,
        word_start: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectGetOcrWordsResponse:
        """Retrieves word-level OCR bounding box data for a processed PDF document.

        Each
        word includes its text, normalized bounding box coordinates (0-1 range),
        confidence score, and global word index. Use this data to highlight specific
        text ranges in a PDF viewer based on word indices from search results.

        Args:
          page: Filter to a specific page number (1-indexed). If omitted, returns all pages.

          word_end: Filter to words ending at this index (inclusive). Useful for retrieving words
              for a specific chunk.

          word_start: Filter to words starting at this index (inclusive). Useful for retrieving words
              for a specific chunk.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return await self._get(
            path_template("/vault/{id}/objects/{object_id}/ocr-words", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "page": page,
                        "word_end": word_end,
                        "word_start": word_start,
                    },
                    object_get_ocr_words_params.ObjectGetOcrWordsParams,
                ),
            ),
            cast_to=ObjectGetOcrWordsResponse,
        )

    async def get_pages(
        self,
        object_id: str,
        *,
        id: str,
        end: int | Omit = omit,
        start: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectGetPagesResponse:
        """Retrieves the raw text of a processed vault object split by page.

        The object
        must have completed ingestion before pages can be retrieved — for PDFs this
        requires the OCR pipeline to have finished writing the per-page sidecar, so
        freshly uploaded PDFs return 400 with the current `ingestionStatus` until
        processing completes. For PDFs this returns the per-page OCR text. For plain
        text files (txt, md, source code, court reporter transcripts) the text is split
        using right-aligned page-number markers when present (preserving the original
        document numbering, including continuations like Volume 2 starting at page 234),
        falling back to form-feed (\f) page-break characters, and finally a single page
        if neither signal is present. Use the optional `start` and `end` query
        parameters to fetch a specific inclusive page range. Pages with no text are
        omitted.

        Args:
          end: Last page to return (inclusive, 1-indexed). If omitted, returns through the last
              page with text.

          start: First page to return (inclusive, 1-indexed). If omitted, starts at the first
              page with text.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return await self._get(
            path_template("/vault/{id}/objects/{object_id}/pages", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "end": end,
                        "start": start,
                    },
                    object_get_pages_params.ObjectGetPagesParams,
                ),
            ),
            cast_to=ObjectGetPagesResponse,
        )

    async def get_text(
        self,
        object_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectGetTextResponse:
        """
        Retrieves the full extracted text content from a processed vault object,
        page-numbered (--- Page N --- markers) when the source document is paginated.
        Useful for document review, analysis, or export. The object must have completed
        processing before text can be retrieved.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        return await self._get(
            path_template("/vault/{id}/objects/{object_id}/text", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectGetTextResponse,
        )

    async def merge(
        self,
        id: str,
        *,
        filename: str,
        source_object_ids: SequenceNotStr[str],
        source_rendition: Literal["original", "searchable_pdf"],
        idempotency_key: str,
        bates: object_merge_params.Bates | Omit = omit,
        client_reference: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectMergeResponse:
        """Starts an asynchronous merge that creates a new PDF vault object.

        Source objects
        are unchanged. Missing searchable PDF renditions are generated on demand before
        combining. Completion is reported through vault.object.merge webhooks.

        Args:
          filename: Output PDF filename

          source_object_ids: Source object IDs in output order

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Idempotency-Key": idempotency_key, **(extra_headers or {})}
        return await self._post(
            path_template("/vault/{id}/objects/merge", id=id),
            body=await async_maybe_transform(
                {
                    "filename": filename,
                    "source_object_ids": source_object_ids,
                    "source_rendition": source_rendition,
                    "bates": bates,
                    "client_reference": client_reference,
                },
                object_merge_params.ObjectMergeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectMergeResponse,
        )

    async def move(
        self,
        id: str,
        *,
        destination_vault_id: str,
        mode: Literal["move", "copy"],
        object_ids: SequenceNotStr[str],
        idempotency_key: str,
        path: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectMoveResponse:
        """
        Copies storage and search data without downloading the file through the client.
        Moves preserve object IDs; copies return new IDs. Extracted ZIP children travel
        with their parent. Retry failed objects with the same Idempotency-Key;
        successful objects are replayed without transfer. Object ID order does not
        affect the key.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Idempotency-Key": idempotency_key, **(extra_headers or {})}
        return await self._post(
            path_template("/vault/{id}/objects/move", id=id),
            body=await async_maybe_transform(
                {
                    "destination_vault_id": destination_vault_id,
                    "mode": mode,
                    "object_ids": object_ids,
                    "path": path,
                },
                object_move_params.ObjectMoveParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectMoveResponse,
        )

    @overload
    async def organize(
        self,
        id: str,
        *,
        object_ids: SequenceNotStr[str],
        path: str,
        expected_paths: Dict[str, str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectOrganizeResponse:
        """Atomically moves up to 500 files to a folder.

        Authoritative transcription
        results follow source media. Selecting a transcription result requires selecting
        its source media too. Source and destination folders remain durable even when
        empty. Metadata only; requires vault-wide write access and vault ownership.

        Args:
          expected_paths: Optional current folder preconditions for the supplied object IDs only.
              Automatically included transcription results do not require entries; supplied
              result entries are checked.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def organize(
        self,
        id: str,
        *,
        moves: Iterable[object_organize_params.Variant1Move],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectOrganizeResponse:
        """Atomically moves up to 500 files to a folder.

        Authoritative transcription
        results follow source media. Selecting a transcription result requires selecting
        its source media too. Source and destination folders remain durable even when
        empty. Metadata only; requires vault-wide write access and vault ownership.

        Args:
          moves: Restore confirmed move receipts with optimistic concurrency checks. Include
              every receipt for each media/transcription family. Cannot combine with objectIds
              or path.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["object_ids", "path"], ["moves"])
    async def organize(
        self,
        id: str,
        *,
        object_ids: SequenceNotStr[str] | Omit = omit,
        path: str | Omit = omit,
        expected_paths: Dict[str, str] | Omit = omit,
        moves: Iterable[object_organize_params.Variant1Move] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ObjectOrganizeResponse:
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/vault/{id}/objects/organize", id=id),
            body=await async_maybe_transform(
                {
                    "object_ids": object_ids,
                    "path": path,
                    "expected_paths": expected_paths,
                    "moves": moves,
                },
                object_organize_params.ObjectOrganizeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ObjectOrganizeResponse,
        )

    async def to_pdf(
        self,
        object_id: str,
        *,
        id: str,
        force: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Starts making the PDF version of a spreadsheet (.xlsx, .xlsm, .xlsb, .xls, .ods,
        .numbers, .csv, .tsv), presentation (.pptx, .pptm, .ppt, .odp) or Word document
        (.docx, .docm, .doc, .rtf, .odt). Spreadsheets and presentations get one
        automatically when ingested. Word documents get one only on request. You can
        also request a PDF for objects stored without ingestion. Use force=true to
        remake a completed PDF. Each visible sheet prints on landscape Letter at 100%
        scale, down the rows and then across the columns, with no repeated header rows.
        Hidden sheets, rows and columns are left out and listed. A presentation prints
        one page per visible slide at the slide's own size, without speaker notes.
        Hidden slides are left out, and `sheets` is empty. A Word document prints every
        page at its own page size, without comments. Its `sheets` list is empty and
        nothing is skipped. The PDF is a copy. The object, its text and its search index
        are unchanged. Completion is reported through vault.object.pdf.completed or
        vault.object.pdf.failed. Download it with GET
        /vault/{id}/objects/{objectId}/download?format=pdf.

        Args:
          force: Make the PDF version again even when one is ready

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not object_id:
            raise ValueError(f"Expected a non-empty value for `object_id` but received {object_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/vault/{id}/objects/{object_id}/pdf", id=id, object_id=object_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"force": force}, object_to_pdf_params.ObjectToPdfParams),
            ),
            cast_to=NoneType,
        )


class ObjectsResourceWithRawResponse:
    def __init__(self, objects: ObjectsResource) -> None:
        self._objects = objects

        self.retrieve = to_raw_response_wrapper(
            objects.retrieve,
        )
        self.update = to_raw_response_wrapper(
            objects.update,
        )
        self.list = to_raw_response_wrapper(
            objects.list,
        )
        self.delete = to_raw_response_wrapper(
            objects.delete,
        )
        self.append = to_raw_response_wrapper(
            objects.append,
        )
        self.create_presigned_url = to_raw_response_wrapper(
            objects.create_presigned_url,
        )
        self.download = to_custom_raw_response_wrapper(
            objects.download,
            BinaryAPIResponse,
        )
        self.get_chunks = to_raw_response_wrapper(
            objects.get_chunks,
        )
        self.get_ocr_words = to_raw_response_wrapper(
            objects.get_ocr_words,
        )
        self.get_pages = to_raw_response_wrapper(
            objects.get_pages,
        )
        self.get_text = to_raw_response_wrapper(
            objects.get_text,
        )
        self.merge = to_raw_response_wrapper(
            objects.merge,
        )
        self.move = to_raw_response_wrapper(
            objects.move,
        )
        self.organize = to_raw_response_wrapper(
            objects.organize,
        )
        self.to_pdf = to_raw_response_wrapper(
            objects.to_pdf,
        )


class AsyncObjectsResourceWithRawResponse:
    def __init__(self, objects: AsyncObjectsResource) -> None:
        self._objects = objects

        self.retrieve = async_to_raw_response_wrapper(
            objects.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            objects.update,
        )
        self.list = async_to_raw_response_wrapper(
            objects.list,
        )
        self.delete = async_to_raw_response_wrapper(
            objects.delete,
        )
        self.append = async_to_raw_response_wrapper(
            objects.append,
        )
        self.create_presigned_url = async_to_raw_response_wrapper(
            objects.create_presigned_url,
        )
        self.download = async_to_custom_raw_response_wrapper(
            objects.download,
            AsyncBinaryAPIResponse,
        )
        self.get_chunks = async_to_raw_response_wrapper(
            objects.get_chunks,
        )
        self.get_ocr_words = async_to_raw_response_wrapper(
            objects.get_ocr_words,
        )
        self.get_pages = async_to_raw_response_wrapper(
            objects.get_pages,
        )
        self.get_text = async_to_raw_response_wrapper(
            objects.get_text,
        )
        self.merge = async_to_raw_response_wrapper(
            objects.merge,
        )
        self.move = async_to_raw_response_wrapper(
            objects.move,
        )
        self.organize = async_to_raw_response_wrapper(
            objects.organize,
        )
        self.to_pdf = async_to_raw_response_wrapper(
            objects.to_pdf,
        )


class ObjectsResourceWithStreamingResponse:
    def __init__(self, objects: ObjectsResource) -> None:
        self._objects = objects

        self.retrieve = to_streamed_response_wrapper(
            objects.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            objects.update,
        )
        self.list = to_streamed_response_wrapper(
            objects.list,
        )
        self.delete = to_streamed_response_wrapper(
            objects.delete,
        )
        self.append = to_streamed_response_wrapper(
            objects.append,
        )
        self.create_presigned_url = to_streamed_response_wrapper(
            objects.create_presigned_url,
        )
        self.download = to_custom_streamed_response_wrapper(
            objects.download,
            StreamedBinaryAPIResponse,
        )
        self.get_chunks = to_streamed_response_wrapper(
            objects.get_chunks,
        )
        self.get_ocr_words = to_streamed_response_wrapper(
            objects.get_ocr_words,
        )
        self.get_pages = to_streamed_response_wrapper(
            objects.get_pages,
        )
        self.get_text = to_streamed_response_wrapper(
            objects.get_text,
        )
        self.merge = to_streamed_response_wrapper(
            objects.merge,
        )
        self.move = to_streamed_response_wrapper(
            objects.move,
        )
        self.organize = to_streamed_response_wrapper(
            objects.organize,
        )
        self.to_pdf = to_streamed_response_wrapper(
            objects.to_pdf,
        )


class AsyncObjectsResourceWithStreamingResponse:
    def __init__(self, objects: AsyncObjectsResource) -> None:
        self._objects = objects

        self.retrieve = async_to_streamed_response_wrapper(
            objects.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            objects.update,
        )
        self.list = async_to_streamed_response_wrapper(
            objects.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            objects.delete,
        )
        self.append = async_to_streamed_response_wrapper(
            objects.append,
        )
        self.create_presigned_url = async_to_streamed_response_wrapper(
            objects.create_presigned_url,
        )
        self.download = async_to_custom_streamed_response_wrapper(
            objects.download,
            AsyncStreamedBinaryAPIResponse,
        )
        self.get_chunks = async_to_streamed_response_wrapper(
            objects.get_chunks,
        )
        self.get_ocr_words = async_to_streamed_response_wrapper(
            objects.get_ocr_words,
        )
        self.get_pages = async_to_streamed_response_wrapper(
            objects.get_pages,
        )
        self.get_text = async_to_streamed_response_wrapper(
            objects.get_text,
        )
        self.merge = async_to_streamed_response_wrapper(
            objects.merge,
        )
        self.move = async_to_streamed_response_wrapper(
            objects.move,
        )
        self.organize = async_to_streamed_response_wrapper(
            objects.organize,
        )
        self.to_pdf = async_to_streamed_response_wrapper(
            objects.to_pdf,
        )
