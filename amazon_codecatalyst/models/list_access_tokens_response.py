from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_token_summary import AccessTokenSummary, AccessTokenSummaryDict


class ListAccessTokensResponse(SdkBaseModel):
    items: list[AccessTokenSummary]
    """A list of personal access tokens (PATs) associated with the calling user identity."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token returned from a call to this API to indicate the next batch of results to return, if any."""


class ListAccessTokensResponseDict(TypedDict):
    items: list[AccessTokenSummaryDict]
    next_token: NotRequired[str]
