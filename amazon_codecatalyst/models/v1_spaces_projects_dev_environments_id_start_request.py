from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ide_configuration import IdeConfiguration, IdeConfigurationDict


class V1SpacesProjectsDevEnvironmentsIdStartRequest(SdkBaseModel):
    ides: Optional[list[IdeConfiguration]] = UNSET
    """Information about the integrated development environment (IDE) configured for a Dev Environment."""

    instance_type: Optional[str] = Field(default=UNSET, alias="instanceType")
    """The Amazon EC2 instace type to use for the Dev Environment."""

    inactivity_timeout_minutes: Optional[int] = Field(default=UNSET, alias="inactivityTimeoutMinutes")
    """The amount of time the Dev Environment will run without any activity detected before stopping, in minutes. Only
    whole integers are allowed. Dev Environments consume compute minutes when running."""


class V1SpacesProjectsDevEnvironmentsIdStartRequestDict(TypedDict):
    ides: NotRequired[list[IdeConfigurationDict]]
    instance_type: NotRequired[str]
    inactivity_timeout_minutes: NotRequired[int]
