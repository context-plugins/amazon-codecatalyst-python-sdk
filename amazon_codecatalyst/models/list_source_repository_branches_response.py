from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_source_repository_branches_item import ListSourceRepositoryBranchesItem, ListSourceRepositoryBranchesItemDict


class ListSourceRepositoryBranchesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token returned from a call to this API to indicate the next batch of results to return, if any."""

    items: list[ListSourceRepositoryBranchesItem]
    """Information about the source branches."""


class ListSourceRepositoryBranchesResponseDict(TypedDict):
    next_token: NotRequired[str]
    items: list[ListSourceRepositoryBranchesItemDict]
