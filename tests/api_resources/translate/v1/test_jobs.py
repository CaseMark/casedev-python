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
from casedev.types.translate.v1 import JobRetrieveResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestJobs:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_retrieve(self, client: Casedev) -> None:
        job = client.translate.v1.jobs.retrieve(
            "id",
        )
        assert_matches_type(JobRetrieveResponse, job, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Casedev) -> None:
        response = client.translate.v1.jobs.with_raw_response.retrieve(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        job = response.parse()
        assert_matches_type(JobRetrieveResponse, job, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Casedev) -> None:
        with client.translate.v1.jobs.with_streaming_response.retrieve(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            job = response.parse()
            assert_matches_type(JobRetrieveResponse, job, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.translate.v1.jobs.with_raw_response.retrieve(
                "",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_download(self, client: Casedev, respx_mock: MockRouter) -> None:
        respx_mock.get("/translate/v1/jobs/id/download").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        job = client.translate.v1.jobs.download(
            "id",
        )
        assert job.is_closed
        assert job.json() == {"foo": "bar"}
        assert cast(Any, job.is_closed) is True
        assert isinstance(job, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_raw_response_download(self, client: Casedev, respx_mock: MockRouter) -> None:
        respx_mock.get("/translate/v1/jobs/id/download").mock(return_value=httpx.Response(200, json={"foo": "bar"}))

        job = client.translate.v1.jobs.with_raw_response.download(
            "id",
        )

        assert job.is_closed is True
        assert job.http_request.headers.get("X-Stainless-Lang") == "python"
        assert job.json() == {"foo": "bar"}
        assert isinstance(job, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_streaming_response_download(self, client: Casedev, respx_mock: MockRouter) -> None:
        respx_mock.get("/translate/v1/jobs/id/download").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        with client.translate.v1.jobs.with_streaming_response.download(
            "id",
        ) as job:
            assert not job.is_closed
            assert job.http_request.headers.get("X-Stainless-Lang") == "python"

            assert job.json() == {"foo": "bar"}
            assert cast(Any, job.is_closed) is True
            assert isinstance(job, StreamedBinaryAPIResponse)

        assert cast(Any, job.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_path_params_download(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.translate.v1.jobs.with_raw_response.download(
                "",
            )


class TestAsyncJobs:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncCasedev) -> None:
        job = await async_client.translate.v1.jobs.retrieve(
            "id",
        )
        assert_matches_type(JobRetrieveResponse, job, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncCasedev) -> None:
        response = await async_client.translate.v1.jobs.with_raw_response.retrieve(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        job = await response.parse()
        assert_matches_type(JobRetrieveResponse, job, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncCasedev) -> None:
        async with async_client.translate.v1.jobs.with_streaming_response.retrieve(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            job = await response.parse()
            assert_matches_type(JobRetrieveResponse, job, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.translate.v1.jobs.with_raw_response.retrieve(
                "",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_download(self, async_client: AsyncCasedev, respx_mock: MockRouter) -> None:
        respx_mock.get("/translate/v1/jobs/id/download").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        job = await async_client.translate.v1.jobs.download(
            "id",
        )
        assert job.is_closed
        assert await job.json() == {"foo": "bar"}
        assert cast(Any, job.is_closed) is True
        assert isinstance(job, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_raw_response_download(self, async_client: AsyncCasedev, respx_mock: MockRouter) -> None:
        respx_mock.get("/translate/v1/jobs/id/download").mock(return_value=httpx.Response(200, json={"foo": "bar"}))

        job = await async_client.translate.v1.jobs.with_raw_response.download(
            "id",
        )

        assert job.is_closed is True
        assert job.http_request.headers.get("X-Stainless-Lang") == "python"
        assert await job.json() == {"foo": "bar"}
        assert isinstance(job, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_streaming_response_download(self, async_client: AsyncCasedev, respx_mock: MockRouter) -> None:
        respx_mock.get("/translate/v1/jobs/id/download").mock(return_value=httpx.Response(200, json={"foo": "bar"}))
        async with async_client.translate.v1.jobs.with_streaming_response.download(
            "id",
        ) as job:
            assert not job.is_closed
            assert job.http_request.headers.get("X-Stainless-Lang") == "python"

            assert await job.json() == {"foo": "bar"}
            assert cast(Any, job.is_closed) is True
            assert isinstance(job, AsyncStreamedBinaryAPIResponse)

        assert cast(Any, job.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_path_params_download(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.translate.v1.jobs.with_raw_response.download(
                "",
            )
