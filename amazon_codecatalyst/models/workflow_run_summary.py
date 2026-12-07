from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class WorkflowRunSummary(SdkBaseModel):
    id: str
    """The system-generated unique ID of the workflow run."""

    workflow_id: str = Field(alias="workflowId")
    """The system-generated unique ID of the workflow."""

    workflow_name: str = Field(alias="workflowName")
    """The name of the workflow."""

    status: str
    """The status of the workflow run."""

    status_reasons: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="statusReasons")
    """The reasons for the workflow run status."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The date and time the workflow run began, in coordinated universal time (UTC) timestamp format as specified in
    RFC 3339."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The date and time the workflow run ended, in coordinated universal time (UTC) timestamp format as specified in
    RFC 3339"""

    last_updated_time: RFC3339DateTime = Field(alias="lastUpdatedTime")
    """The date and time the workflow was last updated, in coordinated universal time (UTC) timestamp format as
    specified in RFC 3339"""


class WorkflowRunSummaryDict(TypedDict):
    id: str
    workflow_id: str
    workflow_name: str
    status: str
    status_reasons: NotRequired[list[dict[str, Any]]]
    start_time: RFC3339DateTime
    end_time: NotRequired[RFC3339DateTime]
    last_updated_time: RFC3339DateTime
