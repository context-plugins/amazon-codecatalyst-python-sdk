from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserIdentity(SdkBaseModel):
    user_type: str = Field(alias="userType")
    """The role assigned to the user in a Amazon CodeCatalyst space or project when the event occurred."""

    principal_id: str = Field(alias="principalId")
    """The ID of the Amazon CodeCatalyst service principal."""

    user_name: Optional[str] = Field(default=UNSET, alias="userName")
    """The display name of the user in Amazon CodeCatalyst."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The Amazon Web Services account number of the user in Amazon Web Services, if any."""


class UserIdentityDict(TypedDict):
    user_type: str
    principal_id: str
    user_name: NotRequired[str]
    aws_account_id: NotRequired[str]
