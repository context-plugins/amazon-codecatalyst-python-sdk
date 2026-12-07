from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ide_configuration import IdeConfiguration, IdeConfigurationDict


class UpdateDevEnvironmentResponse(SdkBaseModel):
    id: str
    """The system-generated unique ID of the Dev Environment."""

    space_name: str = Field(alias="spaceName")
    """The name of the space."""

    project_name: str = Field(alias="projectName")
    """The name of the project in the space."""

    alias: Optional[str] = UNSET
    """The user-specified alias for the Dev Environment."""

    ides: Optional[list[IdeConfiguration]] = UNSET
    """Information about the integrated development environment (IDE) configured for the Dev Environment."""

    instance_type: Optional[str] = Field(default=UNSET, alias="instanceType")
    """The Amazon EC2 instace type to use for the Dev Environment."""

    inactivity_timeout_minutes: Optional[int] = Field(default=UNSET, alias="inactivityTimeoutMinutes")
    """The amount of time the Dev Environment will run without any activity detected before stopping, in minutes."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A user-specified idempotency token. Idempotency ensures that an API request completes only once. With an
    idempotent request, if the original request completes successfully, the subsequent retries return the result from
    the original successful request and have no additional effect."""


class UpdateDevEnvironmentResponseDict(TypedDict):
    id: str
    space_name: str
    project_name: str
    alias: NotRequired[str]
    ides: NotRequired[list[IdeConfigurationDict]]
    instance_type: NotRequired[str]
    inactivity_timeout_minutes: NotRequired[int]
    client_token: NotRequired[str]
