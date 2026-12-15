# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["SessionRetrieveChunksParams"]


class SessionRetrieveChunksParams(TypedDict, total=False):
    end: int
    """0-based ending chunk index (inclusive).

    Defaults to start. Maximum window is 10 chunks.
    """

    start: int
    """0-based starting chunk index (inclusive)."""
