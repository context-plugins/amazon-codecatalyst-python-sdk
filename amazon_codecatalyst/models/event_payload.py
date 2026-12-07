from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventPayload(SdkBaseModel):
    content_type: Optional[str] = Field(default=UNSET, alias="contentType")
    """The type of content in the event payload."""

    data: Optional[str] = UNSET
    """The data included in the event payload."""


class EventPayloadDict(TypedDict):
    content_type: NotRequired[str]
    data: NotRequired[str]
