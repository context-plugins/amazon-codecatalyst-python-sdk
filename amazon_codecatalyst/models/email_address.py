from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmailAddress(SdkBaseModel):
    email: Optional[str] = UNSET
    """The email address."""

    verified: Optional[bool] = UNSET
    """Whether the email address has been verified."""


class EmailAddressDict(TypedDict):
    email: NotRequired[str]
    verified: NotRequired[bool]
