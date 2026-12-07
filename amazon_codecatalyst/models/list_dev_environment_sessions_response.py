from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dev_environment_session_summary import DevEnvironmentSessionSummary, DevEnvironmentSessionSummaryDict


class ListDevEnvironmentSessionsResponse(SdkBaseModel):
    items: list[DevEnvironmentSessionSummary]
    """Information about each session retrieved in the list."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token returned from a call to this API to indicate the next batch of results to return, if any."""


class ListDevEnvironmentSessionsResponseDict(TypedDict):
    items: list[DevEnvironmentSessionSummaryDict]
    next_token: NotRequired[str]
