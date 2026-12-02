# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["ConnectionCreateMicrosoftAdminApprovalParams"]


class ConnectionCreateMicrosoftAdminApprovalParams(TypedDict, total=False):
    tenant: str
    """
    Microsoft organization to approve: its verified domain (for example, the domain
    of the member's work email) or tenant ID.
    """

    x_case_connector_subject: Annotated[str, PropertyInfo(alias="x-case-connector-subject")]
