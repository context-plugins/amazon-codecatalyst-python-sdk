from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .workflow_definition import WorkflowDefinition, WorkflowDefinitionDict


class GetWorkflowResponse(SdkBaseModel):
    space_name: str = Field(alias="spaceName")
    """The name of the space."""

    project_name: str = Field(alias="projectName")
    """The name of the project in the space."""

    id: str
    """The ID of the workflow."""

    name: str
    """The name of the workflow."""

    source_repository_name: Optional[str] = Field(default=UNSET, alias="sourceRepositoryName")
    """The name of the source repository where the workflow YAML is stored."""

    source_branch_name: Optional[str] = Field(default=UNSET, alias="sourceBranchName")
    """The name of the branch that contains the workflow YAML."""

    definition: WorkflowDefinition
    created_time: RFC3339DateTime = Field(alias="createdTime")
    """The date and time the workflow was created, in coordinated universal time (UTC) timestamp format as specified in
    RFC 3339"""

    last_updated_time: RFC3339DateTime = Field(alias="lastUpdatedTime")
    """The date and time the workflow was last updated, in coordinated universal time (UTC) timestamp format as
    specified in RFC 3339"""

    run_mode: str = Field(alias="runMode")
    """The behavior to use when multiple workflows occur at the same time. For more information, see
    https://docs.aws.amazon.com/codecatalyst/latest/userguide/workflows-configure-runs.html in the Amazon CodeCatalyst
    User Guide."""

    status: str
    """The status of the workflow."""


class GetWorkflowResponseDict(TypedDict):
    space_name: str
    project_name: str
    id: str
    name: str
    source_repository_name: NotRequired[str]
    source_branch_name: NotRequired[str]
    definition: WorkflowDefinitionDict
    created_time: RFC3339DateTime
    last_updated_time: RFC3339DateTime
    run_mode: str
    status: str
