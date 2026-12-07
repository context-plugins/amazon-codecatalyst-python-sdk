from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSourceRepositoryResponse(SdkBaseModel):
    space_name: str = Field(alias="spaceName")
    """The name of the space."""

    project_name: str = Field(alias="projectName")
    """The name of the project in the space."""

    name: str
    """The name of the repository."""


class DeleteSourceRepositoryResponseDict(TypedDict):
    space_name: str
    project_name: str
    name: str
