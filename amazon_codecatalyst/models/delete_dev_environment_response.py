from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDevEnvironmentResponse(SdkBaseModel):
    space_name: str = Field(alias="spaceName")
    """The name of the space."""

    project_name: str = Field(alias="projectName")
    """The name of the project in the space."""

    id: str
    """The system-generated unique ID of the deleted Dev Environment."""


class DeleteDevEnvironmentResponseDict(TypedDict):
    space_name: str
    project_name: str
    id: str
