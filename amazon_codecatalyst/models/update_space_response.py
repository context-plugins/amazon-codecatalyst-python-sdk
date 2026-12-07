from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateSpaceResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the space."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The friendly name of the space displayed to users in Amazon CodeCatalyst."""

    description: Optional[str] = UNSET
    """The description of the space."""


class UpdateSpaceResponseDict(TypedDict):
    name: NotRequired[str]
    display_name: NotRequired[str]
    description: NotRequired[str]
