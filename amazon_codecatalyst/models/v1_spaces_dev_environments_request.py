from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class V1SpacesDevEnvironmentsRequest(SdkBaseModel):
    project_name: Optional[str] = Field(default=UNSET, alias="projectName")
    """The name of the project in the space."""

    filters: Optional[list[Filter]] = UNSET
    """Information about filters to apply to narrow the results returned in the list."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token returned from a call to this API to indicate the next batch of results to return, if any."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to show in a single call to this API. If the number of results is larger than the
    number you specified, the response will include a NextToken element, which you can use to obtain additional
    results."""


class V1SpacesDevEnvironmentsRequestDict(TypedDict):
    project_name: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
