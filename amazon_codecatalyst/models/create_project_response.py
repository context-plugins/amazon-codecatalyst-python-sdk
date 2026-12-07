from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateProjectResponse(SdkBaseModel):
    space_name: Optional[str] = Field(default=UNSET, alias="spaceName")
    """The name of the space."""

    name: str
    """The name of the project in the space."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The friendly name of the project."""

    description: Optional[str] = UNSET
    """The description of the project."""


class CreateProjectResponseDict(TypedDict):
    space_name: NotRequired[str]
    name: str
    display_name: NotRequired[str]
    description: NotRequired[str]
