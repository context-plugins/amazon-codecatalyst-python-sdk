from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class V1AccessTokensRequest(SdkBaseModel):
    name: str
    """The friendly name of the personal access token."""

    expires_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expiresTime")
    """The date and time the personal access token expires, in coordinated universal time (UTC) timestamp format as
    specified in RFC 3339."""


class V1AccessTokensRequestDict(TypedDict):
    name: str
    expires_time: NotRequired[RFC3339DateTime]
