from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ide_configuration import IdeConfiguration, IdeConfigurationDict


class V1SpacesProjectsDevEnvironmentsIdRequest(SdkBaseModel):
    alias: Optional[str] = UNSET
    """The user-specified alias for the Dev Environment. Changing this value will not cause a restart."""

    ides: Optional[list[IdeConfiguration]] = UNSET
    """Information about the integrated development environment (IDE) configured for a Dev Environment."""

    instance_type: Optional[str] = Field(default=UNSET, alias="instanceType")
    """The Amazon EC2 instace type to use for the Dev Environment. Changing this value will cause a restart of the Dev
    Environment if it is running."""

    inactivity_timeout_minutes: Optional[int] = Field(default=UNSET, alias="inactivityTimeoutMinutes")
    """The amount of time the Dev Environment will run without any activity detected before stopping, in minutes. Only
    whole integers are allowed. Dev Environments consume compute minutes when running. Changing this value will cause a
    restart of the Dev Environment if it is running."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A user-specified idempotency token. Idempotency ensures that an API request completes only once. With an
    idempotent request, if the original request completes successfully, the subsequent retries return the result from
    the original successful request and have no additional effect."""


class V1SpacesProjectsDevEnvironmentsIdRequestDict(TypedDict):
    alias: NotRequired[str]
    ides: NotRequired[list[IdeConfigurationDict]]
    instance_type: NotRequired[str]
    inactivity_timeout_minutes: NotRequired[int]
    client_token: NotRequired[str]
