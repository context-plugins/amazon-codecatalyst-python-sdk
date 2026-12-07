from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .project_summary import ProjectSummary, ProjectSummaryDict


class ListProjectsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token returned from a call to this API to indicate the next batch of results to return, if any."""

    items: Optional[list[ProjectSummary]] = UNSET
    """Information about the projects."""


class ListProjectsResponseDict(TypedDict):
    next_token: NotRequired[str]
    items: NotRequired[list[ProjectSummaryDict]]
