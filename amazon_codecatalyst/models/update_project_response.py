from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateProjectResponse(SdkBaseModel):
    space_name: Optional[str] = Field(default=UNSET, alias="spaceName")
    """The name of the space."""

    name: Optional[str] = UNSET
    """The name of the project."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The friendly name of the project displayed to users in Amazon CodeCatalyst."""

    description: Optional[str] = UNSET
    """The description of the project."""


class UpdateProjectResponseDict(TypedDict):
    space_name: NotRequired[str]
    name: NotRequired[str]
    display_name: NotRequired[str]
    description: NotRequired[str]
