from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CreateAccessTokenResponse(SdkBaseModel):
    secret: str
    """The secret value of the personal access token."""

    name: str
    """The friendly name of the personal access token."""

    expires_time: RFC3339DateTime = Field(alias="expiresTime")
    """The date and time the personal access token expires, in coordinated universal time (UTC) timestamp format as
    specified in RFC 3339. If not specified, the default is one year from creation."""

    access_token_id: str = Field(alias="accessTokenId")
    """The system-generated unique ID of the access token."""


class CreateAccessTokenResponseDict(TypedDict):
    secret: str
    name: str
    expires_time: RFC3339DateTime
    access_token_id: str
