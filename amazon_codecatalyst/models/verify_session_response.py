from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VerifySessionResponse(SdkBaseModel):
    identity: Optional[str] = UNSET
    """The system-generated unique ID of the user in Amazon CodeCatalyst."""


class VerifySessionResponseDict(TypedDict):
    identity: NotRequired[str]
