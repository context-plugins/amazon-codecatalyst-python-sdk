from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1SpacesProjectsRequestUpdateProject(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the project."""


class V1SpacesProjectsRequestUpdateProjectDict(TypedDict):
    description: NotRequired[str]
