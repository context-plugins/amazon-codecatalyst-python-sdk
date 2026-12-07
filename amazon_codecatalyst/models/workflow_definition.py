from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WorkflowDefinition(SdkBaseModel):
    path: str
    """The path to the workflow definition file stored in the source repository for the project, including the file
    name."""


class WorkflowDefinitionDict(TypedDict):
    path: str
