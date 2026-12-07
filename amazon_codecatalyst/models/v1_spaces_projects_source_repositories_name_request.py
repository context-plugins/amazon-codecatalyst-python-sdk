from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1SpacesProjectsSourceRepositoriesNameRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the source repository."""


class V1SpacesProjectsSourceRepositoriesNameRequestDict(TypedDict):
    description: NotRequired[str]
