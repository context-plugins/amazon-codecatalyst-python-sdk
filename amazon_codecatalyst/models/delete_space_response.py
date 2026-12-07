from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteSpaceResponse(SdkBaseModel):
    name: str
    """The name of the space."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The friendly name of the space displayed to users of the space in Amazon CodeCatalyst."""


class DeleteSpaceResponseDict(TypedDict):
    name: str
    display_name: NotRequired[str]
