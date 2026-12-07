from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DevEnvironmentAccessDetails(SdkBaseModel):
    stream_url: str = Field(alias="streamUrl")
    """The URL used to send commands to and from the Dev Environment."""

    token_value: str = Field(alias="tokenValue")
    """An encrypted token value that contains session and caller information used to authenticate the connection."""


class DevEnvironmentAccessDetailsDict(TypedDict):
    stream_url: str
    token_value: str
