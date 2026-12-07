from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AccessTokenSummary(SdkBaseModel):
    id: str
    """The system-generated ID of the personal access token."""

    name: str
    """The friendly name of the personal access token."""

    expires_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expiresTime")
    """The date and time when the personal access token will expire, in coordinated universal time (UTC) timestamp
    format as specified in RFC 3339."""


class AccessTokenSummaryDict(TypedDict):
    id: str
    name: str
    expires_time: NotRequired[RFC3339DateTime]
