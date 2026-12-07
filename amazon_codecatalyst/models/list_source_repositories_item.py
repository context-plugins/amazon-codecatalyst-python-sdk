from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ListSourceRepositoriesItem(SdkBaseModel):
    id: str
    """The system-generated unique ID of the source repository."""

    name: str
    """The name of the source repository."""

    description: Optional[str] = UNSET
    """The description of the repository, if any."""

    last_updated_time: RFC3339DateTime = Field(alias="lastUpdatedTime")
    """The time the source repository was last updated, in coordinated universal time (UTC) timestamp format as
    specified in RFC 3339."""

    created_time: RFC3339DateTime = Field(alias="createdTime")
    """The time the source repository was created, in coordinated universal time (UTC) timestamp format as specified in
    RFC 3339."""


class ListSourceRepositoriesItemDict(TypedDict):
    id: str
    name: str
    description: NotRequired[str]
    last_updated_time: RFC3339DateTime
    created_time: RFC3339DateTime
