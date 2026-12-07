from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1SpacesProjectsWorkflowRunsRequestListWorkflowRuns(SdkBaseModel):
    sort_by: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="sortBy")
    """Information used to sort the items in the returned list."""


class V1SpacesProjectsWorkflowRunsRequestListWorkflowRunsDict(TypedDict):
    sort_by: NotRequired[list[dict[str, Any]]]
