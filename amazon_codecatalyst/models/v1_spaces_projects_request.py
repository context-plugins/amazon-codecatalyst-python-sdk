from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1SpacesProjectsRequest(SdkBaseModel):
    display_name: str = Field(alias="displayName")
    """The friendly name of the project that will be displayed to users."""

    description: Optional[str] = UNSET
    """The description of the project. This description will be displayed to all users of the project. We recommend
    providing a brief description of the project and its intended purpose."""


class V1SpacesProjectsRequestDict(TypedDict):
    display_name: str
    description: NotRequired[str]
