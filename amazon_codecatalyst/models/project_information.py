from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProjectInformation(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the project in the space."""

    project_id: Optional[str] = Field(default=UNSET, alias="projectId")
    """The system-generated unique ID of the project."""


class ProjectInformationDict(TypedDict):
    name: NotRequired[str]
    project_id: NotRequired[str]
