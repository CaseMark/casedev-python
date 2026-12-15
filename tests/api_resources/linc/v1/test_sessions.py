# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from casedev import Casedev, AsyncCasedev
from casedev._utils import parse_datetime

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSessions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.create()
        assert session is None

    @parametrize
    def test_method_create_with_all_params(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.create(
            capability_policy="read_only",
            conversation_key="conversationKey",
            document_template_slugs=["string"],
            extensions=[
                {
                    "content": "content",
                    "path": "path",
                }
            ],
            idle_timeout_ms=0,
            include_document_templates=True,
            index_enabled=True,
            model="model",
            model_fallbacks=["string"],
            owner_key="ownerKey",
            runtime_retention="indefinite",
            runtime_retention_days=1,
            scoped_api_key="scopedApiKey",
            service_tier="default",
            skills_delivery="local",
            skill_slugs=["string"],
            tags={"foo": "string"},
            title="title",
            vault_ids=["string"],
            vault_scopes=[
                {
                    "object_ids": ["string"],
                    "vault_id": "vaultId",
                }
            ],
            workspace_key="workspaceKey",
            ai_reporting_tags="ai-reporting-tags",
            ai_reporting_user="ai-reporting-user",
        )
        assert session is None

    @parametrize
    def test_raw_response_create(self, client: Casedev) -> None:
        response = client.linc.v1.sessions.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_create(self, client: Casedev) -> None:
        with client.linc.v1.sessions.with_streaming_response.create() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.delete(
            id="id",
        )
        assert session is None

    @parametrize
    def test_method_delete_with_all_params(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.delete(
            id="id",
            reason="user_deleted",
        )
        assert session is None

    @parametrize
    def test_raw_response_delete(self, client: Casedev) -> None:
        response = client.linc.v1.sessions.with_raw_response.delete(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_delete(self, client: Casedev) -> None:
        with client.linc.v1.sessions.with_streaming_response.delete(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.linc.v1.sessions.with_raw_response.delete(
                id="",
            )

    @parametrize
    def test_method_cancel(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.cancel(
            id="id",
        )
        assert session is None

    @parametrize
    def test_method_cancel_with_all_params(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.cancel(
            id="id",
            clear_queue=True,
        )
        assert session is None

    @parametrize
    def test_raw_response_cancel(self, client: Casedev) -> None:
        response = client.linc.v1.sessions.with_raw_response.cancel(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_cancel(self, client: Casedev) -> None:
        with client.linc.v1.sessions.with_streaming_response.cancel(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_cancel(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.linc.v1.sessions.with_raw_response.cancel(
                id="",
            )

    @parametrize
    def test_method_delete_index(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.delete_index(
            "id",
        )
        assert session is None

    @parametrize
    def test_raw_response_delete_index(self, client: Casedev) -> None:
        response = client.linc.v1.sessions.with_raw_response.delete_index(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_delete_index(self, client: Casedev) -> None:
        with client.linc.v1.sessions.with_streaming_response.delete_index(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete_index(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.linc.v1.sessions.with_raw_response.delete_index(
                "",
            )

    @parametrize
    def test_method_delete_owner_index(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.delete_owner_index(
            owner_key="ownerKey",
        )
        assert session is None

    @parametrize
    def test_raw_response_delete_owner_index(self, client: Casedev) -> None:
        response = client.linc.v1.sessions.with_raw_response.delete_owner_index(
            owner_key="ownerKey",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_delete_owner_index(self, client: Casedev) -> None:
        with client.linc.v1.sessions.with_streaming_response.delete_owner_index(
            owner_key="ownerKey",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_index(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.index(
            id="id",
        )
        assert session is None

    @parametrize
    def test_method_index_with_all_params(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.index(
            id="id",
            force_reindex=True,
            owner_key="ownerKey",
            sync=True,
            tags={"foo": "string"},
        )
        assert session is None

    @parametrize
    def test_raw_response_index(self, client: Casedev) -> None:
        response = client.linc.v1.sessions.with_raw_response.index(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_index(self, client: Casedev) -> None:
        with client.linc.v1.sessions.with_streaming_response.index(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_index(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.linc.v1.sessions.with_raw_response.index(
                id="",
            )

    @parametrize
    def test_method_ingest_events(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.ingest_events(
            id="id",
            frames=[
                {
                    "event": {"foo": "bar"},
                    "seq": 1,
                    "type": "type",
                }
            ],
        )
        assert session is None

    @parametrize
    def test_raw_response_ingest_events(self, client: Casedev) -> None:
        response = client.linc.v1.sessions.with_raw_response.ingest_events(
            id="id",
            frames=[
                {
                    "event": {"foo": "bar"},
                    "seq": 1,
                    "type": "type",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_ingest_events(self, client: Casedev) -> None:
        with client.linc.v1.sessions.with_streaming_response.ingest_events(
            id="id",
            frames=[
                {
                    "event": {"foo": "bar"},
                    "seq": 1,
                    "type": "type",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_ingest_events(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.linc.v1.sessions.with_raw_response.ingest_events(
                id="",
                frames=[
                    {
                        "event": {"foo": "bar"},
                        "seq": 1,
                        "type": "type",
                    }
                ],
            )

    @parametrize
    def test_method_replace_scope(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.replace_scope(
            id="id",
        )
        assert session is None

    @parametrize
    def test_method_replace_scope_with_all_params(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.replace_scope(
            id="id",
            vault_ids=["string"],
            vault_scopes=[
                {
                    "object_ids": ["string"],
                    "vault_id": "vaultId",
                }
            ],
        )
        assert session is None

    @parametrize
    def test_raw_response_replace_scope(self, client: Casedev) -> None:
        response = client.linc.v1.sessions.with_raw_response.replace_scope(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_replace_scope(self, client: Casedev) -> None:
        with client.linc.v1.sessions.with_streaming_response.replace_scope(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_replace_scope(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.linc.v1.sessions.with_raw_response.replace_scope(
                id="",
            )

    @parametrize
    def test_method_retrieve_chunks(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.retrieve_chunks(
            id="id",
        )
        assert session is None

    @parametrize
    def test_method_retrieve_chunks_with_all_params(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.retrieve_chunks(
            id="id",
            end=0,
            start=0,
        )
        assert session is None

    @parametrize
    def test_raw_response_retrieve_chunks(self, client: Casedev) -> None:
        response = client.linc.v1.sessions.with_raw_response.retrieve_chunks(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_retrieve_chunks(self, client: Casedev) -> None:
        with client.linc.v1.sessions.with_streaming_response.retrieve_chunks(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve_chunks(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.linc.v1.sessions.with_raw_response.retrieve_chunks(
                id="",
            )

    @parametrize
    def test_method_retrieve_events(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.retrieve_events(
            id="id",
        )
        assert session is None

    @parametrize
    def test_method_retrieve_events_with_all_params(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.retrieve_events(
            id="id",
            after_seq=0,
            cursor=0,
            exclude_event_types=["string"],
            limit=1,
            order="asc",
            types=["string"],
        )
        assert session is None

    @parametrize
    def test_raw_response_retrieve_events(self, client: Casedev) -> None:
        response = client.linc.v1.sessions.with_raw_response.retrieve_events(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_retrieve_events(self, client: Casedev) -> None:
        with client.linc.v1.sessions.with_streaming_response.retrieve_events(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve_events(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.linc.v1.sessions.with_raw_response.retrieve_events(
                id="",
            )

    @parametrize
    def test_method_retrieve_messages(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.retrieve_messages(
            id="id",
        )
        assert session is None

    @parametrize
    def test_method_retrieve_messages_with_all_params(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.retrieve_messages(
            id="id",
            after_seq=0,
            cursor=0,
            limit=1,
        )
        assert session is None

    @parametrize
    def test_raw_response_retrieve_messages(self, client: Casedev) -> None:
        response = client.linc.v1.sessions.with_raw_response.retrieve_messages(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_retrieve_messages(self, client: Casedev) -> None:
        with client.linc.v1.sessions.with_streaming_response.retrieve_messages(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve_messages(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.linc.v1.sessions.with_raw_response.retrieve_messages(
                id="",
            )

    @parametrize
    def test_method_retrieve_state(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.retrieve_state(
            "id",
        )
        assert session is None

    @parametrize
    def test_raw_response_retrieve_state(self, client: Casedev) -> None:
        response = client.linc.v1.sessions.with_raw_response.retrieve_state(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_retrieve_state(self, client: Casedev) -> None:
        with client.linc.v1.sessions.with_streaming_response.retrieve_state(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve_state(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.linc.v1.sessions.with_raw_response.retrieve_state(
                "",
            )

    @parametrize
    def test_method_search(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.search(
            query="x",
        )
        assert session is None

    @parametrize
    def test_method_search_with_all_params(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.search(
            query="x",
            exclude_session_ids=["string"],
            max_chunks_per_session=1,
            method="hybrid",
            owner_key="ownerKey",
            session_ids=["string"],
            since=parse_datetime("2019-12-27T18:11:19.117Z"),
            tags={"foo": "string"},
            top_k=1,
            until=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert session is None

    @parametrize
    def test_raw_response_search(self, client: Casedev) -> None:
        response = client.linc.v1.sessions.with_raw_response.search(
            query="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_search(self, client: Casedev) -> None:
        with client.linc.v1.sessions.with_streaming_response.search(
            query="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_send_rpc(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.send_rpc(
            path_id="id",
            type="type",
        )
        assert session is None

    @parametrize
    def test_method_send_rpc_with_all_params(self, client: Casedev) -> None:
        session = client.linc.v1.sessions.send_rpc(
            path_id="id",
            type="type",
            body_id="id",
        )
        assert session is None

    @parametrize
    def test_raw_response_send_rpc(self, client: Casedev) -> None:
        response = client.linc.v1.sessions.with_raw_response.send_rpc(
            path_id="id",
            type="type",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_send_rpc(self, client: Casedev) -> None:
        with client.linc.v1.sessions.with_streaming_response.send_rpc(
            path_id="id",
            type="type",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_send_rpc(self, client: Casedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_id` but received ''"):
            client.linc.v1.sessions.with_raw_response.send_rpc(
                path_id="",
                type="type",
            )


class TestAsyncSessions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.create()
        assert session is None

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.create(
            capability_policy="read_only",
            conversation_key="conversationKey",
            document_template_slugs=["string"],
            extensions=[
                {
                    "content": "content",
                    "path": "path",
                }
            ],
            idle_timeout_ms=0,
            include_document_templates=True,
            index_enabled=True,
            model="model",
            model_fallbacks=["string"],
            owner_key="ownerKey",
            runtime_retention="indefinite",
            runtime_retention_days=1,
            scoped_api_key="scopedApiKey",
            service_tier="default",
            skills_delivery="local",
            skill_slugs=["string"],
            tags={"foo": "string"},
            title="title",
            vault_ids=["string"],
            vault_scopes=[
                {
                    "object_ids": ["string"],
                    "vault_id": "vaultId",
                }
            ],
            workspace_key="workspaceKey",
            ai_reporting_tags="ai-reporting-tags",
            ai_reporting_user="ai-reporting-user",
        )
        assert session is None

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncCasedev) -> None:
        response = await async_client.linc.v1.sessions.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncCasedev) -> None:
        async with async_client.linc.v1.sessions.with_streaming_response.create() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.delete(
            id="id",
        )
        assert session is None

    @parametrize
    async def test_method_delete_with_all_params(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.delete(
            id="id",
            reason="user_deleted",
        )
        assert session is None

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncCasedev) -> None:
        response = await async_client.linc.v1.sessions.with_raw_response.delete(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncCasedev) -> None:
        async with async_client.linc.v1.sessions.with_streaming_response.delete(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.linc.v1.sessions.with_raw_response.delete(
                id="",
            )

    @parametrize
    async def test_method_cancel(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.cancel(
            id="id",
        )
        assert session is None

    @parametrize
    async def test_method_cancel_with_all_params(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.cancel(
            id="id",
            clear_queue=True,
        )
        assert session is None

    @parametrize
    async def test_raw_response_cancel(self, async_client: AsyncCasedev) -> None:
        response = await async_client.linc.v1.sessions.with_raw_response.cancel(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_cancel(self, async_client: AsyncCasedev) -> None:
        async with async_client.linc.v1.sessions.with_streaming_response.cancel(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_cancel(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.linc.v1.sessions.with_raw_response.cancel(
                id="",
            )

    @parametrize
    async def test_method_delete_index(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.delete_index(
            "id",
        )
        assert session is None

    @parametrize
    async def test_raw_response_delete_index(self, async_client: AsyncCasedev) -> None:
        response = await async_client.linc.v1.sessions.with_raw_response.delete_index(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_delete_index(self, async_client: AsyncCasedev) -> None:
        async with async_client.linc.v1.sessions.with_streaming_response.delete_index(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete_index(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.linc.v1.sessions.with_raw_response.delete_index(
                "",
            )

    @parametrize
    async def test_method_delete_owner_index(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.delete_owner_index(
            owner_key="ownerKey",
        )
        assert session is None

    @parametrize
    async def test_raw_response_delete_owner_index(self, async_client: AsyncCasedev) -> None:
        response = await async_client.linc.v1.sessions.with_raw_response.delete_owner_index(
            owner_key="ownerKey",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_delete_owner_index(self, async_client: AsyncCasedev) -> None:
        async with async_client.linc.v1.sessions.with_streaming_response.delete_owner_index(
            owner_key="ownerKey",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_index(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.index(
            id="id",
        )
        assert session is None

    @parametrize
    async def test_method_index_with_all_params(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.index(
            id="id",
            force_reindex=True,
            owner_key="ownerKey",
            sync=True,
            tags={"foo": "string"},
        )
        assert session is None

    @parametrize
    async def test_raw_response_index(self, async_client: AsyncCasedev) -> None:
        response = await async_client.linc.v1.sessions.with_raw_response.index(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_index(self, async_client: AsyncCasedev) -> None:
        async with async_client.linc.v1.sessions.with_streaming_response.index(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_index(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.linc.v1.sessions.with_raw_response.index(
                id="",
            )

    @parametrize
    async def test_method_ingest_events(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.ingest_events(
            id="id",
            frames=[
                {
                    "event": {"foo": "bar"},
                    "seq": 1,
                    "type": "type",
                }
            ],
        )
        assert session is None

    @parametrize
    async def test_raw_response_ingest_events(self, async_client: AsyncCasedev) -> None:
        response = await async_client.linc.v1.sessions.with_raw_response.ingest_events(
            id="id",
            frames=[
                {
                    "event": {"foo": "bar"},
                    "seq": 1,
                    "type": "type",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_ingest_events(self, async_client: AsyncCasedev) -> None:
        async with async_client.linc.v1.sessions.with_streaming_response.ingest_events(
            id="id",
            frames=[
                {
                    "event": {"foo": "bar"},
                    "seq": 1,
                    "type": "type",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_ingest_events(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.linc.v1.sessions.with_raw_response.ingest_events(
                id="",
                frames=[
                    {
                        "event": {"foo": "bar"},
                        "seq": 1,
                        "type": "type",
                    }
                ],
            )

    @parametrize
    async def test_method_replace_scope(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.replace_scope(
            id="id",
        )
        assert session is None

    @parametrize
    async def test_method_replace_scope_with_all_params(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.replace_scope(
            id="id",
            vault_ids=["string"],
            vault_scopes=[
                {
                    "object_ids": ["string"],
                    "vault_id": "vaultId",
                }
            ],
        )
        assert session is None

    @parametrize
    async def test_raw_response_replace_scope(self, async_client: AsyncCasedev) -> None:
        response = await async_client.linc.v1.sessions.with_raw_response.replace_scope(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_replace_scope(self, async_client: AsyncCasedev) -> None:
        async with async_client.linc.v1.sessions.with_streaming_response.replace_scope(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_replace_scope(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.linc.v1.sessions.with_raw_response.replace_scope(
                id="",
            )

    @parametrize
    async def test_method_retrieve_chunks(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.retrieve_chunks(
            id="id",
        )
        assert session is None

    @parametrize
    async def test_method_retrieve_chunks_with_all_params(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.retrieve_chunks(
            id="id",
            end=0,
            start=0,
        )
        assert session is None

    @parametrize
    async def test_raw_response_retrieve_chunks(self, async_client: AsyncCasedev) -> None:
        response = await async_client.linc.v1.sessions.with_raw_response.retrieve_chunks(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_retrieve_chunks(self, async_client: AsyncCasedev) -> None:
        async with async_client.linc.v1.sessions.with_streaming_response.retrieve_chunks(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve_chunks(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.linc.v1.sessions.with_raw_response.retrieve_chunks(
                id="",
            )

    @parametrize
    async def test_method_retrieve_events(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.retrieve_events(
            id="id",
        )
        assert session is None

    @parametrize
    async def test_method_retrieve_events_with_all_params(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.retrieve_events(
            id="id",
            after_seq=0,
            cursor=0,
            exclude_event_types=["string"],
            limit=1,
            order="asc",
            types=["string"],
        )
        assert session is None

    @parametrize
    async def test_raw_response_retrieve_events(self, async_client: AsyncCasedev) -> None:
        response = await async_client.linc.v1.sessions.with_raw_response.retrieve_events(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_retrieve_events(self, async_client: AsyncCasedev) -> None:
        async with async_client.linc.v1.sessions.with_streaming_response.retrieve_events(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve_events(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.linc.v1.sessions.with_raw_response.retrieve_events(
                id="",
            )

    @parametrize
    async def test_method_retrieve_messages(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.retrieve_messages(
            id="id",
        )
        assert session is None

    @parametrize
    async def test_method_retrieve_messages_with_all_params(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.retrieve_messages(
            id="id",
            after_seq=0,
            cursor=0,
            limit=1,
        )
        assert session is None

    @parametrize
    async def test_raw_response_retrieve_messages(self, async_client: AsyncCasedev) -> None:
        response = await async_client.linc.v1.sessions.with_raw_response.retrieve_messages(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_retrieve_messages(self, async_client: AsyncCasedev) -> None:
        async with async_client.linc.v1.sessions.with_streaming_response.retrieve_messages(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve_messages(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.linc.v1.sessions.with_raw_response.retrieve_messages(
                id="",
            )

    @parametrize
    async def test_method_retrieve_state(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.retrieve_state(
            "id",
        )
        assert session is None

    @parametrize
    async def test_raw_response_retrieve_state(self, async_client: AsyncCasedev) -> None:
        response = await async_client.linc.v1.sessions.with_raw_response.retrieve_state(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_retrieve_state(self, async_client: AsyncCasedev) -> None:
        async with async_client.linc.v1.sessions.with_streaming_response.retrieve_state(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve_state(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.linc.v1.sessions.with_raw_response.retrieve_state(
                "",
            )

    @parametrize
    async def test_method_search(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.search(
            query="x",
        )
        assert session is None

    @parametrize
    async def test_method_search_with_all_params(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.search(
            query="x",
            exclude_session_ids=["string"],
            max_chunks_per_session=1,
            method="hybrid",
            owner_key="ownerKey",
            session_ids=["string"],
            since=parse_datetime("2019-12-27T18:11:19.117Z"),
            tags={"foo": "string"},
            top_k=1,
            until=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert session is None

    @parametrize
    async def test_raw_response_search(self, async_client: AsyncCasedev) -> None:
        response = await async_client.linc.v1.sessions.with_raw_response.search(
            query="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_search(self, async_client: AsyncCasedev) -> None:
        async with async_client.linc.v1.sessions.with_streaming_response.search(
            query="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_send_rpc(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.send_rpc(
            path_id="id",
            type="type",
        )
        assert session is None

    @parametrize
    async def test_method_send_rpc_with_all_params(self, async_client: AsyncCasedev) -> None:
        session = await async_client.linc.v1.sessions.send_rpc(
            path_id="id",
            type="type",
            body_id="id",
        )
        assert session is None

    @parametrize
    async def test_raw_response_send_rpc(self, async_client: AsyncCasedev) -> None:
        response = await async_client.linc.v1.sessions.with_raw_response.send_rpc(
            path_id="id",
            type="type",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_send_rpc(self, async_client: AsyncCasedev) -> None:
        async with async_client.linc.v1.sessions.with_streaming_response.send_rpc(
            path_id="id",
            type="type",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_send_rpc(self, async_client: AsyncCasedev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_id` but received ''"):
            await async_client.linc.v1.sessions.with_raw_response.send_rpc(
                path_id="",
                type="type",
            )
