from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1SpacesProjectsWorkflowRunsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A user-specified idempotency token. Idempotency ensures that an API request completes only once. With an
    idempotent request, if the original request completes successfully, the subsequent retries return the result from
    the original successful request and have no additional effect."""


class V1SpacesProjectsWorkflowRunsRequestDict(TypedDict):
    client_token: NotRequired[str]
