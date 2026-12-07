from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProjectSummary(SdkBaseModel):
    name: str
    """The name of the project in the space."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The friendly name displayed to users of the project in Amazon CodeCatalyst."""

    description: Optional[str] = UNSET
    """The description of the project."""


class ProjectSummaryDict(TypedDict):
    name: str
    display_name: NotRequired[str]
    description: NotRequired[str]
