from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ide_configuration import IdeConfiguration, IdeConfigurationDict
from .persistent_storage_configuration import PersistentStorageConfiguration, PersistentStorageConfigurationDict
from .repository_input import RepositoryInput, RepositoryInputDict


class V1SpacesProjectsDevEnvironmentsRequest(SdkBaseModel):
    repositories: Optional[list[RepositoryInput]] = UNSET
    """The source repository that contains the branch to clone into the Dev Environment."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A user-specified idempotency token. Idempotency ensures that an API request completes only once. With an
    idempotent request, if the original request completes successfully, the subsequent retries return the result from
    the original successful request and have no additional effect."""

    alias: Optional[str] = UNSET
    """The user-defined alias for a Dev Environment."""

    ides: Optional[list[IdeConfiguration]] = UNSET
    """Information about the integrated development environment (IDE) configured for a Dev Environment. An IDE is
    required to create a Dev Environment. For Dev Environment creation, this field contains configuration information
    and must be provided."""

    instance_type: str = Field(alias="instanceType")
    """The Amazon EC2 instace type to use for the Dev Environment."""

    inactivity_timeout_minutes: Optional[int] = Field(default=UNSET, alias="inactivityTimeoutMinutes")
    """The amount of time the Dev Environment will run without any activity detected before stopping, in minutes. Only
    whole integers are allowed. Dev Environments consume compute minutes when running."""

    persistent_storage: PersistentStorageConfiguration = Field(alias="persistentStorage")
    vpc_connection_name: Optional[str] = Field(default=UNSET, alias="vpcConnectionName")
    """The name of the connection that will be used to connect to Amazon VPC, if any."""


class V1SpacesProjectsDevEnvironmentsRequestDict(TypedDict):
    repositories: NotRequired[list[RepositoryInputDict]]
    client_token: NotRequired[str]
    alias: NotRequired[str]
    ides: NotRequired[list[IdeConfigurationDict]]
    instance_type: str
    inactivity_timeout_minutes: NotRequired[int]
    persistent_storage: PersistentStorageConfigurationDict
    vpc_connection_name: NotRequired[str]
