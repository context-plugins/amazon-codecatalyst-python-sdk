from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequest(SdkBaseModel):
    head_commit_id: Optional[str] = Field(default=UNSET, alias="headCommitId")
    """The commit ID in an existing branch from which you want to create the new branch."""


class V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequestDict(TypedDict):
    head_commit_id: NotRequired[str]
