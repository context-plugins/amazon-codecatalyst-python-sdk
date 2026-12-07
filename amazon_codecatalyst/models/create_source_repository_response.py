from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSourceRepositoryResponse(SdkBaseModel):
    space_name: str = Field(alias="spaceName")
    """The name of the space."""

    project_name: str = Field(alias="projectName")
    """The name of the project in the space."""

    name: str
    """The name of the source repository."""

    description: Optional[str] = UNSET
    """The description of the source repository."""


class CreateSourceRepositoryResponseDict(TypedDict):
    space_name: str
    project_name: str
    name: str
    description: NotRequired[str]
