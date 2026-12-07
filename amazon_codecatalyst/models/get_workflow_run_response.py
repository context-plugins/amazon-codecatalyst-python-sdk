from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetWorkflowRunResponse(SdkBaseModel):
    space_name: str = Field(alias="spaceName")
    """The name of the space."""

    project_name: str = Field(alias="projectName")
    """The name of the project in the space."""

    id: str
    """The ID of the workflow run."""

    workflow_id: str = Field(alias="workflowId")
    """The ID of the workflow."""

    status: str
    """The status of the workflow run."""

    status_reasons: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="statusReasons")
    """Information about the reasons for the status of the workflow run."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The date and time the workflow run began, in coordinated universal time (UTC) timestamp format as specified in
    RFC 3339"""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The date and time the workflow run ended, in coordinated universal time (UTC) timestamp format as specified in
    RFC 3339."""

    last_updated_time: RFC3339DateTime = Field(alias="lastUpdatedTime")
    """The date and time the workflow run status was last updated, in coordinated universal time (UTC) timestamp format
    as specified in RFC 3339"""


class GetWorkflowRunResponseDict(TypedDict):
    space_name: str
    project_name: str
    id: str
    workflow_id: str
    status: str
    status_reasons: NotRequired[list[dict[str, Any]]]
    start_time: RFC3339DateTime
    end_time: NotRequired[RFC3339DateTime]
    last_updated_time: RFC3339DateTime
