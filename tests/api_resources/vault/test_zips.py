# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from casedev import Casedev, AsyncCasedev
from tests.utils import assert_matches_type
from casedev.types.vault import ZipCreateResponse, ZipRetrieveResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestZips:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Casedev) -> None:
        zip = client.vault.zips.create(
            id="id",
            entries=[
                {
                    "object_id": "objectId",
                    "path": "path",
                }
            ],
            filename="filename",
            idempotency_key="x",
        )
        assert_matches_type(ZipCreateResponse, zip, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Casedev) -> None:
        zip = client.vault.zips.create(
            id="id",
            entries=[
                {
                    "object_id": "objectId",
                    "path": "path",
                    "vault_id": "vaultId",
                }
            ],
            filename="filename",
            idempotency_key="x",
            client_reference="clientReference",
        )
        assert_matches_type(ZipCreateResponse, zip, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Casedev) -> None:
        response = client.vault.zips.with_raw_response.create(
            id="id",
            entries=[
                {
                    "object_id": "objectId",
                    "path": "path",
                }
            ],
            filename="filename",
            idempotency_key="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        zip = response.parse()
        assert_matches_type(ZipCreateResponse, zip, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Casedev) -> None:
        with client.vault.zips.with_streaming_response.create(
            id="id",
            entries=[
                {
                    "object_id": "objectId",
                    "path": "path",
                }
            ],
            filename="filename",
            idempotency_key="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            zip = response.parse()
            assert_matches_type(ZipCreateResponse, zip, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.zips.with_raw_response.create(
                id="",
                entries=[
                    {
                        "object_id": "objectId",
                        "path": "path",
                    }
                ],
                filename="filename",
                idempotency_key="x",
            )

    @parametrize
    def test_method_retrieve(self, client: Casedev) -> None:
        zip = client.vault.zips.retrieve(
            zip_id="zipId",
            id="id",
        )
        assert_matches_type(ZipRetrieveResponse, zip, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Casedev) -> None:
        response = client.vault.zips.with_raw_response.retrieve(
            zip_id="zipId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        zip = response.parse()
        assert_matches_type(ZipRetrieveResponse, zip, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Casedev) -> None:
        with client.vault.zips.with_streaming_response.retrieve(
            zip_id="zipId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            zip = response.parse()
            assert_matches_type(ZipRetrieveResponse, zip, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.vault.zips.with_raw_response.retrieve(
                zip_id="zipId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `zip_id` but received ''"):
            client.vault.zips.with_raw_response.retrieve(
                zip_id="",
                id="id",
            )


class TestAsyncZips:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncCasedev) -> None:
        zip = await async_client.vault.zips.create(
            id="id",
            entries=[
                {
                    "object_id": "objectId",
                    "path": "path",
                }
            ],
            filename="filename",
            idempotency_key="x",
        )
        assert_matches_type(ZipCreateResponse, zip, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncCasedev) -> None:
        zip = await async_client.vault.zips.create(
            id="id",
            entries=[
                {
                    "object_id": "objectId",
                    "path": "path",
                    "vault_id": "vaultId",
                }
            ],
            filename="filename",
            idempotency_key="x",
            client_reference="clientReference",
        )
        assert_matches_type(ZipCreateResponse, zip, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.zips.with_raw_response.create(
            id="id",
            entries=[
                {
                    "object_id": "objectId",
                    "path": "path",
                }
            ],
            filename="filename",
            idempotency_key="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        zip = await response.parse()
        assert_matches_type(ZipCreateResponse, zip, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.zips.with_streaming_response.create(
            id="id",
            entries=[
                {
                    "object_id": "objectId",
                    "path": "path",
                }
            ],
            filename="filename",
            idempotency_key="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            zip = await response.parse()
            assert_matches_type(ZipCreateResponse, zip, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.zips.with_raw_response.create(
                id="",
                entries=[
                    {
                        "object_id": "objectId",
                        "path": "path",
                    }
                ],
                filename="filename",
                idempotency_key="x",
            )

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncCasedev) -> None:
        zip = await async_client.vault.zips.retrieve(
            zip_id="zipId",
            id="id",
        )
        assert_matches_type(ZipRetrieveResponse, zip, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncCasedev) -> None:
        response = await async_client.vault.zips.with_raw_response.retrieve(
            zip_id="zipId",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        zip = await response.parse()
        assert_matches_type(ZipRetrieveResponse, zip, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncCasedev) -> None:
        async with async_client.vault.zips.with_streaming_response.retrieve(
            zip_id="zipId",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            zip = await response.parse()
            assert_matches_type(ZipRetrieveResponse, zip, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.vault.zips.with_raw_response.retrieve(
                zip_id="zipId",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `zip_id` but received ''"):
            await async_client.vault.zips.with_raw_response.retrieve(
                zip_id="",
                id="id",
            )
