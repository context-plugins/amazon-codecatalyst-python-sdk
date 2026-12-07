from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteProjectResponse(SdkBaseModel):
    space_name: str = Field(alias="spaceName")
    """The name of the space."""

    name: str
    """The name of the project in the space."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The friendly name displayed to users of the project in Amazon CodeCatalyst."""


class DeleteProjectResponseDict(TypedDict):
    space_name: str
    name: str
    display_name: NotRequired[str]
