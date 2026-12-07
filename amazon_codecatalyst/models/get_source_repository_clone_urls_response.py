from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetSourceRepositoryCloneUrlsResponse(SdkBaseModel):
    https: str
    """The HTTPS URL to use when cloning the source repository."""


class GetSourceRepositoryCloneUrlsResponseDict(TypedDict):
    https: str
