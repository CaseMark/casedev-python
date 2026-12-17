# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...types.vault import zip_create_params
from ..._base_client import make_request_options
from ...types.vault.zip_create_response import ZipCreateResponse
from ...types.vault.zip_retrieve_response import ZipRetrieveResponse

__all__ = ["ZipsResource", "AsyncZipsResource"]


class ZipsResource(SyncAPIResource):
    """Vault object management, content access, and document operations"""

    @cached_property
    def with_raw_response(self) -> ZipsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/CaseMark/casedev-python#accessing-raw-response-data-eg-headers
        """
        return ZipsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ZipsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/CaseMark/casedev-python#with_streaming_response
        """
        return ZipsResourceWithStreamingResponse(self)

    def create(
        self,
        id: str,
        *,
        entries: Iterable[zip_create_params.Entry],
        filename: str,
        idempotency_key: str,
        client_reference: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ZipCreateResponse:
        """
        Starts an asynchronous zip of vault objects at the paths you choose, for
        downloading many files at once. Files are stored without compression; zips over
        4 GB use ZIP64. Completion is reported through vault.zip webhooks. When
        completed, GET /vault/{id}/zips/{zipId} returns a download URL until the zip
        expires, 7 days after it was made. A zip is never a vault object and is not
        indexed.

        Args:
          entries: Objects to include, in zip order. At most 100 GiB in total.

          filename: Download name for the zip. ".zip" is added if missing.

          client_reference: Your own reference, echoed in responses and webhooks.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Idempotency-Key": idempotency_key, **(extra_headers or {})}
        return self._post(
            path_template("/vault/{id}/zips", id=id),
            body=maybe_transform(
                {
                    "entries": entries,
                    "filename": filename,
                    "client_reference": client_reference,
                },
                zip_create_params.ZipCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ZipCreateResponse,
        )

    def retrieve(
        self,
        zip_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ZipRetrieveResponse:
        """Returns the status of a zip.

        A completed zip includes its size, SHA-256 and a
        download URL that saves the file under its name. The URL is valid for 15
        minutes; call again for a fresh one. After expiresAt the zip is deleted and its
        status is expired.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not zip_id:
            raise ValueError(f"Expected a non-empty value for `zip_id` but received {zip_id!r}")
        return self._get(
            path_template("/vault/{id}/zips/{zip_id}", id=id, zip_id=zip_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ZipRetrieveResponse,
        )


class AsyncZipsResource(AsyncAPIResource):
    """Vault object management, content access, and document operations"""

    @cached_property
    def with_raw_response(self) -> AsyncZipsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/CaseMark/casedev-python#accessing-raw-response-data-eg-headers
        """
        return AsyncZipsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncZipsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/CaseMark/casedev-python#with_streaming_response
        """
        return AsyncZipsResourceWithStreamingResponse(self)

    async def create(
        self,
        id: str,
        *,
        entries: Iterable[zip_create_params.Entry],
        filename: str,
        idempotency_key: str,
        client_reference: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ZipCreateResponse:
        """
        Starts an asynchronous zip of vault objects at the paths you choose, for
        downloading many files at once. Files are stored without compression; zips over
        4 GB use ZIP64. Completion is reported through vault.zip webhooks. When
        completed, GET /vault/{id}/zips/{zipId} returns a download URL until the zip
        expires, 7 days after it was made. A zip is never a vault object and is not
        indexed.

        Args:
          entries: Objects to include, in zip order. At most 100 GiB in total.

          filename: Download name for the zip. ".zip" is added if missing.

          client_reference: Your own reference, echoed in responses and webhooks.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Idempotency-Key": idempotency_key, **(extra_headers or {})}
        return await self._post(
            path_template("/vault/{id}/zips", id=id),
            body=await async_maybe_transform(
                {
                    "entries": entries,
                    "filename": filename,
                    "client_reference": client_reference,
                },
                zip_create_params.ZipCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ZipCreateResponse,
        )

    async def retrieve(
        self,
        zip_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ZipRetrieveResponse:
        """Returns the status of a zip.

        A completed zip includes its size, SHA-256 and a
        download URL that saves the file under its name. The URL is valid for 15
        minutes; call again for a fresh one. After expiresAt the zip is deleted and its
        status is expired.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not zip_id:
            raise ValueError(f"Expected a non-empty value for `zip_id` but received {zip_id!r}")
        return await self._get(
            path_template("/vault/{id}/zips/{zip_id}", id=id, zip_id=zip_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ZipRetrieveResponse,
        )


class ZipsResourceWithRawResponse:
    def __init__(self, zips: ZipsResource) -> None:
        self._zips = zips

        self.create = to_raw_response_wrapper(
            zips.create,
        )
        self.retrieve = to_raw_response_wrapper(
            zips.retrieve,
        )


class AsyncZipsResourceWithRawResponse:
    def __init__(self, zips: AsyncZipsResource) -> None:
        self._zips = zips

        self.create = async_to_raw_response_wrapper(
            zips.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            zips.retrieve,
        )


class ZipsResourceWithStreamingResponse:
    def __init__(self, zips: ZipsResource) -> None:
        self._zips = zips

        self.create = to_streamed_response_wrapper(
            zips.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            zips.retrieve,
        )


class AsyncZipsResourceWithStreamingResponse:
    def __init__(self, zips: AsyncZipsResource) -> None:
        self._zips = zips

        self.create = async_to_streamed_response_wrapper(
            zips.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            zips.retrieve,
        )
