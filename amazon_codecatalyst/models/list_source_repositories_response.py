from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_source_repositories_item import ListSourceRepositoriesItem, ListSourceRepositoriesItemDict


class ListSourceRepositoriesResponse(SdkBaseModel):
    items: Optional[list[ListSourceRepositoriesItem]] = UNSET
    """Information about the source repositories."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token returned from a call to this API to indicate the next batch of results to return, if any."""


class ListSourceRepositoriesResponseDict(TypedDict):
    items: NotRequired[list[ListSourceRepositoriesItemDict]]
    next_token: NotRequired[str]
