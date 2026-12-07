from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dev_environment_access_details import DevEnvironmentAccessDetails, DevEnvironmentAccessDetailsDict


class StartDevEnvironmentSessionResponse(SdkBaseModel):
    access_details: DevEnvironmentAccessDetails = Field(alias="accessDetails")
    session_id: Optional[str] = Field(default=UNSET, alias="sessionId")
    """The system-generated unique ID of the Dev Environment session."""

    space_name: str = Field(alias="spaceName")
    """The name of the space."""

    project_name: str = Field(alias="projectName")
    """The name of the project in the space."""

    id: str
    """The system-generated unique ID of the Dev Environment."""


class StartDevEnvironmentSessionResponseDict(TypedDict):
    access_details: DevEnvironmentAccessDetailsDict
    session_id: NotRequired[str]
    space_name: str
    project_name: str
    id: str
