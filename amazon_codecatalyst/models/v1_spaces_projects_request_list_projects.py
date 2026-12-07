from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .project_list_filter import ProjectListFilter, ProjectListFilterDict


class V1SpacesProjectsRequestListProjects(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token returned from a call to this API to indicate the next batch of results to return, if any."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to show in a single call to this API. If the number of results is larger than the
    number you specified, the response will include a NextToken element, which you can use to obtain additional
    results."""

    filters: Optional[list[ProjectListFilter]] = UNSET
    """Information about filters to apply to narrow the results returned in the list."""


class V1SpacesProjectsRequestListProjectsDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[ProjectListFilterDict]]
