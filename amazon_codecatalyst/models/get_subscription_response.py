from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetSubscriptionResponse(SdkBaseModel):
    subscription_type: Optional[str] = Field(default=UNSET, alias="subscriptionType")
    """The type of the billing plan for the space."""

    aws_account_name: Optional[str] = Field(default=UNSET, alias="awsAccountName")
    """The display name of the Amazon Web Services account used for billing for the space."""

    pending_subscription_type: Optional[str] = Field(default=UNSET, alias="pendingSubscriptionType")
    """The type of the billing plan that the space will be changed to at the start of the next billing cycle. This
    applies only to changes that reduce the functionality available for the space. Billing plan changes that increase
    functionality are applied immediately. For more information, see Pricing."""

    pending_subscription_start_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="pendingSubscriptionStartTime"
    )
    """The day and time the pending change will be applied to the space, in coordinated universal time (UTC) timestamp
    format as specified in RFC 3339."""


class GetSubscriptionResponseDict(TypedDict):
    subscription_type: NotRequired[str]
    aws_account_name: NotRequired[str]
    pending_subscription_type: NotRequired[str]
    pending_subscription_start_time: NotRequired[RFC3339DateTime]
