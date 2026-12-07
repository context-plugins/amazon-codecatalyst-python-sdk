from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dev_environment_summary import DevEnvironmentSummary, DevEnvironmentSummaryDict


class ListDevEnvironmentsResponse(SdkBaseModel):
    items: list[DevEnvironmentSummary]
    """Information about the Dev Environments in a project."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token returned from a call to this API to indicate the next batch of results to return, if any."""


class ListDevEnvironmentsResponseDict(TypedDict):
    items: list[DevEnvironmentSummaryDict]
    next_token: NotRequired[str]
