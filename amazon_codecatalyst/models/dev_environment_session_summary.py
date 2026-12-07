from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class DevEnvironmentSessionSummary(SdkBaseModel):
    space_name: str = Field(alias="spaceName")
    """The name of the space."""

    project_name: str = Field(alias="projectName")
    """The name of the project in the space."""

    dev_environment_id: str = Field(alias="devEnvironmentId")
    """The system-generated unique ID of the Dev Environment."""

    started_time: RFC3339DateTime = Field(alias="startedTime")
    """The date and time the session started, in coordinated universal time (UTC) timestamp format as specified in RFC
    3339"""

    id: str
    """The system-generated unique ID of the Dev Environment session."""


class DevEnvironmentSessionSummaryDict(TypedDict):
    space_name: str
    project_name: str
    dev_environment_id: str
    started_time: RFC3339DateTime
    id: str
