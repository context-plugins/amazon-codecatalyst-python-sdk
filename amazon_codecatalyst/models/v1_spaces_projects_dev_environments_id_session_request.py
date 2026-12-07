from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .dev_environment_session_configuration import (
    DevEnvironmentSessionConfiguration,
    DevEnvironmentSessionConfigurationDict,
)


class V1SpacesProjectsDevEnvironmentsIdSessionRequest(SdkBaseModel):
    session_configuration: DevEnvironmentSessionConfiguration = Field(alias="sessionConfiguration")


class V1SpacesProjectsDevEnvironmentsIdSessionRequestDict(TypedDict):
    session_configuration: DevEnvironmentSessionConfigurationDict
