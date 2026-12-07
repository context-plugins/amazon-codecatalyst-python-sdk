from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExecuteCommandSessionConfiguration(SdkBaseModel):
    command: str
    """The command used at the beginning of the SSH session to a Dev Environment."""

    arguments: Optional[list[str]] = UNSET
    """An array of arguments containing arguments and members."""


class ExecuteCommandSessionConfigurationDict(TypedDict):
    command: str
    arguments: NotRequired[list[str]]
