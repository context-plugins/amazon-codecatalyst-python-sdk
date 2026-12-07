from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dev_environment_repository_summary import DevEnvironmentRepositorySummary, DevEnvironmentRepositorySummaryDict
from .ide import Ide, IdeDict
from .persistent_storage import PersistentStorage, PersistentStorageDict


class GetDevEnvironmentResponse(SdkBaseModel):
    space_name: str = Field(alias="spaceName")
    """The name of the space."""

    project_name: str = Field(alias="projectName")
    """The name of the project in the space."""

    id: str
    """The system-generated unique ID of the Dev Environment."""

    last_updated_time: RFC3339DateTime = Field(alias="lastUpdatedTime")
    """The time when the Dev Environment was last updated, in coordinated universal time (UTC) timestamp format as
    specified in RFC 3339."""

    creator_id: str = Field(alias="creatorId")
    """The system-generated unique ID of the user who created the Dev Environment."""

    status: str
    """The current status of the Dev Environment."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the status."""

    repositories: list[DevEnvironmentRepositorySummary]
    """The source repository that contains the branch cloned into the Dev Environment."""

    alias: Optional[str] = UNSET
    """The user-specified alias for the Dev Environment."""

    ides: Optional[list[Ide]] = UNSET
    """Information about the integrated development environment (IDE) configured for the Dev Environment."""

    instance_type: str = Field(alias="instanceType")
    """The Amazon EC2 instace type to use for the Dev Environment."""

    inactivity_timeout_minutes: int = Field(alias="inactivityTimeoutMinutes")
    """The amount of time the Dev Environment will run without any activity detected before stopping, in minutes."""

    persistent_storage: PersistentStorage = Field(alias="persistentStorage")
    vpc_connection_name: Optional[str] = Field(default=UNSET, alias="vpcConnectionName")
    """The name of the connection used to connect to Amazon VPC used when the Dev Environment was created, if any."""


class GetDevEnvironmentResponseDict(TypedDict):
    space_name: str
    project_name: str
    id: str
    last_updated_time: RFC3339DateTime
    creator_id: str
    status: str
    status_reason: NotRequired[str]
    repositories: list[DevEnvironmentRepositorySummaryDict]
    alias: NotRequired[str]
    ides: NotRequired[list[IdeDict]]
    instance_type: str
    inactivity_timeout_minutes: int
    persistent_storage: PersistentStorageDict
    vpc_connection_name: NotRequired[str]
