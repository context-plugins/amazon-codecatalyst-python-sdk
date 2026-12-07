from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1SpacesRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the space."""


class V1SpacesRequestDict(TypedDict):
    description: NotRequired[str]
