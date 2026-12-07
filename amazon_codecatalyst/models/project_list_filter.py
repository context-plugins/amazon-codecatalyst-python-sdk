from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProjectListFilter(SdkBaseModel):
    key: str
    """A key that can be used to sort results."""

    values: list[str]
    """The values of the key."""

    comparison_operator: Optional[str] = Field(default=UNSET, alias="comparisonOperator")
    """The operator used to compare the fields."""


class ProjectListFilterDict(TypedDict):
    key: str
    values: list[str]
    comparison_operator: NotRequired[str]
