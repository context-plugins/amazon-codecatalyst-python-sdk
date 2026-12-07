from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdeConfiguration(SdkBaseModel):
    runtime: Optional[str] = UNSET
    """A link to the IDE runtime image. This parameter is not required for VSCode."""

    name: Optional[str] = UNSET
    """The name of the IDE. Valid values include Cloud9, IntelliJ, PyCharm, GoLand, and VSCode."""


class IdeConfigurationDict(TypedDict):
    runtime: NotRequired[str]
    name: NotRequired[str]
