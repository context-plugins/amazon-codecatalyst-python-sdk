from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ListSourceRepositoryBranchesItem(SdkBaseModel):
    ref: Optional[str] = UNSET
    """The Git reference name of the branch."""

    name: Optional[str] = UNSET
    """The name of the branch."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedTime")
    """The time the branch was last updated, in coordinated universal time (UTC) timestamp format as specified in RFC
    3339."""

    head_commit_id: Optional[str] = Field(default=UNSET, alias="headCommitId")
    """The commit ID of the tip of the branch at the time of the request, also known as the head commit."""


class ListSourceRepositoryBranchesItemDict(TypedDict):
    ref: NotRequired[str]
    name: NotRequired[str]
    last_updated_time: NotRequired[RFC3339DateTime]
    head_commit_id: NotRequired[str]
