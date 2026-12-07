from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .workflow_definition_summary import WorkflowDefinitionSummary, WorkflowDefinitionSummaryDict


class WorkflowSummary(SdkBaseModel):
    id: str
    """The system-generated unique ID of a workflow."""

    name: str
    """The name of the workflow."""

    source_repository_name: str = Field(alias="sourceRepositoryName")
    """The name of the source repository where the workflow definition file is stored."""

    source_branch_name: str = Field(alias="sourceBranchName")
    """The name of the branch of the source repository where the workflow definition file is stored."""

    definition: WorkflowDefinitionSummary
    created_time: RFC3339DateTime = Field(alias="createdTime")
    """The date and time the workflow was created, in coordinated universal time (UTC) timestamp format as specified in
    RFC 3339"""

    last_updated_time: RFC3339DateTime = Field(alias="lastUpdatedTime")
    """The date and time the workflow was last updated, in coordinated universal time (UTC) timestamp format as
    specified in RFC 3339"""

    run_mode: str = Field(alias="runMode")
    """The run mode of the workflow."""

    status: str
    """The status of the workflow."""


class WorkflowSummaryDict(TypedDict):
    id: str
    name: str
    source_repository_name: str
    source_branch_name: str
    definition: WorkflowDefinitionSummaryDict
    created_time: RFC3339DateTime
    last_updated_time: RFC3339DateTime
    run_mode: str
    status: str
