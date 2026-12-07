from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_address import EmailAddress, EmailAddressDict


class GetUserDetailsResponse(SdkBaseModel):
    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """The system-generated unique ID of the user."""

    user_name: Optional[str] = Field(default=UNSET, alias="userName")
    """The name of the user as displayed in Amazon CodeCatalyst."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The friendly name displayed for the user in Amazon CodeCatalyst."""

    primary_email: Optional[EmailAddress] = Field(default=UNSET, alias="primaryEmail")
    version: Optional[str] = UNSET


class GetUserDetailsResponseDict(TypedDict):
    user_id: NotRequired[str]
    user_name: NotRequired[str]
    display_name: NotRequired[str]
    primary_email: NotRequired[EmailAddressDict]
    version: NotRequired[str]
