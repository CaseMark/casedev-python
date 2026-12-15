# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal

import httpx

from ...._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from ...._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._base_client import make_request_options
from ....types.linc.v1 import (
    session_index_params,
    session_cancel_params,
    session_create_params,
    session_delete_params,
    session_search_params,
    session_send_rpc_params,
    session_ingest_events_params,
    session_replace_scope_params,
    session_retrieve_chunks_params,
    session_retrieve_events_params,
    session_retrieve_messages_params,
    session_delete_owner_index_params,
)

__all__ = ["SessionsResource", "AsyncSessionsResource"]


class SessionsResource(SyncAPIResource):
    """Durable, stateful legal agent sessions with sandboxed tools and files"""

    @cached_property
    def with_raw_response(self) -> SessionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/CaseMark/casedev-python#accessing-raw-response-data-eg-headers
        """
        return SessionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SessionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/CaseMark/casedev-python#with_streaming_response
        """
        return SessionsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        capability_policy: Literal["read_only"] | Omit = omit,
        conversation_key: str | Omit = omit,
        document_template_slugs: Optional[SequenceNotStr[str]] | Omit = omit,
        extensions: Optional[Iterable[session_create_params.Extension]] | Omit = omit,
        idle_timeout_ms: Optional[int] | Omit = omit,
        include_document_templates: Optional[bool] | Omit = omit,
        index_enabled: bool | Omit = omit,
        model: Optional[str] | Omit = omit,
        model_fallbacks: SequenceNotStr[str] | Omit = omit,
        owner_key: Optional[str] | Omit = omit,
        runtime_retention: Literal["indefinite"] | Omit = omit,
        runtime_retention_days: int | Omit = omit,
        scoped_api_key: Optional[str] | Omit = omit,
        service_tier: Literal["default", "priority"] | Omit = omit,
        skills_delivery: Literal["local", "mcp"] | Omit = omit,
        skill_slugs: Optional[SequenceNotStr[str]] | Omit = omit,
        tags: Optional[Dict[str, str]] | Omit = omit,
        title: str | Omit = omit,
        vault_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        vault_scopes: Optional[Iterable[session_create_params.VaultScope]] | Omit = omit,
        workspace_key: str | Omit = omit,
        ai_reporting_tags: str | Omit = omit,
        ai_reporting_user: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Creates a native Linc session in a sandboxed runtime with scoped Case.dev
        credentials. This endpoint starts the sandbox actor only; messages and event
        replay use separate endpoints.

        Args:
          capability_policy: Optional server-enforced capability profile. read_only grants only
              retrieval/inference service reads; session event ingestion remains bound to the
              exact managed runtime credential.

          conversation_key: Stable conversation identity within workspaceKey. Required in workspace mode and
              idempotent for repeated creates.

          document_template_slugs: Specific document template slugs to inject into the using-document-templates
              skill.

          extensions: Optional caller-supplied executable tool files to install into .linc/extensions/
              before the agent starts. Only supported for standalone sessions without
              capabilityPolicy: read_only. Rejected with a 400 on persistent
              (workspaceKey/conversationKey) or read_only sessions. At most 10 files, 64KB
              each, 256KB total. Extension destinations and content hashes are recorded in the
              session-created audit event; raw code is not logged.

          include_document_templates: When true, inject all active org document templates into the
              using-document-templates skill.

          index_enabled: Opt-in flag enabling asynchronous conversation chunking and hybrid RAG indexing
              after each agent turn completes.

          model_fallbacks: Optional ordered availability fallbacks for this session. Requires an explicit
              model. An empty array disables fallbacks; omission preserves existing runtime
              behavior. Linc switches within the same session, preserving context.

          owner_key: Optional caller-defined opaque owner identifier used to scope cross-session
              hybrid RAG search.

          runtime_retention: indefinite keeps the runtime and its saved state until the session (or, in
              workspace mode, its last conversation) is deleted, so a chat can resume after
              any idle gap. The default in workspace mode; standalone chats opt in with it,
              one-off runs leave it unset. Raises an existing workspace to indefinite.
              Mutually exclusive with runtimeRetentionDays.

          runtime_retention_days: Days the runtime and its saved state are kept after the last activity. Defaults
              to 1 for standalone sessions; workspace-mode conversations (workspaceKey) and
              the C3 system key default to indefinite (see runtimeRetention). Once they are
              deleted, commands to the session answer 410 linc_runtime_expired; its events
              stay readable. A workspace keeps the value it was created with; a larger value
              on a later conversation raises it. Applies to Vercel Sandbox runtimes; accepted
              and stored on Daytona, where it has no effect. Mutually exclusive with
              runtimeRetention.

          scoped_api_key: Optional caller-provided scoped Case.dev API key for the runtime.

          service_tier: Processing tier for eligible OpenAI GPT models. Priority provides lower latency
              at premium cost.

          skills_delivery: Defaults to local preinstallation. MCP is an opt-in, org-allowlisted rollout on
              a separately pinned image; requires a new standalone session and no skillSlugs
              preinstallation. Execution remains content-approval gated.

          skill_slugs: Skills API slugs to install into the runtime sandbox before the native session
              starts.

          tags: Optional flat string key-value tags stored on indexed session chunks for caller
              filtering.

          vault_ids: Legacy explicit whole-vault scope. Mutually exclusive with vaultScopes.

          vault_scopes: Exact object allowlist per vault. Empty objectIds denies object access for that
              vault. Mutually exclusive with vaultIds.

          workspace_key: Opt-in persistent workspace identity. Requires conversationKey. Omit both fields
              to preserve isolated legacy session behavior.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        extra_headers = {
            **strip_not_given(
                {
                    "ai-reporting-tags": ai_reporting_tags,
                    "ai-reporting-user": ai_reporting_user,
                }
            ),
            **(extra_headers or {}),
        }
        return self._post(
            "/linc/v1/sessions",
            body=maybe_transform(
                {
                    "capability_policy": capability_policy,
                    "conversation_key": conversation_key,
                    "document_template_slugs": document_template_slugs,
                    "extensions": extensions,
                    "idle_timeout_ms": idle_timeout_ms,
                    "include_document_templates": include_document_templates,
                    "index_enabled": index_enabled,
                    "model": model,
                    "model_fallbacks": model_fallbacks,
                    "owner_key": owner_key,
                    "runtime_retention": runtime_retention,
                    "runtime_retention_days": runtime_retention_days,
                    "scoped_api_key": scoped_api_key,
                    "service_tier": service_tier,
                    "skills_delivery": skills_delivery,
                    "skill_slugs": skill_slugs,
                    "tags": tags,
                    "title": title,
                    "vault_ids": vault_ids,
                    "vault_scopes": vault_scopes,
                    "workspace_key": workspace_key,
                },
                session_create_params.SessionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def delete(
        self,
        id: str,
        *,
        reason: Literal[
            "user_deleted", "replaced_scope_changed", "replaced_missing_session", "replaced_runtime_unavailable"
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        End native Linc session

        Args:
          reason: Why the session is being ended; recorded in the linc.session.ended event
              payload. Unknown values fall back to user*deleted. The replaced*\\** values
              distinguish automatic session replacement (e.g. by C3) from a user-initiated
              deletion.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/linc/v1/sessions/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"reason": reason}, session_delete_params.SessionDeleteParams),
            ),
            cast_to=NoneType,
        )

    def cancel(
        self,
        id: str,
        *,
        clear_queue: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Sends an abort RPC to the session runtime, ending the current turn while keeping
        the session alive. Body handling is intentionally lenient — cancel is a stop
        control, so unknown fields are ignored and an invalid or missing body is treated
        as empty rather than rejected.

        Args:
          clear_queue: Also clear queued steering/follow-up messages so the abort leaves the agent
              fully idle. Cleared texts are returned in the `response.data.clearedQueue` field
              of the response body. Without it, messages still queued when the abort settles
              are auto-continued as a new run. Runtimes older than the Linc release that
              supports this flag ignore it: the abort still happens but the queue is left
              untouched.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/linc/v1/sessions/{id}/cancel", id=id),
            body=maybe_transform({"clear_queue": clear_queue}, session_cancel_params.SessionCancelParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def delete_index(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Removes all indexed conversation chunks for an owned Linc session and resets its
        indexing watermark.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/linc/v1/sessions/{id}/index", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def delete_owner_index(
        self,
        *,
        owner_key: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Removes all indexed conversation chunks belonging to the caller organization and
        ownerKey. Intended for user deletion and privacy compliance.

        Args:
          owner_key: Opaque ownerKey whose indexed chunks should be purged.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            "/linc/v1/sessions/index",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"owner_key": owner_key}, session_delete_owner_index_params.SessionDeleteOwnerIndexParams
                ),
            ),
            cast_to=NoneType,
        )

    def index(
        self,
        id: str,
        *,
        force_reindex: bool | Omit = omit,
        owner_key: Optional[str] | Omit = omit,
        sync: bool | Omit = omit,
        tags: Optional[Dict[str, str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Enqueues (or runs synchronously when sync=true) incremental conversation
        chunking and embedding for an owned Linc session.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/linc/v1/sessions/{id}/index", id=id),
            body=maybe_transform(
                {
                    "force_reindex": force_reindex,
                    "owner_key": owner_key,
                    "sync": sync,
                    "tags": tags,
                },
                session_index_params.SessionIndexParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def ingest_events(
        self,
        id: str,
        *,
        frames: Iterable[session_ingest_events_params.Frame],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Runtime ingest endpoint for sandbox runtimes.

        Frames are persisted for replay;
        terminal frames emit the durable Linc session ended webhook.

        Args:
          frames: Native Linc event frames to persist for replay.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/linc/v1/sessions/{id}/events/ingest", id=id),
            body=maybe_transform({"frames": frames}, session_ingest_events_params.SessionIngestEventsParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def replace_scope(
        self,
        id: str,
        *,
        vault_ids: SequenceNotStr[str] | Omit = omit,
        vault_scopes: Iterable[session_replace_scope_params.VaultScope] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Stops the conversation worker, applies a newly authorized object scope, revokes
        its prior managed credential, and resumes the same native conversation in its
        existing workspace.

        Args:
          vault_ids: Legacy whole-vault scope. Mutually exclusive with vaultScopes.

          vault_scopes: Authoritative object allowlist for the next and later turns.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._put(
            path_template("/linc/v1/sessions/{id}/scope", id=id),
            body=maybe_transform(
                {
                    "vault_ids": vault_ids,
                    "vault_scopes": vault_scopes,
                },
                session_replace_scope_params.SessionReplaceScopeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def retrieve_chunks(
        self,
        id: str,
        *,
        end: int | Omit = omit,
        start: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Returns full indexed conversation chunks by 0-based chunk index (maximum 10
        chunks per call) to expand surrounding context around a session search hit.

        Args:
          end: 0-based ending chunk index (inclusive). Defaults to start. Maximum window is 10
              chunks.

          start: 0-based starting chunk index (inclusive).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._get(
            path_template("/linc/v1/sessions/{id}/chunks", id=id),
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
                    session_retrieve_chunks_params.SessionRetrieveChunksParams,
                ),
            ),
            cast_to=NoneType,
        )

    def retrieve_events(
        self,
        id: str,
        *,
        after_seq: int | Omit = omit,
        cursor: int | Omit = omit,
        exclude_event_types: SequenceNotStr[str] | Omit = omit,
        limit: int | Omit = omit,
        order: Literal["asc", "desc"] | Omit = omit,
        types: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Returns persisted native Pi/Linc event envelopes after the requested cursor.
        Live delivery is handled by the Linc stream service.

        Args:
          after_seq: Alias for cursor. Ignored when cursor is also provided.

          cursor: Replay events with a sequence number greater than this cursor.

          exclude_event_types: Comma-separated Linc event types to omit from replay.

          limit: Maximum number of events to return.

          order: asc (default) replays oldest first. desc returns the newest events first, still
              after the cursor, so a small limit reads only the latest events.

          types: Comma-separated Linc event types to return; other types are omitted.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._get(
            path_template("/linc/v1/sessions/{id}/events", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after_seq": after_seq,
                        "cursor": cursor,
                        "exclude_event_types": exclude_event_types,
                        "limit": limit,
                        "order": order,
                        "types": types,
                    },
                    session_retrieve_events_params.SessionRetrieveEventsParams,
                ),
            ),
            cast_to=NoneType,
        )

    def retrieve_messages(
        self,
        id: str,
        *,
        after_seq: int | Omit = omit,
        cursor: int | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Returns completed Pi/Linc message entries derived from durable native Linc
        events. This is the stable session-message read model for callers that need to
        persist or recover chat history without depending on a live SSE stream.

        Args:
          after_seq: Alias for cursor. Ignored when cursor is also provided.

          cursor: Replay messages with a source event sequence number greater than this cursor.

          limit: Maximum number of source events to scan for completed messages.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._get(
            path_template("/linc/v1/sessions/{id}/messages", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after_seq": after_seq,
                        "cursor": cursor,
                        "limit": limit,
                    },
                    session_retrieve_messages_params.SessionRetrieveMessagesParams,
                ),
            ),
            cast_to=NoneType,
        )

    def retrieve_state(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Get native Linc session state

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._get(
            path_template("/linc/v1/sessions/{id}/state", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def search(
        self,
        *,
        query: str,
        exclude_session_ids: SequenceNotStr[str] | Omit = omit,
        max_chunks_per_session: int | Omit = omit,
        method: Literal["hybrid", "vector", "lexical"] | Omit = omit,
        owner_key: str | Omit = omit,
        session_ids: SequenceNotStr[str] | Omit = omit,
        since: Union[str, datetime] | Omit = omit,
        tags: Dict[str, str] | Omit = omit,
        top_k: int | Omit = omit,
        until: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Search across indexed Linc conversation chunks using parallel semantic vector
        search (casemark/embed-v2) and full-text lexical search (english + normalized
        simple tokens for hard numbers, phone numbers, dates, and codes), fused via
        Reciprocal Rank Fusion.

        Args:
          query: Search query (concepts, ideas, decisions, or hard numbers).

          exclude_session_ids: Optional Linc session IDs to exclude (for example, the active session).

          owner_key: Optional opaque owner scope set at session creation.

          session_ids: Optional allowlist of Linc session IDs to search.

          since: Optional inclusive lower bound on chunk message timestamp (ISO-8601).

          tags: Optional flat key-value tag filter (JSONB containment).

          until: Optional inclusive upper bound on chunk message timestamp (ISO-8601).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            "/linc/v1/sessions/search",
            body=maybe_transform(
                {
                    "query": query,
                    "exclude_session_ids": exclude_session_ids,
                    "max_chunks_per_session": max_chunks_per_session,
                    "method": method,
                    "owner_key": owner_key,
                    "session_ids": session_ids,
                    "since": since,
                    "tags": tags,
                    "top_k": top_k,
                    "until": until,
                },
                session_search_params.SessionSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def send_rpc(
        self,
        path_id: str,
        *,
        type: str,
        body_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Forwards a native Pi/Linc RPC command object to the sandbox-local Linc bridge
        unchanged. The route returns after Pi accepts or rejects the command; native
        events are read through the events endpoint.

        Args:
          type: Native Pi/Linc RPC command type. Prompt commands also require a string id for
              idempotency.

          body_id: Command idempotency key. Required when type is prompt.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not path_id:
            raise ValueError(f"Expected a non-empty value for `path_id` but received {path_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/linc/v1/sessions/{path_id}/rpc", path_id=path_id),
            body=maybe_transform(
                {
                    "type": type,
                    "body_id": body_id,
                },
                session_send_rpc_params.SessionSendRpcParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncSessionsResource(AsyncAPIResource):
    """Durable, stateful legal agent sessions with sandboxed tools and files"""

    @cached_property
    def with_raw_response(self) -> AsyncSessionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/CaseMark/casedev-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSessionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSessionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/CaseMark/casedev-python#with_streaming_response
        """
        return AsyncSessionsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        capability_policy: Literal["read_only"] | Omit = omit,
        conversation_key: str | Omit = omit,
        document_template_slugs: Optional[SequenceNotStr[str]] | Omit = omit,
        extensions: Optional[Iterable[session_create_params.Extension]] | Omit = omit,
        idle_timeout_ms: Optional[int] | Omit = omit,
        include_document_templates: Optional[bool] | Omit = omit,
        index_enabled: bool | Omit = omit,
        model: Optional[str] | Omit = omit,
        model_fallbacks: SequenceNotStr[str] | Omit = omit,
        owner_key: Optional[str] | Omit = omit,
        runtime_retention: Literal["indefinite"] | Omit = omit,
        runtime_retention_days: int | Omit = omit,
        scoped_api_key: Optional[str] | Omit = omit,
        service_tier: Literal["default", "priority"] | Omit = omit,
        skills_delivery: Literal["local", "mcp"] | Omit = omit,
        skill_slugs: Optional[SequenceNotStr[str]] | Omit = omit,
        tags: Optional[Dict[str, str]] | Omit = omit,
        title: str | Omit = omit,
        vault_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        vault_scopes: Optional[Iterable[session_create_params.VaultScope]] | Omit = omit,
        workspace_key: str | Omit = omit,
        ai_reporting_tags: str | Omit = omit,
        ai_reporting_user: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Creates a native Linc session in a sandboxed runtime with scoped Case.dev
        credentials. This endpoint starts the sandbox actor only; messages and event
        replay use separate endpoints.

        Args:
          capability_policy: Optional server-enforced capability profile. read_only grants only
              retrieval/inference service reads; session event ingestion remains bound to the
              exact managed runtime credential.

          conversation_key: Stable conversation identity within workspaceKey. Required in workspace mode and
              idempotent for repeated creates.

          document_template_slugs: Specific document template slugs to inject into the using-document-templates
              skill.

          extensions: Optional caller-supplied executable tool files to install into .linc/extensions/
              before the agent starts. Only supported for standalone sessions without
              capabilityPolicy: read_only. Rejected with a 400 on persistent
              (workspaceKey/conversationKey) or read_only sessions. At most 10 files, 64KB
              each, 256KB total. Extension destinations and content hashes are recorded in the
              session-created audit event; raw code is not logged.

          include_document_templates: When true, inject all active org document templates into the
              using-document-templates skill.

          index_enabled: Opt-in flag enabling asynchronous conversation chunking and hybrid RAG indexing
              after each agent turn completes.

          model_fallbacks: Optional ordered availability fallbacks for this session. Requires an explicit
              model. An empty array disables fallbacks; omission preserves existing runtime
              behavior. Linc switches within the same session, preserving context.

          owner_key: Optional caller-defined opaque owner identifier used to scope cross-session
              hybrid RAG search.

          runtime_retention: indefinite keeps the runtime and its saved state until the session (or, in
              workspace mode, its last conversation) is deleted, so a chat can resume after
              any idle gap. The default in workspace mode; standalone chats opt in with it,
              one-off runs leave it unset. Raises an existing workspace to indefinite.
              Mutually exclusive with runtimeRetentionDays.

          runtime_retention_days: Days the runtime and its saved state are kept after the last activity. Defaults
              to 1 for standalone sessions; workspace-mode conversations (workspaceKey) and
              the C3 system key default to indefinite (see runtimeRetention). Once they are
              deleted, commands to the session answer 410 linc_runtime_expired; its events
              stay readable. A workspace keeps the value it was created with; a larger value
              on a later conversation raises it. Applies to Vercel Sandbox runtimes; accepted
              and stored on Daytona, where it has no effect. Mutually exclusive with
              runtimeRetention.

          scoped_api_key: Optional caller-provided scoped Case.dev API key for the runtime.

          service_tier: Processing tier for eligible OpenAI GPT models. Priority provides lower latency
              at premium cost.

          skills_delivery: Defaults to local preinstallation. MCP is an opt-in, org-allowlisted rollout on
              a separately pinned image; requires a new standalone session and no skillSlugs
              preinstallation. Execution remains content-approval gated.

          skill_slugs: Skills API slugs to install into the runtime sandbox before the native session
              starts.

          tags: Optional flat string key-value tags stored on indexed session chunks for caller
              filtering.

          vault_ids: Legacy explicit whole-vault scope. Mutually exclusive with vaultScopes.

          vault_scopes: Exact object allowlist per vault. Empty objectIds denies object access for that
              vault. Mutually exclusive with vaultIds.

          workspace_key: Opt-in persistent workspace identity. Requires conversationKey. Omit both fields
              to preserve isolated legacy session behavior.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        extra_headers = {
            **strip_not_given(
                {
                    "ai-reporting-tags": ai_reporting_tags,
                    "ai-reporting-user": ai_reporting_user,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._post(
            "/linc/v1/sessions",
            body=await async_maybe_transform(
                {
                    "capability_policy": capability_policy,
                    "conversation_key": conversation_key,
                    "document_template_slugs": document_template_slugs,
                    "extensions": extensions,
                    "idle_timeout_ms": idle_timeout_ms,
                    "include_document_templates": include_document_templates,
                    "index_enabled": index_enabled,
                    "model": model,
                    "model_fallbacks": model_fallbacks,
                    "owner_key": owner_key,
                    "runtime_retention": runtime_retention,
                    "runtime_retention_days": runtime_retention_days,
                    "scoped_api_key": scoped_api_key,
                    "service_tier": service_tier,
                    "skills_delivery": skills_delivery,
                    "skill_slugs": skill_slugs,
                    "tags": tags,
                    "title": title,
                    "vault_ids": vault_ids,
                    "vault_scopes": vault_scopes,
                    "workspace_key": workspace_key,
                },
                session_create_params.SessionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def delete(
        self,
        id: str,
        *,
        reason: Literal[
            "user_deleted", "replaced_scope_changed", "replaced_missing_session", "replaced_runtime_unavailable"
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        End native Linc session

        Args:
          reason: Why the session is being ended; recorded in the linc.session.ended event
              payload. Unknown values fall back to user*deleted. The replaced*\\** values
              distinguish automatic session replacement (e.g. by C3) from a user-initiated
              deletion.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/linc/v1/sessions/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"reason": reason}, session_delete_params.SessionDeleteParams),
            ),
            cast_to=NoneType,
        )

    async def cancel(
        self,
        id: str,
        *,
        clear_queue: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Sends an abort RPC to the session runtime, ending the current turn while keeping
        the session alive. Body handling is intentionally lenient — cancel is a stop
        control, so unknown fields are ignored and an invalid or missing body is treated
        as empty rather than rejected.

        Args:
          clear_queue: Also clear queued steering/follow-up messages so the abort leaves the agent
              fully idle. Cleared texts are returned in the `response.data.clearedQueue` field
              of the response body. Without it, messages still queued when the abort settles
              are auto-continued as a new run. Runtimes older than the Linc release that
              supports this flag ignore it: the abort still happens but the queue is left
              untouched.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/linc/v1/sessions/{id}/cancel", id=id),
            body=await async_maybe_transform({"clear_queue": clear_queue}, session_cancel_params.SessionCancelParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def delete_index(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Removes all indexed conversation chunks for an owned Linc session and resets its
        indexing watermark.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/linc/v1/sessions/{id}/index", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def delete_owner_index(
        self,
        *,
        owner_key: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Removes all indexed conversation chunks belonging to the caller organization and
        ownerKey. Intended for user deletion and privacy compliance.

        Args:
          owner_key: Opaque ownerKey whose indexed chunks should be purged.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            "/linc/v1/sessions/index",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"owner_key": owner_key}, session_delete_owner_index_params.SessionDeleteOwnerIndexParams
                ),
            ),
            cast_to=NoneType,
        )

    async def index(
        self,
        id: str,
        *,
        force_reindex: bool | Omit = omit,
        owner_key: Optional[str] | Omit = omit,
        sync: bool | Omit = omit,
        tags: Optional[Dict[str, str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Enqueues (or runs synchronously when sync=true) incremental conversation
        chunking and embedding for an owned Linc session.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/linc/v1/sessions/{id}/index", id=id),
            body=await async_maybe_transform(
                {
                    "force_reindex": force_reindex,
                    "owner_key": owner_key,
                    "sync": sync,
                    "tags": tags,
                },
                session_index_params.SessionIndexParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def ingest_events(
        self,
        id: str,
        *,
        frames: Iterable[session_ingest_events_params.Frame],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Runtime ingest endpoint for sandbox runtimes.

        Frames are persisted for replay;
        terminal frames emit the durable Linc session ended webhook.

        Args:
          frames: Native Linc event frames to persist for replay.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/linc/v1/sessions/{id}/events/ingest", id=id),
            body=await async_maybe_transform(
                {"frames": frames}, session_ingest_events_params.SessionIngestEventsParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def replace_scope(
        self,
        id: str,
        *,
        vault_ids: SequenceNotStr[str] | Omit = omit,
        vault_scopes: Iterable[session_replace_scope_params.VaultScope] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Stops the conversation worker, applies a newly authorized object scope, revokes
        its prior managed credential, and resumes the same native conversation in its
        existing workspace.

        Args:
          vault_ids: Legacy whole-vault scope. Mutually exclusive with vaultScopes.

          vault_scopes: Authoritative object allowlist for the next and later turns.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._put(
            path_template("/linc/v1/sessions/{id}/scope", id=id),
            body=await async_maybe_transform(
                {
                    "vault_ids": vault_ids,
                    "vault_scopes": vault_scopes,
                },
                session_replace_scope_params.SessionReplaceScopeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def retrieve_chunks(
        self,
        id: str,
        *,
        end: int | Omit = omit,
        start: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Returns full indexed conversation chunks by 0-based chunk index (maximum 10
        chunks per call) to expand surrounding context around a session search hit.

        Args:
          end: 0-based ending chunk index (inclusive). Defaults to start. Maximum window is 10
              chunks.

          start: 0-based starting chunk index (inclusive).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._get(
            path_template("/linc/v1/sessions/{id}/chunks", id=id),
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
                    session_retrieve_chunks_params.SessionRetrieveChunksParams,
                ),
            ),
            cast_to=NoneType,
        )

    async def retrieve_events(
        self,
        id: str,
        *,
        after_seq: int | Omit = omit,
        cursor: int | Omit = omit,
        exclude_event_types: SequenceNotStr[str] | Omit = omit,
        limit: int | Omit = omit,
        order: Literal["asc", "desc"] | Omit = omit,
        types: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Returns persisted native Pi/Linc event envelopes after the requested cursor.
        Live delivery is handled by the Linc stream service.

        Args:
          after_seq: Alias for cursor. Ignored when cursor is also provided.

          cursor: Replay events with a sequence number greater than this cursor.

          exclude_event_types: Comma-separated Linc event types to omit from replay.

          limit: Maximum number of events to return.

          order: asc (default) replays oldest first. desc returns the newest events first, still
              after the cursor, so a small limit reads only the latest events.

          types: Comma-separated Linc event types to return; other types are omitted.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._get(
            path_template("/linc/v1/sessions/{id}/events", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "after_seq": after_seq,
                        "cursor": cursor,
                        "exclude_event_types": exclude_event_types,
                        "limit": limit,
                        "order": order,
                        "types": types,
                    },
                    session_retrieve_events_params.SessionRetrieveEventsParams,
                ),
            ),
            cast_to=NoneType,
        )

    async def retrieve_messages(
        self,
        id: str,
        *,
        after_seq: int | Omit = omit,
        cursor: int | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Returns completed Pi/Linc message entries derived from durable native Linc
        events. This is the stable session-message read model for callers that need to
        persist or recover chat history without depending on a live SSE stream.

        Args:
          after_seq: Alias for cursor. Ignored when cursor is also provided.

          cursor: Replay messages with a source event sequence number greater than this cursor.

          limit: Maximum number of source events to scan for completed messages.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._get(
            path_template("/linc/v1/sessions/{id}/messages", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "after_seq": after_seq,
                        "cursor": cursor,
                        "limit": limit,
                    },
                    session_retrieve_messages_params.SessionRetrieveMessagesParams,
                ),
            ),
            cast_to=NoneType,
        )

    async def retrieve_state(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Get native Linc session state

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._get(
            path_template("/linc/v1/sessions/{id}/state", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def search(
        self,
        *,
        query: str,
        exclude_session_ids: SequenceNotStr[str] | Omit = omit,
        max_chunks_per_session: int | Omit = omit,
        method: Literal["hybrid", "vector", "lexical"] | Omit = omit,
        owner_key: str | Omit = omit,
        session_ids: SequenceNotStr[str] | Omit = omit,
        since: Union[str, datetime] | Omit = omit,
        tags: Dict[str, str] | Omit = omit,
        top_k: int | Omit = omit,
        until: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Search across indexed Linc conversation chunks using parallel semantic vector
        search (casemark/embed-v2) and full-text lexical search (english + normalized
        simple tokens for hard numbers, phone numbers, dates, and codes), fused via
        Reciprocal Rank Fusion.

        Args:
          query: Search query (concepts, ideas, decisions, or hard numbers).

          exclude_session_ids: Optional Linc session IDs to exclude (for example, the active session).

          owner_key: Optional opaque owner scope set at session creation.

          session_ids: Optional allowlist of Linc session IDs to search.

          since: Optional inclusive lower bound on chunk message timestamp (ISO-8601).

          tags: Optional flat key-value tag filter (JSONB containment).

          until: Optional inclusive upper bound on chunk message timestamp (ISO-8601).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            "/linc/v1/sessions/search",
            body=await async_maybe_transform(
                {
                    "query": query,
                    "exclude_session_ids": exclude_session_ids,
                    "max_chunks_per_session": max_chunks_per_session,
                    "method": method,
                    "owner_key": owner_key,
                    "session_ids": session_ids,
                    "since": since,
                    "tags": tags,
                    "top_k": top_k,
                    "until": until,
                },
                session_search_params.SessionSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def send_rpc(
        self,
        path_id: str,
        *,
        type: str,
        body_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Forwards a native Pi/Linc RPC command object to the sandbox-local Linc bridge
        unchanged. The route returns after Pi accepts or rejects the command; native
        events are read through the events endpoint.

        Args:
          type: Native Pi/Linc RPC command type. Prompt commands also require a string id for
              idempotency.

          body_id: Command idempotency key. Required when type is prompt.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not path_id:
            raise ValueError(f"Expected a non-empty value for `path_id` but received {path_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/linc/v1/sessions/{path_id}/rpc", path_id=path_id),
            body=await async_maybe_transform(
                {
                    "type": type,
                    "body_id": body_id,
                },
                session_send_rpc_params.SessionSendRpcParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class SessionsResourceWithRawResponse:
    def __init__(self, sessions: SessionsResource) -> None:
        self._sessions = sessions

        self.create = to_raw_response_wrapper(
            sessions.create,
        )
        self.delete = to_raw_response_wrapper(
            sessions.delete,
        )
        self.cancel = to_raw_response_wrapper(
            sessions.cancel,
        )
        self.delete_index = to_raw_response_wrapper(
            sessions.delete_index,
        )
        self.delete_owner_index = to_raw_response_wrapper(
            sessions.delete_owner_index,
        )
        self.index = to_raw_response_wrapper(
            sessions.index,
        )
        self.ingest_events = to_raw_response_wrapper(
            sessions.ingest_events,
        )
        self.replace_scope = to_raw_response_wrapper(
            sessions.replace_scope,
        )
        self.retrieve_chunks = to_raw_response_wrapper(
            sessions.retrieve_chunks,
        )
        self.retrieve_events = to_raw_response_wrapper(
            sessions.retrieve_events,
        )
        self.retrieve_messages = to_raw_response_wrapper(
            sessions.retrieve_messages,
        )
        self.retrieve_state = to_raw_response_wrapper(
            sessions.retrieve_state,
        )
        self.search = to_raw_response_wrapper(
            sessions.search,
        )
        self.send_rpc = to_raw_response_wrapper(
            sessions.send_rpc,
        )


class AsyncSessionsResourceWithRawResponse:
    def __init__(self, sessions: AsyncSessionsResource) -> None:
        self._sessions = sessions

        self.create = async_to_raw_response_wrapper(
            sessions.create,
        )
        self.delete = async_to_raw_response_wrapper(
            sessions.delete,
        )
        self.cancel = async_to_raw_response_wrapper(
            sessions.cancel,
        )
        self.delete_index = async_to_raw_response_wrapper(
            sessions.delete_index,
        )
        self.delete_owner_index = async_to_raw_response_wrapper(
            sessions.delete_owner_index,
        )
        self.index = async_to_raw_response_wrapper(
            sessions.index,
        )
        self.ingest_events = async_to_raw_response_wrapper(
            sessions.ingest_events,
        )
        self.replace_scope = async_to_raw_response_wrapper(
            sessions.replace_scope,
        )
        self.retrieve_chunks = async_to_raw_response_wrapper(
            sessions.retrieve_chunks,
        )
        self.retrieve_events = async_to_raw_response_wrapper(
            sessions.retrieve_events,
        )
        self.retrieve_messages = async_to_raw_response_wrapper(
            sessions.retrieve_messages,
        )
        self.retrieve_state = async_to_raw_response_wrapper(
            sessions.retrieve_state,
        )
        self.search = async_to_raw_response_wrapper(
            sessions.search,
        )
        self.send_rpc = async_to_raw_response_wrapper(
            sessions.send_rpc,
        )


class SessionsResourceWithStreamingResponse:
    def __init__(self, sessions: SessionsResource) -> None:
        self._sessions = sessions

        self.create = to_streamed_response_wrapper(
            sessions.create,
        )
        self.delete = to_streamed_response_wrapper(
            sessions.delete,
        )
        self.cancel = to_streamed_response_wrapper(
            sessions.cancel,
        )
        self.delete_index = to_streamed_response_wrapper(
            sessions.delete_index,
        )
        self.delete_owner_index = to_streamed_response_wrapper(
            sessions.delete_owner_index,
        )
        self.index = to_streamed_response_wrapper(
            sessions.index,
        )
        self.ingest_events = to_streamed_response_wrapper(
            sessions.ingest_events,
        )
        self.replace_scope = to_streamed_response_wrapper(
            sessions.replace_scope,
        )
        self.retrieve_chunks = to_streamed_response_wrapper(
            sessions.retrieve_chunks,
        )
        self.retrieve_events = to_streamed_response_wrapper(
            sessions.retrieve_events,
        )
        self.retrieve_messages = to_streamed_response_wrapper(
            sessions.retrieve_messages,
        )
        self.retrieve_state = to_streamed_response_wrapper(
            sessions.retrieve_state,
        )
        self.search = to_streamed_response_wrapper(
            sessions.search,
        )
        self.send_rpc = to_streamed_response_wrapper(
            sessions.send_rpc,
        )


class AsyncSessionsResourceWithStreamingResponse:
    def __init__(self, sessions: AsyncSessionsResource) -> None:
        self._sessions = sessions

        self.create = async_to_streamed_response_wrapper(
            sessions.create,
        )
        self.delete = async_to_streamed_response_wrapper(
            sessions.delete,
        )
        self.cancel = async_to_streamed_response_wrapper(
            sessions.cancel,
        )
        self.delete_index = async_to_streamed_response_wrapper(
            sessions.delete_index,
        )
        self.delete_owner_index = async_to_streamed_response_wrapper(
            sessions.delete_owner_index,
        )
        self.index = async_to_streamed_response_wrapper(
            sessions.index,
        )
        self.ingest_events = async_to_streamed_response_wrapper(
            sessions.ingest_events,
        )
        self.replace_scope = async_to_streamed_response_wrapper(
            sessions.replace_scope,
        )
        self.retrieve_chunks = async_to_streamed_response_wrapper(
            sessions.retrieve_chunks,
        )
        self.retrieve_events = async_to_streamed_response_wrapper(
            sessions.retrieve_events,
        )
        self.retrieve_messages = async_to_streamed_response_wrapper(
            sessions.retrieve_messages,
        )
        self.retrieve_state = async_to_streamed_response_wrapper(
            sessions.retrieve_state,
        )
        self.search = async_to_streamed_response_wrapper(
            sessions.search,
        )
        self.send_rpc = async_to_streamed_response_wrapper(
            sessions.send_rpc,
        )
