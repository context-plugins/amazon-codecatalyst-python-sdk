from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetSpaceResponse(SdkBaseModel):
    name: str
    """The name of the space."""

    region_name: str = Field(alias="regionName")
    """The Amazon Web Services Region where the space exists."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The friendly name of the space displayed to users."""

    description: Optional[str] = UNSET
    """The description of the space."""


class GetSpaceResponseDict(TypedDict):
    name: str
    region_name: str
    display_name: NotRequired[str]
    description: NotRequired[str]
