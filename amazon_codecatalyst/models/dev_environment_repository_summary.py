from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DevEnvironmentRepositorySummary(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the source repository."""

    branch_name: Optional[str] = Field(default=UNSET, alias="branchName")
    """The name of the branch in a source repository cloned into the Dev Environment."""


class DevEnvironmentRepositorySummaryDict(TypedDict):
    repository_name: str
    branch_name: NotRequired[str]
