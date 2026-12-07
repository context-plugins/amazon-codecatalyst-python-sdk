from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateDevEnvironmentResponse(SdkBaseModel):
    space_name: str = Field(alias="spaceName")
    """The name of the space."""

    project_name: str = Field(alias="projectName")
    """The name of the project in the space."""

    id: str
    """The system-generated unique ID of the Dev Environment."""

    vpc_connection_name: Optional[str] = Field(default=UNSET, alias="vpcConnectionName")
    """The name of the connection used to connect to Amazon VPC used when the Dev Environment was created, if any."""


class CreateDevEnvironmentResponseDict(TypedDict):
    space_name: str
    project_name: str
    id: str
    vpc_connection_name: NotRequired[str]
