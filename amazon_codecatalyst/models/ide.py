from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ide(SdkBaseModel):
    runtime: Optional[str] = UNSET
    """A link to the IDE runtime image."""

    name: Optional[str] = UNSET
    """The name of the IDE."""


class IdeDict(TypedDict):
    runtime: NotRequired[str]
    name: NotRequired[str]
