from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetSourceRepositoryResponse(SdkBaseModel):
    space_name: str = Field(alias="spaceName")
    """The name of the space."""

    project_name: str = Field(alias="projectName")
    """The name of the project in the space."""

    name: str
    """The name of the source repository."""

    description: Optional[str] = UNSET
    """The description of the source repository."""

    last_updated_time: RFC3339DateTime = Field(alias="lastUpdatedTime")
    """The time the source repository was last updated, in coordinated universal time (UTC) timestamp format as
    specified in RFC 3339."""

    created_time: RFC3339DateTime = Field(alias="createdTime")
    """The time the source repository was created, in coordinated universal time (UTC) timestamp format as specified in
    RFC 3339."""


class GetSourceRepositoryResponseDict(TypedDict):
    space_name: str
    project_name: str
    name: str
    description: NotRequired[str]
    last_updated_time: RFC3339DateTime
    created_time: RFC3339DateTime
