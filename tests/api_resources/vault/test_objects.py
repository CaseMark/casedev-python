# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import httpx
import pytest
from respx import MockRouter

from casedev import Casedev, AsyncCasedev
from tests.utils import assert_matches_type
from casedev._response import (
    BinaryAPIResponse,
    AsyncBinaryAPIResponse,
    StreamedBinaryAPIResponse,
    AsyncStreamedBinaryAPIResponse,
)
from casedev.types.vault import (
    ObjectListResponse,
    ObjectMoveResponse,
    ObjectMergeResponse,
    ObjectAppendResponse,
    ObjectDeleteResponse,
    ObjectUpdateResponse,
    ObjectGetTextResponse,
    ObjectGetPagesResponse,
    ObjectOrganizeResponse,
    ObjectRetrieveResponse,
    ObjectGetChunksResponse,
    ObjectGetOcrWordsResponse,
    ObjectCreatePresignedURLResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestObjects:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_retrieve(self, client: Casedev) -> None:
        object_ = client.vault.objects.retrieve(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectRetrieveResponse, object_, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Casedev) -> None:
        response = client.vault.objects.with_raw_response.retrieve(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = response.parse()
        assert_matches_type(ObjectRetrieveResponse, object_, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Casedev) -> None:
        with client.vault.objects.with_streaming_response.retrieve(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = response.parse()
            assert_matches_type(ObjectRetrieveResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.retrieve(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            client.vault.objects.with_raw_response.retrieve(
                object_id="",
                id="id",
            )

    @parametrize
    def test_method_update(self, client: Casedev) -> None:
        object_ = client.vault.objects.update(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectUpdateResponse, object_, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Casedev) -> None:
        object_ = client.vault.objects.update(
            object_id="objectId",
            id="id",
            filename="deposition-smith-2024.pdf",
            metadata={},
            path="/Discovery/Depositions",
        )
        assert_matches_type(ObjectUpdateResponse, object_, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Casedev) -> None:
        response = client.vault.objects.with_raw_response.update(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = response.parse()
        assert_matches_type(ObjectUpdateResponse, object_, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Casedev) -> None:
        with client.vault.objects.with_streaming_response.update(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = response.parse()
            assert_matches_type(ObjectUpdateResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.update(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            client.vault.objects.with_raw_response.update(
                object_id="",
                id="id",
            )

    @parametrize
    def test_method_list(self, client: Casedev) -> None:
        object_ = client.vault.objects.list(
            id="id",
        )
        assert_matches_type(ObjectListResponse, object_, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Casedev) -> None:
        object_ = client.vault.objects.list(
            id="id",
            cursor="cursor",
            file_origin='{"provider":"clio"}',
            include_totals=True,
            include_unconfirmed=True,
            limit=1,
            query="query",
        )
        assert_matches_type(ObjectListResponse, object_, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Casedev) -> None:
        response = client.vault.objects.with_raw_response.list(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = response.parse()
        assert_matches_type(ObjectListResponse, object_, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Casedev) -> None:
        with client.vault.objects.with_streaming_response.list(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = response.parse()
            assert_matches_type(ObjectListResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.list(
                id="",
            )

    @parametrize
    def test_method_delete(self, client: Casedev) -> None:
        object_ = client.vault.objects.delete(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectDeleteResponse, object_, path=["response"])

    @parametrize
    def test_method_delete_with_all_params(self, client: Casedev) -> None:
        object_ = client.vault.objects.delete(
            object_id="objectId",
            id="id",
            force="true",
        )
        assert_matches_type(ObjectDeleteResponse, object_, path=["response"])

    @parametrize
    def test_raw_response_delete(self, client: Casedev) -> None:
        response = client.vault.objects.with_raw_response.delete(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = response.parse()
        assert_matches_type(ObjectDeleteResponse, object_, path=["response"])

    @parametrize
    def test_streaming_response_delete(self, client: Casedev) -> None:
        with client.vault.objects.with_streaming_response.delete(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = response.parse()
            assert_matches_type(ObjectDeleteResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.delete(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            client.vault.objects.with_raw_response.delete(
                object_id="",
                id="id",
            )

    @parametrize
    def test_method_append(self, client: Casedev) -> None:
        object_ = client.vault.objects.append(
            object_id="objectId",
            id="id",
            append_object_ids=["string"],
        )
        assert_matches_type(ObjectAppendResponse, object_, path=["response"])

    @parametrize
    def test_method_append_with_all_params(self, client: Casedev) -> None:
        object_ = client.vault.objects.append(
            object_id="objectId",
            id="id",
            append_object_ids=["string"],
            back_links=True,
            back_links_text="backLinksText",
            bates={
                "enabled": True,
                "pad_to": 0,
                "prefix": "prefix",
                "start": 1,
                "suffix": "suffix",
            },
            client_reference="clientReference",
            mode="sync",
            rewrite_links=True,
            idempotency_key="x",
        )
        assert_matches_type(ObjectAppendResponse, object_, path=["response"])

    @parametrize
    def test_raw_response_append(self, client: Casedev) -> None:
        response = client.vault.objects.with_raw_response.append(
            object_id="objectId",
            id="id",
            append_object_ids=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = response.parse()
        assert_matches_type(ObjectAppendResponse, object_, path=["response"])

    @parametrize
    def test_streaming_response_append(self, client: Casedev) -> None:
        with client.vault.objects.with_streaming_response.append(
            object_id="objectId",
            id="id",
            append_object_ids=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = response.parse()
            assert_matches_type(ObjectAppendResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_append(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.append(
                object_id="objectId",
                id="",
                append_object_ids=["string"],
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            client.vault.objects.with_raw_response.append(
                object_id="",
                id="id",
                append_object_ids=["string"],
            )

    @parametrize
    def test_method_create_presigned_url(self, client: Casedev) -> None:
        object_ = client.vault.objects.create_presigned_url(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectCreatePresignedURLResponse, object_, path=["response"])

    @parametrize
    def test_method_create_presigned_url_with_all_params(self, client: Casedev) -> None:
        object_ = client.vault.objects.create_presigned_url(
            object_id="objectId",
            id="id",
            content_disposition="contentDisposition",
            content_type="contentType",
            expires_in=60,
            operation="GET",
            size_bytes=1,
            variant="original",
        )
        assert_matches_type(ObjectCreatePresignedURLResponse, object_, path=["response"])

    @parametrize
    def test_raw_response_create_presigned_url(self, client: Casedev) -> None:
        response = client.vault.objects.with_raw_response.create_presigned_url(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = response.parse()
        assert_matches_type(ObjectCreatePresignedURLResponse, object_, path=["response"])

    @parametrize
    def test_streaming_response_create_presigned_url(self, client: Casedev) -> None:
        with client.vault.objects.with_streaming_response.create_presigned_url(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = response.parse()
            assert_matches_type(ObjectCreatePresignedURLResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create_presigned_url(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.create_presigned_url(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            client.vault.objects.with_raw_response.create_presigned_url(
                object_id="",
                id="id",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_download(self, client: Casedev, respx_mock: MockRouter) -> None:
        respx_mock.get("/vault/id/objects/objectId/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        object_ = client.vault.objects.download(
            object_id="objectId",
            id="id",
        )
        assert object_.is_closed
        assert object_.json() == {"foo": "bar"}
        assert cast(Any, object_.is_closed) is True
        assert isinstance(object_, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_download_with_all_params(self, client: Casedev, respx_mock: MockRouter) -> None:
        respx_mock.get("/vault/id/objects/objectId/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        object_ = client.vault.objects.download(
            object_id="objectId",
            id="id",
            format="original",
        )
        assert object_.is_closed
        assert object_.json() == {"foo": "bar"}
        assert cast(Any, object_.is_closed) is True
        assert isinstance(object_, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_raw_response_download(self, client: Casedev, respx_mock: MockRouter) -> None:
        respx_mock.get("/vault/id/objects/objectId/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )

        object_ = client.vault.objects.with_raw_response.download(
            object_id="objectId",
            id="id",
        )

        assert object_.is_closed is True
        assert object_.http_request.headers.get("X-Stainless-Lang") == "python"
        assert object_.json() == {"foo": "bar"}
        assert isinstance(object_, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_streaming_response_download(self, client: Casedev, respx_mock: MockRouter) -> None:
        respx_mock.get("/vault/id/objects/objectId/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        with client.vault.objects.with_streaming_response.download(
            object_id="objectId",
            id="id",
        ) as object_:
            assert not object_.is_closed
            assert object_.http_request.headers.get("X-Stainless-Lang") == "python"

            assert object_.json() == {"foo": "bar"}
            assert cast(Any, object_.is_closed) is True
            assert isinstance(object_, StreamedBinaryAPIResponse)

        assert cast(Any, object_.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_path_params_download(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.download(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            client.vault.objects.with_raw_response.download(
                object_id="",
                id="id",
            )

    @parametrize
    def test_method_get_chunks(self, client: Casedev) -> None:
        object_ = client.vault.objects.get_chunks(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectGetChunksResponse, object_, path=["response"])

    @parametrize
    def test_method_get_chunks_with_all_params(self, client: Casedev) -> None:
        object_ = client.vault.objects.get_chunks(
            object_id="objectId",
            id="id",
            end=0,
            start=0,
        )
        assert_matches_type(ObjectGetChunksResponse, object_, path=["response"])

    @parametrize
    def test_raw_response_get_chunks(self, client: Casedev) -> None:
        response = client.vault.objects.with_raw_response.get_chunks(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = response.parse()
        assert_matches_type(ObjectGetChunksResponse, object_, path=["response"])

    @parametrize
    def test_streaming_response_get_chunks(self, client: Casedev) -> None:
        with client.vault.objects.with_streaming_response.get_chunks(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = response.parse()
            assert_matches_type(ObjectGetChunksResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get_chunks(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.get_chunks(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            client.vault.objects.with_raw_response.get_chunks(
                object_id="",
                id="id",
            )

    @parametrize
    def test_method_get_ocr_words(self, client: Casedev) -> None:
        object_ = client.vault.objects.get_ocr_words(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectGetOcrWordsResponse, object_, path=["response"])

    @parametrize
    def test_method_get_ocr_words_with_all_params(self, client: Casedev) -> None:
        object_ = client.vault.objects.get_ocr_words(
            object_id="objectId",
            id="id",
            page=0,
            word_end=0,
            word_start=0,
        )
        assert_matches_type(ObjectGetOcrWordsResponse, object_, path=["response"])

    @parametrize
    def test_raw_response_get_ocr_words(self, client: Casedev) -> None:
        response = client.vault.objects.with_raw_response.get_ocr_words(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = response.parse()
        assert_matches_type(ObjectGetOcrWordsResponse, object_, path=["response"])

    @parametrize
    def test_streaming_response_get_ocr_words(self, client: Casedev) -> None:
        with client.vault.objects.with_streaming_response.get_ocr_words(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = response.parse()
            assert_matches_type(ObjectGetOcrWordsResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get_ocr_words(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.get_ocr_words(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            client.vault.objects.with_raw_response.get_ocr_words(
                object_id="",
                id="id",
            )

    @parametrize
    def test_method_get_pages(self, client: Casedev) -> None:
        object_ = client.vault.objects.get_pages(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectGetPagesResponse, object_, path=["response"])

    @parametrize
    def test_method_get_pages_with_all_params(self, client: Casedev) -> None:
        object_ = client.vault.objects.get_pages(
            object_id="objectId",
            id="id",
            end=0,
            start=0,
        )
        assert_matches_type(ObjectGetPagesResponse, object_, path=["response"])

    @parametrize
    def test_raw_response_get_pages(self, client: Casedev) -> None:
        response = client.vault.objects.with_raw_response.get_pages(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = response.parse()
        assert_matches_type(ObjectGetPagesResponse, object_, path=["response"])

    @parametrize
    def test_streaming_response_get_pages(self, client: Casedev) -> None:
        with client.vault.objects.with_streaming_response.get_pages(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = response.parse()
            assert_matches_type(ObjectGetPagesResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get_pages(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.get_pages(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            client.vault.objects.with_raw_response.get_pages(
                object_id="",
                id="id",
            )

    @parametrize
    def test_method_get_text(self, client: Casedev) -> None:
        object_ = client.vault.objects.get_text(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectGetTextResponse, object_, path=["response"])

    @parametrize
    def test_raw_response_get_text(self, client: Casedev) -> None:
        response = client.vault.objects.with_raw_response.get_text(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = response.parse()
        assert_matches_type(ObjectGetTextResponse, object_, path=["response"])

    @parametrize
    def test_streaming_response_get_text(self, client: Casedev) -> None:
        with client.vault.objects.with_streaming_response.get_text(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = response.parse()
            assert_matches_type(ObjectGetTextResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get_text(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.get_text(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            client.vault.objects.with_raw_response.get_text(
                object_id="",
                id="id",
            )

    @parametrize
    def test_method_merge(self, client: Casedev) -> None:
        object_ = client.vault.objects.merge(
            id="id",
            filename="filename",
            source_object_ids=["string"],
            source_rendition="original",
            idempotency_key="x",
        )
        assert_matches_type(ObjectMergeResponse, object_, path=["response"])

    @parametrize
    def test_method_merge_with_all_params(self, client: Casedev) -> None:
        object_ = client.vault.objects.merge(
            id="id",
            filename="filename",
            source_object_ids=["string"],
            source_rendition="original",
            idempotency_key="x",
            bates={
                "pad_to": 0,
                "prefix": "prefix",
                "start": 1,
                "suffix": "suffix",
            },
            client_reference="clientReference",
        )
        assert_matches_type(ObjectMergeResponse, object_, path=["response"])

    @parametrize
    def test_raw_response_merge(self, client: Casedev) -> None:
        response = client.vault.objects.with_raw_response.merge(
            id="id",
            filename="filename",
            source_object_ids=["string"],
            source_rendition="original",
            idempotency_key="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = response.parse()
        assert_matches_type(ObjectMergeResponse, object_, path=["response"])

    @parametrize
    def test_streaming_response_merge(self, client: Casedev) -> None:
        with client.vault.objects.with_streaming_response.merge(
            id="id",
            filename="filename",
            source_object_ids=["string"],
            source_rendition="original",
            idempotency_key="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = response.parse()
            assert_matches_type(ObjectMergeResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_merge(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.merge(
                id="",
                filename="filename",
                source_object_ids=["string"],
                source_rendition="original",
                idempotency_key="x",
            )

    @parametrize
    def test_method_move(self, client: Casedev) -> None:
        object_ = client.vault.objects.move(
            id="id",
            destination_vault_id="destinationVaultId",
            mode="move",
            object_ids=["string"],
            idempotency_key="Idempotency-Key",
        )
        assert_matches_type(ObjectMoveResponse, object_, path=["response"])

    @parametrize
    def test_method_move_with_all_params(self, client: Casedev) -> None:
        object_ = client.vault.objects.move(
            id="id",
            destination_vault_id="destinationVaultId",
            mode="move",
            object_ids=["string"],
            idempotency_key="Idempotency-Key",
            path="path",
        )
        assert_matches_type(ObjectMoveResponse, object_, path=["response"])

    @parametrize
    def test_raw_response_move(self, client: Casedev) -> None:
        response = client.vault.objects.with_raw_response.move(
            id="id",
            destination_vault_id="destinationVaultId",
            mode="move",
            object_ids=["string"],
            idempotency_key="Idempotency-Key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = response.parse()
        assert_matches_type(ObjectMoveResponse, object_, path=["response"])

    @parametrize
    def test_streaming_response_move(self, client: Casedev) -> None:
        with client.vault.objects.with_streaming_response.move(
            id="id",
            destination_vault_id="destinationVaultId",
            mode="move",
            object_ids=["string"],
            idempotency_key="Idempotency-Key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = response.parse()
            assert_matches_type(ObjectMoveResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_move(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.move(
                id="",
                destination_vault_id="destinationVaultId",
                mode="move",
                object_ids=["string"],
                idempotency_key="Idempotency-Key",
            )

    @parametrize
    def test_method_organize_overload_1(self, client: Casedev) -> None:
        object_ = client.vault.objects.organize(
            id="id",
            object_ids=["string"],
            path="path",
        )
        assert_matches_type(ObjectOrganizeResponse, object_, path=["response"])

    @parametrize
    def test_method_organize_with_all_params_overload_1(self, client: Casedev) -> None:
        object_ = client.vault.objects.organize(
            id="id",
            object_ids=["string"],
            path="path",
            expected_paths={"foo": "string"},
        )
        assert_matches_type(ObjectOrganizeResponse, object_, path=["response"])

    @parametrize
    def test_raw_response_organize_overload_1(self, client: Casedev) -> None:
        response = client.vault.objects.with_raw_response.organize(
            id="id",
            object_ids=["string"],
            path="path",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = response.parse()
        assert_matches_type(ObjectOrganizeResponse, object_, path=["response"])

    @parametrize
    def test_streaming_response_organize_overload_1(self, client: Casedev) -> None:
        with client.vault.objects.with_streaming_response.organize(
            id="id",
            object_ids=["string"],
            path="path",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = response.parse()
            assert_matches_type(ObjectOrganizeResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_organize_overload_1(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.organize(
                id="",
                object_ids=["string"],
                path="path",
            )

    @parametrize
    def test_method_organize_overload_2(self, client: Casedev) -> None:
        object_ = client.vault.objects.organize(
            id="id",
            moves=[
                {
                    "id": "id",
                    "expected_path": "expectedPath",
                    "path": "path",
                }
            ],
        )
        assert_matches_type(ObjectOrganizeResponse, object_, path=["response"])

    @parametrize
    def test_raw_response_organize_overload_2(self, client: Casedev) -> None:
        response = client.vault.objects.with_raw_response.organize(
            id="id",
            moves=[
                {
                    "id": "id",
                    "expected_path": "expectedPath",
                    "path": "path",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = response.parse()
        assert_matches_type(ObjectOrganizeResponse, object_, path=["response"])

    @parametrize
    def test_streaming_response_organize_overload_2(self, client: Casedev) -> None:
        with client.vault.objects.with_streaming_response.organize(
            id="id",
            moves=[
                {
                    "id": "id",
                    "expected_path": "expectedPath",
                    "path": "path",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = response.parse()
            assert_matches_type(ObjectOrganizeResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_organize_overload_2(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.organize(
                id="",
                moves=[
                    {
                        "id": "id",
                        "expected_path": "expectedPath",
                        "path": "path",
                    }
                ],
            )

    @parametrize
    def test_method_to_pdf(self, client: Casedev) -> None:
        object_ = client.vault.objects.to_pdf(
            object_id="objectId",
            id="id",
        )
        assert object_ is None

    @parametrize
    def test_method_to_pdf_with_all_params(self, client: Casedev) -> None:
        object_ = client.vault.objects.to_pdf(
            object_id="objectId",
            id="id",
            force=True,
        )
        assert object_ is None

    @parametrize
    def test_raw_response_to_pdf(self, client: Casedev) -> None:
        response = client.vault.objects.with_raw_response.to_pdf(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = response.parse()
        assert object_ is None

    @parametrize
    def test_streaming_response_to_pdf(self, client: Casedev) -> None:
        with client.vault.objects.with_streaming_response.to_pdf(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = response.parse()
            assert object_ is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_to_pdf(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.objects.with_raw_response.to_pdf(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            client.vault.objects.with_raw_response.to_pdf(
                object_id="",
                id="id",
            )


class TestAsyncObjects:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.retrieve(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectRetrieveResponse, object_, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.objects.with_raw_response.retrieve(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = await response.parse()
        assert_matches_type(ObjectRetrieveResponse, object_, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.objects.with_streaming_response.retrieve(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = await response.parse()
            assert_matches_type(ObjectRetrieveResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.retrieve(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            await async_client.vault.objects.with_raw_response.retrieve(
                object_id="",
                id="id",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.update(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectUpdateResponse, object_, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.update(
            object_id="objectId",
            id="id",
            filename="deposition-smith-2024.pdf",
            metadata={},
            path="/Discovery/Depositions",
        )
        assert_matches_type(ObjectUpdateResponse, object_, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.objects.with_raw_response.update(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = await response.parse()
        assert_matches_type(ObjectUpdateResponse, object_, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.objects.with_streaming_response.update(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = await response.parse()
            assert_matches_type(ObjectUpdateResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.update(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            await async_client.vault.objects.with_raw_response.update(
                object_id="",
                id="id",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.list(
            id="id",
        )
        assert_matches_type(ObjectListResponse, object_, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.list(
            id="id",
            cursor="cursor",
            file_origin='{"provider":"clio"}',
            include_totals=True,
            include_unconfirmed=True,
            limit=1,
            query="query",
        )
        assert_matches_type(ObjectListResponse, object_, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.objects.with_raw_response.list(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = await response.parse()
        assert_matches_type(ObjectListResponse, object_, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.objects.with_streaming_response.list(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = await response.parse()
            assert_matches_type(ObjectListResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.list(
                id="",
            )

    @parametrize
    async def test_method_delete(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.delete(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectDeleteResponse, object_, path=["response"])

    @parametrize
    async def test_method_delete_with_all_params(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.delete(
            object_id="objectId",
            id="id",
            force="true",
        )
        assert_matches_type(ObjectDeleteResponse, object_, path=["response"])

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.objects.with_raw_response.delete(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = await response.parse()
        assert_matches_type(ObjectDeleteResponse, object_, path=["response"])

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.objects.with_streaming_response.delete(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = await response.parse()
            assert_matches_type(ObjectDeleteResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.delete(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            await async_client.vault.objects.with_raw_response.delete(
                object_id="",
                id="id",
            )

    @parametrize
    async def test_method_append(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.append(
            object_id="objectId",
            id="id",
            append_object_ids=["string"],
        )
        assert_matches_type(ObjectAppendResponse, object_, path=["response"])

    @parametrize
    async def test_method_append_with_all_params(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.append(
            object_id="objectId",
            id="id",
            append_object_ids=["string"],
            back_links=True,
            back_links_text="backLinksText",
            bates={
                "enabled": True,
                "pad_to": 0,
                "prefix": "prefix",
                "start": 1,
                "suffix": "suffix",
            },
            client_reference="clientReference",
            mode="sync",
            rewrite_links=True,
            idempotency_key="x",
        )
        assert_matches_type(ObjectAppendResponse, object_, path=["response"])

    @parametrize
    async def test_raw_response_append(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.objects.with_raw_response.append(
            object_id="objectId",
            id="id",
            append_object_ids=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = await response.parse()
        assert_matches_type(ObjectAppendResponse, object_, path=["response"])

    @parametrize
    async def test_streaming_response_append(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.objects.with_streaming_response.append(
            object_id="objectId",
            id="id",
            append_object_ids=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = await response.parse()
            assert_matches_type(ObjectAppendResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_append(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.append(
                object_id="objectId",
                id="",
                append_object_ids=["string"],
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            await async_client.vault.objects.with_raw_response.append(
                object_id="",
                id="id",
                append_object_ids=["string"],
            )

    @parametrize
    async def test_method_create_presigned_url(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.create_presigned_url(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectCreatePresignedURLResponse, object_, path=["response"])

    @parametrize
    async def test_method_create_presigned_url_with_all_params(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.create_presigned_url(
            object_id="objectId",
            id="id",
            content_disposition="contentDisposition",
            content_type="contentType",
            expires_in=60,
            operation="GET",
            size_bytes=1,
            variant="original",
        )
        assert_matches_type(ObjectCreatePresignedURLResponse, object_, path=["response"])

    @parametrize
    async def test_raw_response_create_presigned_url(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.objects.with_raw_response.create_presigned_url(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = await response.parse()
        assert_matches_type(ObjectCreatePresignedURLResponse, object_, path=["response"])

    @parametrize
    async def test_streaming_response_create_presigned_url(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.objects.with_streaming_response.create_presigned_url(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = await response.parse()
            assert_matches_type(ObjectCreatePresignedURLResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create_presigned_url(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.create_presigned_url(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            await async_client.vault.objects.with_raw_response.create_presigned_url(
                object_id="",
                id="id",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_download(self, async_client: AsyncCasedev, respx_mock: MockRouter) -> None:
        respx_mock.get("/vault/id/objects/objectId/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        object_ = await async_client.vault.objects.download(
            object_id="objectId",
            id="id",
        )
        assert object_.is_closed
        assert await object_.json() == {"foo": "bar"}
        assert cast(Any, object_.is_closed) is True
        assert isinstance(object_, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_download_with_all_params(self, async_client: AsyncCasedev, respx_mock: MockRouter) -> None:
        respx_mock.get("/vault/id/objects/objectId/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        object_ = await async_client.vault.objects.download(
            object_id="objectId",
            id="id",
            format="original",
        )
        assert object_.is_closed
        assert await object_.json() == {"foo": "bar"}
        assert cast(Any, object_.is_closed) is True
        assert isinstance(object_, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_raw_response_download(self, async_client: AsyncCasedev, respx_mock: MockRouter) -> None:
        respx_mock.get("/vault/id/objects/objectId/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )

        object_ = await async_client.vault.objects.with_raw_response.download(
            object_id="objectId",
            id="id",
        )

        assert object_.is_closed is True
        assert object_.http_request.headers.get("X-Stainless-Lang") == "python"
        assert await object_.json() == {"foo": "bar"}
        assert isinstance(object_, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_streaming_response_download(self, async_client: AsyncCasedev, respx_mock: MockRouter) -> None:
        respx_mock.get("/vault/id/objects/objectId/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        async with async_client.vault.objects.with_streaming_response.download(
            object_id="objectId",
            id="id",
        ) as object_:
            assert not object_.is_closed
            assert object_.http_request.headers.get("X-Stainless-Lang") == "python"

            assert await object_.json() == {"foo": "bar"}
            assert cast(Any, object_.is_closed) is True
            assert isinstance(object_, AsyncStreamedBinaryAPIResponse)

        assert cast(Any, object_.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_path_params_download(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.download(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            await async_client.vault.objects.with_raw_response.download(
                object_id="",
                id="id",
            )

    @parametrize
    async def test_method_get_chunks(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.get_chunks(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectGetChunksResponse, object_, path=["response"])

    @parametrize
    async def test_method_get_chunks_with_all_params(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.get_chunks(
            object_id="objectId",
            id="id",
            end=0,
            start=0,
        )
        assert_matches_type(ObjectGetChunksResponse, object_, path=["response"])

    @parametrize
    async def test_raw_response_get_chunks(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.objects.with_raw_response.get_chunks(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = await response.parse()
        assert_matches_type(ObjectGetChunksResponse, object_, path=["response"])

    @parametrize
    async def test_streaming_response_get_chunks(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.objects.with_streaming_response.get_chunks(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = await response.parse()
            assert_matches_type(ObjectGetChunksResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get_chunks(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.get_chunks(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            await async_client.vault.objects.with_raw_response.get_chunks(
                object_id="",
                id="id",
            )

    @parametrize
    async def test_method_get_ocr_words(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.get_ocr_words(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectGetOcrWordsResponse, object_, path=["response"])

    @parametrize
    async def test_method_get_ocr_words_with_all_params(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.get_ocr_words(
            object_id="objectId",
            id="id",
            page=0,
            word_end=0,
            word_start=0,
        )
        assert_matches_type(ObjectGetOcrWordsResponse, object_, path=["response"])

    @parametrize
    async def test_raw_response_get_ocr_words(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.objects.with_raw_response.get_ocr_words(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = await response.parse()
        assert_matches_type(ObjectGetOcrWordsResponse, object_, path=["response"])

    @parametrize
    async def test_streaming_response_get_ocr_words(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.objects.with_streaming_response.get_ocr_words(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = await response.parse()
            assert_matches_type(ObjectGetOcrWordsResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get_ocr_words(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.get_ocr_words(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            await async_client.vault.objects.with_raw_response.get_ocr_words(
                object_id="",
                id="id",
            )

    @parametrize
    async def test_method_get_pages(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.get_pages(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectGetPagesResponse, object_, path=["response"])

    @parametrize
    async def test_method_get_pages_with_all_params(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.get_pages(
            object_id="objectId",
            id="id",
            end=0,
            start=0,
        )
        assert_matches_type(ObjectGetPagesResponse, object_, path=["response"])

    @parametrize
    async def test_raw_response_get_pages(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.objects.with_raw_response.get_pages(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = await response.parse()
        assert_matches_type(ObjectGetPagesResponse, object_, path=["response"])

    @parametrize
    async def test_streaming_response_get_pages(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.objects.with_streaming_response.get_pages(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = await response.parse()
            assert_matches_type(ObjectGetPagesResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get_pages(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.get_pages(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            await async_client.vault.objects.with_raw_response.get_pages(
                object_id="",
                id="id",
            )

    @parametrize
    async def test_method_get_text(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.get_text(
            object_id="objectId",
            id="id",
        )
        assert_matches_type(ObjectGetTextResponse, object_, path=["response"])

    @parametrize
    async def test_raw_response_get_text(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.objects.with_raw_response.get_text(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = await response.parse()
        assert_matches_type(ObjectGetTextResponse, object_, path=["response"])

    @parametrize
    async def test_streaming_response_get_text(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.objects.with_streaming_response.get_text(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = await response.parse()
            assert_matches_type(ObjectGetTextResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get_text(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.get_text(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            await async_client.vault.objects.with_raw_response.get_text(
                object_id="",
                id="id",
            )

    @parametrize
    async def test_method_merge(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.merge(
            id="id",
            filename="filename",
            source_object_ids=["string"],
            source_rendition="original",
            idempotency_key="x",
        )
        assert_matches_type(ObjectMergeResponse, object_, path=["response"])

    @parametrize
    async def test_method_merge_with_all_params(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.merge(
            id="id",
            filename="filename",
            source_object_ids=["string"],
            source_rendition="original",
            idempotency_key="x",
            bates={
                "pad_to": 0,
                "prefix": "prefix",
                "start": 1,
                "suffix": "suffix",
            },
            client_reference="clientReference",
        )
        assert_matches_type(ObjectMergeResponse, object_, path=["response"])

    @parametrize
    async def test_raw_response_merge(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.objects.with_raw_response.merge(
            id="id",
            filename="filename",
            source_object_ids=["string"],
            source_rendition="original",
            idempotency_key="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = await response.parse()
        assert_matches_type(ObjectMergeResponse, object_, path=["response"])

    @parametrize
    async def test_streaming_response_merge(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.objects.with_streaming_response.merge(
            id="id",
            filename="filename",
            source_object_ids=["string"],
            source_rendition="original",
            idempotency_key="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = await response.parse()
            assert_matches_type(ObjectMergeResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_merge(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.merge(
                id="",
                filename="filename",
                source_object_ids=["string"],
                source_rendition="original",
                idempotency_key="x",
            )

    @parametrize
    async def test_method_move(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.move(
            id="id",
            destination_vault_id="destinationVaultId",
            mode="move",
            object_ids=["string"],
            idempotency_key="Idempotency-Key",
        )
        assert_matches_type(ObjectMoveResponse, object_, path=["response"])

    @parametrize
    async def test_method_move_with_all_params(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.move(
            id="id",
            destination_vault_id="destinationVaultId",
            mode="move",
            object_ids=["string"],
            idempotency_key="Idempotency-Key",
            path="path",
        )
        assert_matches_type(ObjectMoveResponse, object_, path=["response"])

    @parametrize
    async def test_raw_response_move(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.objects.with_raw_response.move(
            id="id",
            destination_vault_id="destinationVaultId",
            mode="move",
            object_ids=["string"],
            idempotency_key="Idempotency-Key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = await response.parse()
        assert_matches_type(ObjectMoveResponse, object_, path=["response"])

    @parametrize
    async def test_streaming_response_move(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.objects.with_streaming_response.move(
            id="id",
            destination_vault_id="destinationVaultId",
            mode="move",
            object_ids=["string"],
            idempotency_key="Idempotency-Key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = await response.parse()
            assert_matches_type(ObjectMoveResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_move(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.move(
                id="",
                destination_vault_id="destinationVaultId",
                mode="move",
                object_ids=["string"],
                idempotency_key="Idempotency-Key",
            )

    @parametrize
    async def test_method_organize_overload_1(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.organize(
            id="id",
            object_ids=["string"],
            path="path",
        )
        assert_matches_type(ObjectOrganizeResponse, object_, path=["response"])

    @parametrize
    async def test_method_organize_with_all_params_overload_1(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.organize(
            id="id",
            object_ids=["string"],
            path="path",
            expected_paths={"foo": "string"},
        )
        assert_matches_type(ObjectOrganizeResponse, object_, path=["response"])

    @parametrize
    async def test_raw_response_organize_overload_1(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.objects.with_raw_response.organize(
            id="id",
            object_ids=["string"],
            path="path",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = await response.parse()
        assert_matches_type(ObjectOrganizeResponse, object_, path=["response"])

    @parametrize
    async def test_streaming_response_organize_overload_1(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.objects.with_streaming_response.organize(
            id="id",
            object_ids=["string"],
            path="path",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = await response.parse()
            assert_matches_type(ObjectOrganizeResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_organize_overload_1(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.organize(
                id="",
                object_ids=["string"],
                path="path",
            )

    @parametrize
    async def test_method_organize_overload_2(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.organize(
            id="id",
            moves=[
                {
                    "id": "id",
                    "expected_path": "expectedPath",
                    "path": "path",
                }
            ],
        )
        assert_matches_type(ObjectOrganizeResponse, object_, path=["response"])

    @parametrize
    async def test_raw_response_organize_overload_2(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.objects.with_raw_response.organize(
            id="id",
            moves=[
                {
                    "id": "id",
                    "expected_path": "expectedPath",
                    "path": "path",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = await response.parse()
        assert_matches_type(ObjectOrganizeResponse, object_, path=["response"])

    @parametrize
    async def test_streaming_response_organize_overload_2(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.objects.with_streaming_response.organize(
            id="id",
            moves=[
                {
                    "id": "id",
                    "expected_path": "expectedPath",
                    "path": "path",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = await response.parse()
            assert_matches_type(ObjectOrganizeResponse, object_, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_organize_overload_2(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.organize(
                id="",
                moves=[
                    {
                        "id": "id",
                        "expected_path": "expectedPath",
                        "path": "path",
                    }
                ],
            )

    @parametrize
    async def test_method_to_pdf(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.to_pdf(
            object_id="objectId",
            id="id",
        )
        assert object_ is None

    @parametrize
    async def test_method_to_pdf_with_all_params(self, async_client: AsyncCasedev) -> None:
        object_ = await async_client.vault.objects.to_pdf(
            object_id="objectId",
            id="id",
            force=True,
        )
        assert object_ is None

    @parametrize
    async def test_raw_response_to_pdf(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.objects.with_raw_response.to_pdf(
            object_id="objectId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        object_ = await response.parse()
        assert object_ is None

    @parametrize
    async def test_streaming_response_to_pdf(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.objects.with_streaming_response.to_pdf(
            object_id="objectId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            object_ = await response.parse()
            assert object_ is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_to_pdf(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.objects.with_raw_response.to_pdf(
                object_id="objectId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `object_id` but received ''"):
            await async_client.vault.objects.with_raw_response.to_pdf(
                object_id="",
                id="id",
            )
