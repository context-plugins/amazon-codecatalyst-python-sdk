from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopDevEnvironmentSessionResponse(SdkBaseModel):
    space_name: str = Field(alias="spaceName")
    """The name of the space."""

    project_name: str = Field(alias="projectName")
    """The name of the project in the space."""

    id: str
    """The system-generated unique ID of the Dev Environment."""

    session_id: str = Field(alias="sessionId")
    """The system-generated unique ID of the Dev Environment session."""


class StopDevEnvironmentSessionResponseDict(TypedDict):
    space_name: str
    project_name: str
    id: str
    session_id: str
