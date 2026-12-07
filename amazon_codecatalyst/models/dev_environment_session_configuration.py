from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .execute_command_session_configuration import (
    ExecuteCommandSessionConfiguration,
    ExecuteCommandSessionConfigurationDict,
)


class DevEnvironmentSessionConfiguration(SdkBaseModel):
    session_type: str = Field(alias="sessionType")
    """The type of the session."""

    execute_command_session_configuration: Optional[ExecuteCommandSessionConfiguration] = Field(
        default=UNSET, alias="executeCommandSessionConfiguration"
    )


class DevEnvironmentSessionConfigurationDict(TypedDict):
    session_type: str
    execute_command_session_configuration: NotRequired[ExecuteCommandSessionConfigurationDict]
